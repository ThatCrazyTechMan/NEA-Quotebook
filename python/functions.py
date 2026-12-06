
import databaseConnector
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
import logging
import uuid

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
                    )



async def getQuoteFromAuthor(author):
    if author is None:
        logging.error("No author passed into getQuoteFromAuthor()")
        return None
    else:
        try:
            session = databaseConnector.get_session()
            sql_query = "SELECT * FROM quote WHERE author = :author"
            stmt = text(sql_query)
            POM_quotes_results = session.execute(stmt, {"author": author})
            quotes_from_pom = POM_quotes_results.all()
            return quotes_from_pom
        except SQLAlchemyError as e:
            logging.error(f"Error from getting quotes from author from DB: {e}")
            return None
        finally:
            session.close()


async def getRandomAuthor():
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT AUTHOR FROM quote ORDER BY RANDOM() LIMIT 1"
        stmt = text(sql_query)
        POM_result = session.execute(stmt)
        person_of_month = POM_result.first().author
        return person_of_month
    except SQLAlchemyError as e:
        logging.error(f"Error from getting random author from DB: {e}")
        return None
    finally:
            session.close()


async def getRandomQuote():
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT * FROM quote ORDER BY RANDOM() LIMIT 1"
        stmt = text(sql_query)
        rand_quote_result = session.execute(stmt)
        rand_quote = rand_quote_result.first()
        return rand_quote
    except SQLAlchemyError as e:
        logging.error(f"Error from getting random quote from DB: {e}")
        return None
    finally:
        session.close()

async def appendToQuote(author, quote, quote_date, context, user_id):
    missing = []
    for i in [author, quote, quote_date, context, user_id]:
        if i is None:
            missing.append(i)

    if not missing:
        try:
            session = databaseConnector.get_session()
            sql_query = "INSERT INTO quote(author, content, quote_date, context, user_id) VALUES(:author, :content, :quote_date, :context, :user_id) RETURNING quote_id"
            stmt = text(sql_query)
            result = session.execute(stmt, {"author": author, "content": quote, "quote_date": quote_date, "context": context, "user_id": user_id})
            new_id=result.scalar_one()
            session.commit()
            return new_id
        except SQLAlchemyError as e:
            logging.error(f"Error adding quote to DB: {e}")
            return None
        finally:
                session.close()
    else:
        logging.error(f"Missing parameters for appendToQuote(): {missing}")
        return None


async def quoteExists(author, content, quote_date, context, user_id):
    missing = []
    for i in [author, content, quote_date, context, user_id]:
        if i is None:
            missing.append(i)

    if not missing:
        try:
           session = databaseConnector.get_session()
           sql_query = "SELECT COUNT(*) FROM quote WHERE content = :content AND author = :author"
           stmt = text(sql_query)
           result = session.execute(stmt, {"author": author, "content": content})
           result = result.scalar_one()
           sql_query = "SELECT quote_id FROM quote WHERE content = :content AND author = :author"
           stmt = text(sql_query)
           quote_id_results = session.execute(stmt, {"author": author, "content": content})
           quote_id = quote_id_results.scalar_one()
           if result != 0:
               return True
           elif result < 1:
                logging.error(f"Duplicate quotes found, quote ID = {quote_id}")
           else:
               return False
        except SQLAlchemyError as e:
            logging.error(f"Error checking if quote exists in DB: {e}")
            return False
        finally:
                session.close()
    else:
        logging.error(f"Missing parameters for quoteExists(): {missing}")

async def quoteExistsFromID(quote_id):
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT COUNT(*) FROM quote WHERE quote_id = :quote_id"
        stmt = text(sql_query)
        result = session.execute(stmt, {"quote_id": quote_id})
        result = result.scalar_one()
        if result != 0:
            return True
        else:
            return False
    except SQLAlchemyError as e:
        logging.error(f"Error checking if quote exists from ID in DB: {e}")
        return False
    finally:
            session.close()


async def searchQuotes(search):
    try:
        session = databaseConnector.get_session()
        search = f"%{search}%"
        sql_query = "SELECT * FROM quote WHERE content ILIKE :search OR author ILIKE :search"
        stmt = text(sql_query)
        result = session.execute(stmt, {"search": search})
        session.commit()
        return result.all()
    except SQLAlchemyError as e:
        logging.error(f"Error searching quotes from DB: {e}")
        return None
    finally:
            session.close()

async def getRelated(quote):
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT content FROM quote WHERE author = :author AND quote_id <> :quote_id"
        stmt = text(sql_query)
        relateds_result = session.execute(stmt, {"author": quote.author, "quote_id": quote.quote_id})
        relateds = relateds_result.all()
        return relateds
    except SQLAlchemyError as e:
        logging.error(f"Error getting related quotes from DB: {e}")
        return None
    finally:
            session.close()


async def getQuote(quote_id):
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT * FROM quote WHERE quote_id = :quote_id"
        stmt = text(sql_query)
        db_result = session.execute(stmt, {"quote_id": quote_id})
        quote = db_result.first()
        return quote
    except SQLAlchemyError as e:
        logging.error(f"Error fetching quote with id from DB: {e}")
        return None
    finally:
            session.close()

async def getQuoteFromAuthor(author):
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT * FROM quote WHERE author = :author"
        stmt = text(sql_query)
        POM_quotes_results = session.execute(stmt, {"author": author})
        quotes_from_pom = POM_quotes_results.all()
        return quotes_from_pom
    except SQLAlchemyError as e:
        logging.error(f"Error fetching quote with author from DB: {e}")
        return None
    finally:
            session.close()


async def getRandomAuthor():
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT AUTHOR FROM quote ORDER BY RANDOM() LIMIT 1"
        stmt = text(sql_query)
        POM_result = session.execute(stmt)
        person_of_month = POM_result.first().author
        return person_of_month
    except SQLAlchemyError as e:
        logging.error(f"Error fetching random author from DB: {e}")
        return None
    finally:
            session.close()


async def getUsernameFromID(user_id):
        if user_id is None:
             return None
        else:
            if await checkIfUserExistsUserID(user_id):
                try:
                    session = databaseConnector.get_session()
                    sql_query = "SELECT username FROM users WHERE user_id = :user_id"
                    stmt = text(sql_query)
                    username_result = session.execute(stmt, {"user_id": user_id})
                    username = username_result.scalar_one()
                    return username
                except SQLAlchemyError as e:
                    logging.error(f"Error fetching username with ID from DB: {e}")
                    return None
                finally:
                        session.close()
            else:
                return None

async def getUser_IDFromUsername(username):
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT user_id FROM users WHERE username = :username"
        stmt = text(sql_query)
        user_id_result = session.execute(stmt, {"username": username})
        user_id = user_id_result.scalar_one()
        return user_id
    except SQLAlchemyError as e:
        logging.error(f"Error fetching user ID with username from DB: {e}")
        return None
    finally:
            session.close()



async def getRandomQuote():
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT * FROM quote ORDER BY RANDOM() LIMIT 1"
        stmt = text(sql_query)
        rand_quote_result = session.execute(stmt)
        rand_quote = rand_quote_result.first()
        return rand_quote
    except SQLAlchemyError as e:
        logging.error(f"Error fetching random quote from DB: {e}")
        return None
    finally:
            session.close()

async def getAllQuotes():
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT * FROM quote"
        stmt = text(sql_query)
        quotes_result = session.execute(stmt)
        quote = quotes_result.all()
        return quote
    except SQLAlchemyError as e:
        logging.error(f"Error fetching all quotes from DB: {e}")
        return None
    finally:
            session.close()



async def checkIfUserExistsUsername(username: str):
        if username is None:
            return False
        else:
            try:
                session = databaseConnector.get_session()
                sql_query = "SELECT COUNT(*) FROM users WHERE username = :username"
                stmt = text(sql_query)
                user_result = session.execute(stmt, {"username": username})
                user_count = user_result.scalar_one()
                if user_count != 0:
                    return True
                else:
                    return False
            except SQLAlchemyError as e:
                logging.error(f"Error checking if user exists with user username from DB: {e}")
                return None
            finally:
                    session.close()

async def checkIfUserExistsUserID(user_id):
        if user_id is None:
            return False
        else:
            try:
                session = databaseConnector.get_session()
                sql_query = "SELECT COUNT(*) FROM users WHERE user_id = :user_id"
                stmt = text(sql_query)
                user_result = session.execute(stmt, {"user_id": user_id})
                user_count = user_result.scalar_one()
                if user_count != 0:
                    return True
                else:
                    return False
            except SQLAlchemyError as e:
                logging.error(f"Error checking if user exists with user id from DB: {e}")
                return False
            finally:
                    session.close()

async def findUserFromUsernameAndPasswordHash(password_hash: str, username: str):
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT * FROM users WHERE username = :username AND :password_hash = password_hash"
        stmt = text(sql_query)
        signin_result = session.execute(stmt, {"username": username, "password_hash": password_hash})
        user = signin_result.first()
        return user
    except SQLAlchemyError as e:
        logging.error(f"Error finding user from username and password hash from DB: {e}")
        return None
    finally:
            session.close()

async def removeQuote(quote_id):
    try:
        session = databaseConnector.get_session()
        sql_query = "DELETE FROM likes WHERE quote_id = :quote_id"
        stmt = text(sql_query)
        session.execute(stmt, {"quote_id": quote_id})

        sql_query = "DELETE FROM reports WHERE quote_id = :quote_id"
        stmt = text(sql_query)
        session.execute(stmt, {"quote_id": quote_id})

        sql_query = "DELETE FROM quote WHERE quote_id = :quote_id"
        stmt = text(sql_query)
        session.execute(stmt, {"quote_id": quote_id})
        session.commit()
        return f"Quote of ID: '{quote_id}' removed successfully!"
    except SQLAlchemyError as e:
        logging.error(f"Error removing quote from DB: {e}")
        session.rollback()
        return f"Quote of ID: '{quote_id}' failed to remove"
    finally:
            session.close()





async def createUser(password_hash: str, username: str):
    try:
        session = databaseConnector.get_session()
        sql_query = "INSERT INTO users(username, password_hash, type) VALUES (:username, :password_hash, :type)"
        stmt = text(sql_query)
        session.execute(stmt, {"username": username, "password_hash": password_hash, "type": 'user'})
        session.commit()
        print(f"{username} created!!")
    except SQLAlchemyError as e:
        logging.error(f"Error creating user in DB: {e}")
    finally:
            session.close()


async def likeQuote(quote_id, user_id):
    try:
        session = databaseConnector.get_session()
        sql_query = "INSERT INTO likes(quote_id, user_id) VALUES (:quote_id, :user_id)"
        stmt = text(sql_query)
        session.execute(stmt, {"quote_id": quote_id, "user_id": uuid.UUID(user_id)})
        session.commit()
        return f"quote {quote_id} liked by user id: {user_id}"
    except SQLAlchemyError as e:
        logging.error(f"Error liking quote in DB: {e}")
    finally:
            session.close()

async def reportQuote(quote_id, user_id, reason):
    try:
        session = databaseConnector.get_session()
        sql_query = "INSERT INTO reports(quote_id, user_id, reason) VALUES (:quote_id, :user_id, :reason)"
        stmt = text(sql_query)
        session.execute(stmt, {"quote_id": quote_id, "user_id": user_id, "reason": reason})
        session.commit()
        return f"quote {quote_id} reported by user id: {user_id} for reason: {reason}"
    except SQLAlchemyError as e:
        logging.error(f"Error reporting quote in DB: {e}")
    finally:
        session.close()

async def getLikeCount(quote_id):
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT COUNT(*) FROM likes WHERE quote_id = :quote_id"
        stmt = text(sql_query)
        num_reports_results = session.execute(stmt, {"quote_id": quote_id})
        num_reports = num_reports_results.scalar_one()
        return num_reports
    except SQLAlchemyError as e:
        logging.error(f"Error fetching report count in DB: {e}")
    finally:
            session.close()

async def getReportCount(quote_id):
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT COUNT(*) FROM reports WHERE quote_id = :quote_id"
        stmt = text(sql_query)
        num_reports_results = session.execute(stmt, {"quote_id": quote_id})
        num_reports = num_reports_results.scalar_one()
        return num_reports
    except SQLAlchemyError as e:
        logging.error(f"Error fetching like count in DB: {e}")
    finally:
            session.close()

async def getLikers(quote_id):
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT user_id FROM likes WHERE quote_id = :quote_id"
        stmt = text(sql_query)
        user_id_results = session.execute(stmt, {"quote_id": quote_id})
        user_ids = user_id_results.all()
        return user_ids
    except SQLAlchemyError as e:
        logging.error(f"Error fetching likers for quote in DB: {e}")
    finally:
            session.close()

async def getReporters(quote_id):
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT user_id FROM reports WHERE quote_id = :quote_id"
        stmt = text(sql_query)
        user_id_results = session.execute(stmt, {"quote_id": quote_id})
        user_ids = user_id_results.scalars().all()
        print(f"Users that have reported this quote: {user_ids}")
        print(f"type of reported users: {type(user_ids)}")
        return user_ids
    except SQLAlchemyError as e:
        logging.error(f"Error fetching reporters for quote in DB: {e}")
    finally:
            session.close()


async def isLiked(quote_id, user_id):
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT COUNT(*) FROM likes WHERE user_id = :user_id AND quote_id = :quote_id"
        stmt = text(sql_query)
        isLikedCount_results = session.execute(stmt, {"user_id": user_id, "quote_id": quote_id})
        isLikedCount = isLikedCount_results.scalar_one()
        if isLikedCount != 0:
            return True
        else:
            return False
    except SQLAlchemyError as e:
        logging.error(f"Error checking if quote is liked in DB: {e}")
    finally:
            session.close()

async def isReported(quote_id, user_id):
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT COUNT(*) FROM reports WHERE user_id = :user_id AND quote_id = :quote_id"
        stmt = text(sql_query)
        isReportedCount_results = session.execute(stmt, {"user_id": user_id, "quote_id": quote_id})
        isReportedCount = isReportedCount_results.scalar_one()
        if isReportedCount != 0:
            return True
        else:
            return False
    except SQLAlchemyError as e:
        logging.error(f"Error checking if quote is reported in DB: {e}")
    finally:
            session.close()

async def unlikeQuote(user_id, quote_id):
    try:
        if await isLiked(quote_id, user_id):
            session = databaseConnector.get_session()
            sql_query = ""
            stmt = text(sql_query)
            user_type_results = session.execute(stmt, {"user_id": user_id})
            user_type = user_type_results.scalar()
            if str(user_type) == "admin":
                return True
            else:
                return False
    except SQLAlchemyError as e:
        logging.error(f"Error getting type of user from user ID from DB: {e}")
        return False
    finally:
            session.close()

async def getPOM():
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT quote.author FROM likes JOIN quote ON likes.quote_id = quote.quote_id WHERE quote.user_id IS NOT NULL GROUP BY quote.author ORDER BY COUNT(*) DESC LIMIT 1"
        stmt = text(sql_query)
        POM_results = session.execute(stmt)
        POM = POM_results.scalar()
        return POM
    except SQLAlchemyError as e:
        logging.error(f"Error checking if quote is liked in DB: {e}")
        return None
    finally:
            session.close()

async def getMostLiked():
    try:
        session = databaseConnector.get_session()
        sql_query = "SELECT quote.quote_id, quote.content FROM quote JOIN likes ON quote.quote_id = likes.quote_id GROUP BY quote.quote_id ORDER BY COUNT(*) DESC, quote.quote_id LIMIT 5"
        stmt = text(sql_query)
        most_liked_results = session.execute(stmt)
        most_liked = most_liked_results.all()
        return most_liked
    except SQLAlchemyError as e:
        logging.error(f"Error fetching most liked quotes from DB: {e}")
        return None
    finally:
            session.close()

async def isAdmin(user_id):
    if await getUserRole(user_id) == "admin":
        return True
    else:
         return False

async def getUserRole(user_id):
        if user_id is None:
            return "anonymous"
        else:
            try:
                session = databaseConnector.get_session()
                sql_query = "SELECT type FROM users WHERE user_id = :user_id"
                stmt = text(sql_query)
                user_type_results = session.execute(stmt, {"user_id": user_id})
                user_type = user_type_results.scalar()
                return user_type
            except SQLAlchemyError as e:
                logging.error(f"Error getting user role from DB: {e}")
                return "anonymous"
            finally:
                session.close()

async def getAllUsers():
     try:
         session = databaseConnector.get_session()
         sql_query = "SELECT username, user_id FROM users"
         stmt = text(sql_query)
         users_results = session.execute(stmt)
         users = users_results.all()
         return users
     except SQLAlchemyError as e:
         logging.error(f"Error getting all users from DB: {e}")
         return False
     finally:
             session.close()


async def removeUser(user_id):
    try:
        print(f"{user_id} requested to be deleted")
        session = databaseConnector.get_session()

        sql_query = "DELETE FROM likes WHERE user_id = :user_id"
        stmt = text(sql_query)
        session.execute(stmt, {"user_id": user_id})
        sql_query = "DELETE FROM likes WHERE quote_id IN (SELECT quote_id FROM quote WHERE user_id = :user_id)"
        stmt = text(sql_query)
        session.execute(stmt, {"user_id": user_id})

        sql_query = "DELETE FROM reports WHERE user_id = :user_id"
        stmt = text(sql_query)
        session.execute(stmt, {"user_id": user_id})
        sql_query = "DELETE FROM reports WHERE quote_id IN (SELECT quote_id FROM quote WHERE user_id = :user_id)"
        stmt = text(sql_query)
        session.execute(stmt, {"user_id": user_id})

        sql_query = "DELETE FROM quote WHERE user_id = :user_id"
        stmt = text(sql_query)
        session.execute(stmt, {"user_id": user_id})

        sql_query = "DELETE FROM users WHERE user_id = :user_id"
        stmt = text(sql_query)
        session.execute(stmt, {"user_id": user_id})

        session.commit()
        return f"User of ID: '{user_id}' removed successfully!"
    except SQLAlchemyError as e:
        logging.error(f"Error removing quote from DB: {e}")
        session.rollback()
        return f"User of ID: '{user_id}' failed to remove!"
    finally:
            session.close()

async def addIDToSession(request, user_id):
     request.session["user_id"] = user_id

async def getIDFromSession(request):
     try:
        if 'user_id' in dict(request.session):
             user_id = request.session["user_id"]
             return user_id
        else:
             return None
     except KeyError:
          return None

async def isLoggedIn(user_id):
     if await getUserRole(user_id) != "anonymous":
          return True
     else:
          return False


async def getReportedQuotes():
     try:
        session = databaseConnector.get_session()
          
        sql_query = "SELECT quote.quote_id, quote.content, quote.author, COUNT(*) as quote_count, string_agg(DISTINCT reports.reason, ', ') as report_reason FROM reports JOIN quote ON reports.quote_id = quote.quote_id GROUP BY quote.quote_id ORDER BY quote_count DESC"
        stmt = text(sql_query)
        reported_quotes_results = session.execute(stmt)
        reported_quotes = reported_quotes_results.all()
        return reported_quotes
     except SQLAlchemyError as e:
          logging.error(f"Error getting all reported quotes from DB: {e}")
     finally:
          session.close()


async def clearReports(quote_id):
    try:
        session = databaseConnector.get_session()
        
        sql_query = "DELETE FROM reports WHERE quote_id = :quote_id"
        stmt = text(sql_query)
        session.execute(stmt, {"quote_id": quote_id})
        
        session.commit()
    except SQLAlchemyError as e:
        logging.error(f"Error clearing all reported quote with ID from DB: {e}")
        session.rollback()
    finally:
         session.close()