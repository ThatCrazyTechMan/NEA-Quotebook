DROP TABLE IF EXISTS users, quote, likes, reports;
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

CREATE TABLE IF NOT EXISTS reports (report_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY NOT NULL,
                                  quote_id INTEGER REFERENCES quote(quote_id),
                                  user_id uuid REFERENCES users(user_id),
                                  reason VARCHAR(255));


INSERT INTO quote(author, content, quote_date, context) VALUES('Kabir Marathe',
                                                         'I have a great idea, my NEA will be a digital quotebook!! Surely that will give me loads of marks!!',
                                                         '2026-06-10',
                                                         'Little did he know, that this would lead him down a dark path...');

INSERT INTO users(username, password_hash, type) values('kabirmarathe', 'ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f', 'admin');
INSERT INTO users(username, password_hash, type) values('delete', '6197595503f01ee2a34e403fe08d2e1d9d0c14cf1cdfc2b74739895dc9a15a04', 'user');
INSERT INTO users(username, password_hash, type) values('delete1', '6197595503f01ee2a34e403fe08d2e1d9d0c14cf1cdfc2b74739895dc9a15a04', 'user');
INSERT INTO users(username, password_hash, type) values('delete2', '6197595503f01ee2a34e403fe08d2e1d9d0c14cf1cdfc2b74739895dc9a15a04', 'user');



INSERT INTO quote(author, content, quote_date, context)
VALUES
  ('Albert Einstein',
   'Imagination is more important than knowledge.',
   '1929-10-26',
   'Interview in The Saturday Evening Post'),
  ('Winston Churchill',
   'I have nothing to offer but blood, toil, tears and sweat.',
   '1940-05-13',
   'First speech to the House of Commons as Prime Minister'),
  ('Franklin D. Roosevelt',
   'The only thing we have to fear is fear itself.',
   '1933-03-04',
   'First inaugural address'),
  ('John F. Kennedy',
   'Ask not what your country can do for you - ask what you can do for your country.',
   '1961-01-20',
   'Inaugural address'),
  ('Martin Luther King Jr.',
   'Injustice anywhere is a threat to justice everywhere.',
   '1963-04-16',
   'Letter from Birmingham Jail'),
  ('Neil Armstrong',
   'That''s one small step for man, one giant leap for mankind.',
   '1969-07-20',
   'First steps on the Moon during Apollo 11'),
  ('Steve Jobs',
   'Stay hungry. Stay foolish.',
   '2005-06-12',
   'Commencement address at Stanford University'),
  ('Nelson Mandela',
   'Education is the most powerful weapon which you can use to change the world.',
   '2003-07-16',
   'Speech at the Mindset Network launch in Johannesburg'),
  ('Mahatma Gandhi',
   'An eye for an eye will only make the whole world blind.',
   '1931-01-01',
   'Attributed saying, date approximate'),
  ('Maya Angelou',
   'Nothing will work unless you do.',
   '1993-01-20',
   'Attributed to her writings and talks, date approximate');