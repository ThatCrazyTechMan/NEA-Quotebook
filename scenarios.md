~~~~# Test scenarios
## Users
#### 1. Admin user login + logout
1. Log in as kabirmarathe
2. Check greeting
3. Check admin button
4. Logout
5. Check greeting
6. Check admin button

#### 2. Dreate new user signup
1. Create new user
2. Log in as new user
3. Check greeting
4. Check admin button

### Access control
#### 1. Only admin can access admin page, nobody else can
1. Log in as admin
2. Go to admin page
3. Verify page
4. Logout
5. Log in as user or don't log in
6. Try to go to admin page by URL
7. Verify redirect to home

#### 2. Users can view, post, like and report quotes
See scenarios: Quotes, Likes and Reports

#### 3. Anonymous can only view quotes and likes
See scenarios: Quotes and Likes

## Quotes
#### 1. Home page
1. Go to home
2. Verify 'Most Liked Author', 'Random quote' and 'Top 5 quotes'
3. Search for keyword
4. Verify result set

#### 2. View quote
1. Go to home
2. Go to quote
3. Verify quote author, content, date, context and like count
4. Verify quotes from that author

#### 3. Submit quote
1. Log in as admin or user
2. Fill out quote metadata
3. Submit quote
4. Verify redirect to new quote page


## Likes
1. Log in as user or admin
2. Go to quote page
3. Like quote
4. Verify that like count has incrimented by onw
5. Logout
6. Go to quote
7. Attempt to like quote
8. Verify redirect to login



## Reports
1. Log in as a user (refered to as user A)
2. Go to quote (refered to as quote A)
3. Report quote with reason 'Untrue'
4. Log in as another user (refered to as user B)
5. Go to quote A
6. Report quote with reason 'Spam'
7. Log in as user A
8. Report quote with reason 'Hate'
9. Log in as another user (refered to as user C)
10. Report quote A with reason 'Untrue'
11. Login as admin
12. Go to admin page
13. Verify that quote A is at the top with reasons for reporting being 'Spam, Untrue' and number of reports being '3'




## Admin functions
### 1. Reports
1. Log in as admin
2. Go to quote
3. Report quote
4. Go to admin page
5. View reports
6. Verify reason and report count
7. Clear reports
8. Verify reports have been cleared



### 3. Quotes
1. Log in as admin
2. Go to admin page
3. Check to see if all quotes are being displayed
4. Delete quote
5. Verify deletion

### 4. Users
1. Log in as admin
2. Go to admin page
3. Check to see if all users are being displayed
4. Delete user
5. Verify deletion

### Export database
1. Log in as admin
2. Go to admin page
3. Export database
4. Verify download of .sql file
5. Cut and paste INSERT statements into corresponding .sql files in /NEA-Quotebook/SQL/
6. Get Fly app ID
7. Destroy fly app
8. Fly launch app
9. Log in and run all other tests~~~~

