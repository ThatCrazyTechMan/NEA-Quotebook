import json
import random
from datetime import date
from pathlib import Path

from sqlalchemy.dialects.mysql import insert
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

import templates
from fastapi import Response, status
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi import FastAPI, Request, Form, Response
from fastapi.templating import Jinja2Templates
from typing import Annotated, Any
import databaseConnector
from sqlalchemy import text, Row
import hashlib
from starlette.middleware.sessions import SessionMiddleware
import functions, export
import uuid
from datetime import date
import logging

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
                    )

# FastAPI App for Quotebook
app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
app.add_middleware(
    SessionMiddleware,
    secret_key="secret"
)

templates = Jinja2Templates(directory="templates")

@app.get("/quote/{quote_id}", response_class=HTMLResponse)
async def quote(request: Request, quote_id):
    quote_exists = await functions.quoteExistsFromID(quote_id)

    if quote_exists:
        quote = await functions.getQuote(quote_id)
        relateds = await functions.getRelated(quote)
        likes = await functions.getLikeCount(quote_id)

        user_id = await functions.getIDFromSession(request)

        if user_id is None:
            role = 'anonymous'
        else:
            role = await functions.getUserRole(user_id)

        return templates.TemplateResponse(
            request,
            "quote.html",
            {
                "title": "quote", 
                "quote": quote, 
                "related": relateds, 
                "quote_id": quote_id, 
                "likes": likes, 
                "role": role},
        )
    else:
        return RedirectResponse(
            '/home',
            status_code=int(302)

        )


@app.post("/submit", response_class=HTMLResponse)
async def submit(request: Request, author: Annotated[str, Form()], quote: Annotated[str, Form()],
                 context: Annotated[str, Form()],
                 quote_date: Annotated[str, Form()]):

    user_id = await functions.getIDFromSession(request)
    role = await functions.getUserRole(user_id)

    if role != 'anonymous': 
        if not await functions.quoteExists(author, quote, quote_date, context, user_id):
            new_id = await functions.appendToQuote(author, quote, quote_date, context, user_id)
            return RedirectResponse(
                '/quote/' + str(new_id),
                status_code=int(302)
            )
        else:
            return templates.TemplateResponse(
                request,
                "quote_exists.html",
                {"title": "Quote Exists"}
            )
    else:
        return RedirectResponse(
        '/home',
        status_code=int(302)
    )



@app.get("/home", response_class=HTMLResponse)
async def home(request: Request):
    rand_quote = await functions.getRandomQuote()
    person_of_month = await functions.getPOM()
    quotes_from_pom = await functions.getQuoteFromAuthor(person_of_month)
    most_liked = await functions.getMostLiked()

    user_id = await functions.getIDFromSession(request)
    if user_id is None:
        role="anonymous"
        username=None
    else: # user is logged in - might be user or admin
        role = await functions.getUserRole(user_id)
        username = await functions.getUsernameFromID(user_id)

    todays_date = date.today().isoformat()

    return templates.TemplateResponse(
        request,
        "home.html",
        {
            "title": "Home", 
            "rand": rand_quote, 
            "person_of_month": person_of_month, 
            "POM_quotes": quotes_from_pom, 
            "username": username, 
            "most_liked": most_liked, 
            "date": todays_date, 
            "role": role},
    )

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return RedirectResponse(
        '/home',
        status_code=int(302)
    )


@app.get("/login", response_class=HTMLResponse)
async def login(request: Request):
    rand_quote = await functions.getRandomQuote()
    return templates.TemplateResponse(
        request,
        "login.html",
        {"title": "Login", "rand_quote": rand_quote},
    )

@app.post("/user", response_class=HTMLResponse)
async def user(request: Request, username: Annotated[str, Form()]):
    user_count = await functions.checkIfUserExistsUsername(username)
    if user_count == 0:
        return templates.TemplateResponse(
            request,
            "signup.html",
            {"title": "Create", "username": username},
        )
    else:
        return templates.TemplateResponse(
            request,
            "signin.html",
            {"title": "Login", "username": username},
        )

@app.post("/signin", response_class=HTMLResponse)
async def signin(request: Request, username: Annotated[str, Form()], password: Annotated[str, Form()]):
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    user = await functions.findUserFromUsernameAndPasswordHash(password_hash, username)

    if user is not None:
        await functions.addIDToSession(request, str(await functions.getUser_IDFromUsername(username)))
        return RedirectResponse(
            '/home',
            status_code=int(302)
        )
    else:
        return templates.TemplateResponse(
            request,
            "signin.html",
            {"title": "Login", "username": username},
        )

@app.post("/signup", response_class=HTMLResponse)
async def signin(request: Request, username: Annotated[str, Form()], password1: Annotated[str, Form()], password2: Annotated[str, Form()]):
    if password1 != password2:
        return templates.TemplateResponse(
            request,
            "signup.html",
            {"title": "Signup", "username": username}
        )
    else:
        password_hash = hashlib.sha256(password1.encode()).hexdigest()
        await functions.createUser(password_hash, username)
        return RedirectResponse(
            '/login',
            status_code=int(302)

        )

@app.get("/logout", response_class=HTMLResponse)
async def logout(request: Request):
    await functions.addIDToSession(request, None)
    return RedirectResponse(
        "/home",
        status_code = int(302)
    )

@app.post("/search", response_class=HTMLResponse)
async def searchbox(request: Request, search: Annotated[str, Form()]):
    quotes = await functions.searchQuotes(search)
    return templates.TemplateResponse(
        request,
        "search_results.html",
        {"quotes": quotes},
    )


@app.get("/quote-exists", response_class=HTMLResponse)
async def exists(request: Request):
    return templates.TemplateResponse(
        request,
        "quote_exists.html",
        {"title": "Quote Exists"},
    )

@app.get("/all-quotes", response_class=HTMLResponse)
async def all_quotes(request: Request):
    return templates.TemplateResponse(
        request,
        "all_quotes.html",
        {"title": "All Quotes", "quotes": await functions.getAllQuotes()},
    )


@app.post("/delete", response_class=HTMLResponse)
async def delete(request: Request, quote_id: Annotated[str, Form()]):
    user_id = await functions.getIDFromSession(request)
    if await functions.quoteExistsFromID(quote_id) and await functions.isLoggedIn(user_id) and await functions.isAdmin(user_id):
            confirmation = await functions.removeQuote(quote_id)
            return RedirectResponse(
                '/admin',
                status_code=int(302)
            )
    else:
        return RedirectResponse(
            '/home',
            status_code=int(302)
        )


@app.post("/like", response_class=HTMLResponse)
async def like(request: Request, quote_id: Annotated[str, Form()]):
    user_id = await functions.getIDFromSession(request)
    if user_id is not None:
        if await functions.quoteExistsFromID(quote_id):
            if not await functions.isLiked(quote_id, user_id):
                confirmation = await functions.likeQuote(quote_id, user_id)

    return RedirectResponse(
        '/quote/' + str(quote_id),
        status_code=int(302)
    )

@app.get("/report/{quote_id}", response_class=HTMLResponse)
async def report(request: Request, quote_id):
            return templates.TemplateResponse(
                    request,
                    "report.html",
                    {"title": "All Quotes", "quote_id": quote_id},
                )

@app.post("/report-quote", response_class=HTMLResponse)
async def reportQuote(request: Request, quote_id: Annotated[uuid.UUID, Form()], reason: Annotated[str, Form()]):
    user_id = await functions.getIDFromSession(request)
    if await functions.quoteExistsFromID(quote_id) and await functions.isLoggedIn(user_id) and not await functions.isReported(quote_id, user_id):
        confirmation = await functions.reportQuote(quote_id, user_id, reason)
        print(confirmation)

    return RedirectResponse(
        '/quote/' + str(quote_id),
        status_code=int(302)
    )
        


        
       
@app.get("/admin", response_class=HTMLResponse)
async def admin(request: Request):
    user_id = await functions.getIDFromSession(request)
    if await functions.isAdmin(user_id):

        all_quotes = await functions.getAllQuotes()
        all_users = await functions.getAllUsers()
        reported_quotes = await functions.getReportedQuotes()
        print(f"Reported quotes: {reported_quotes}")
        print(f"Type of reported quotes: {type(reported_quotes)}")

        return templates.TemplateResponse(
            request,
            "admin.html",
            {"title": "Admin", "quotes": all_quotes, "users": all_users, "reported": reported_quotes},
        )
    else:
        return RedirectResponse(
            '/home',
            status_code=int(302)
        )

@app.post("/delete-user", response_class=HTMLResponse)
async def deleteUser(request: Request, delete_id: Annotated[str, Form()]):
    user_id = await functions.getIDFromSession(request)
    if user_id is not None:
        if await functions.isAdmin(user_id):
            if await functions.checkIfUserExistsUserID(delete_id):
                confirmation = await functions.removeUser(delete_id)
                print(confirmation)

            return RedirectResponse(
                '/admin',
                status_code=int(302)
            )
    else:
        return RedirectResponse(
            '/home',
            status_code=int(302)
        )

@app.post("/clear-reports", response_class=HTMLResponse)
async def clearReports(request: Request, quote_id: Annotated[str, Form()]):
    user_id = await functions.getIDFromSession(request)
    if await functions.quoteExistsFromID(quote_id) and await functions.isLoggedIn(user_id):
        await functions.clearReports(quote_id)
        return RedirectResponse(
                    '/admin',
                    status_code=int(302)
                )
    else:
        return RedirectResponse(
            '/home',
            status_code=int(302)
        )


@app.get("/export", response_class=HTMLResponse)
async def exportDatabase(request: Request):
    user_id = await functions.getIDFromSession(request)
    if await functions.isAdmin(user_id):
        sql = await export.exportQuotes()
        
        return Response(
            content=sql,
            media_type="application/sql",
            headers={"Content-Disposition": 'attachment; filename="export.sql"'},
        )
    else:
        return RedirectResponse(
            '/home',
            status_code=int(302)
        )
        
