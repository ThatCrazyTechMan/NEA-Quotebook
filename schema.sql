DROP TABLE IF EXISTS users, quote, likes;
CREATE TABLE IF NOT EXISTS users(user_id uuid DEFAULT gen_random_uuid() PRIMARY KEY,
                   username VARCHAR(20) NOT NULL,
                   password_hash VARCHAR(64) NOT NULL,
                   type VARCHAR(6));


CREATE TABLE IF NOT EXISTS quote (quote_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY NOT NULL,
                    author VARCHAR(50) NOT NULL,
                    content VARCHAR(512),
                    quote_date DATE,
                    context VARCHAR(512),
                    user_id uuid REFERENCES users(user_id));

CREATE TABLE IF NOT EXISTS likes (like_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY NOT NULL,
                                  quote_id INTEGER REFERENCES quote(quote_id),
                                  user_id uuid REFERENCES users(user_id));


INSERT INTO quote(author, content, quote_date, context) VALUES('Kabir Marathe',
                                                         'I have a great idea, my NEA will be a digital quotebook!! Surely that will give me loads of marks!!',
                                                         '2026-06-10',
                                                         'Little did he know, that this would lead him down a dark path...');

INSERT INTO users(username, password_hash, type) values('kabirmarathe', 'ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f', 'admin');
