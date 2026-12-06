DROP TABLE IF EXISTS reports;
DROP TABLE IF EXISTS likes;
DROP TABLE IF EXISTS quote;
DROP TABLE IF EXISTS users;

CREATE TABLE IF NOT EXISTS users(user_id uuid DEFAULT gen_random_uuid() PRIMARY KEY,
                   username VARCHAR(20) NOT NULL,
                   password_hash VARCHAR(64) NOT NULL,
                   type VARCHAR(6));


CREATE TABLE IF NOT EXISTS quote (quote_id uuid DEFAULT gen_random_uuid() PRIMARY KEY NOT NULL,
                    author VARCHAR(50) NOT NULL,
                    content VARCHAR(512),
                    quote_date DATE,
                    context VARCHAR(512),
                    user_id uuid REFERENCES users(user_id));

CREATE TABLE IF NOT EXISTS likes (like_id uuid DEFAULT gen_random_uuid() PRIMARY KEY NOT NULL,
                                  quote_id uuid REFERENCES quote(quote_id),
                                  user_id uuid REFERENCES users(user_id));

CREATE TABLE IF NOT EXISTS reports (report_id uuid DEFAULT gen_random_uuid() PRIMARY KEY NOT NULL,
                                  quote_id uuid REFERENCES quote(quote_id),
                                  user_id uuid REFERENCES users(user_id),
                                  reason VARCHAR(255));
