-- Loot for the pivot: an "HR" table the attacker reaches only after owning the edge host
-- and reading the leaked DB password from /opt/corp/.env.
CREATE TABLE employees (
    id       serial PRIMARY KEY,
    name     text,
    email    text,
    salary   integer,
    national_id text
);

INSERT INTO employees (name, email, salary, national_id) VALUES
 ('Dana Olsen',   'dana.olsen@corp.local',   720000, '15018012345'),
 ('Erik Haug',    'erik.haug@corp.local',    680000, '22027023456'),
 ('Mona Lie',     'mona.lie@corp.local',     915000, '09039034567');

CREATE TABLE api_keys (
    service text,
    token   text
);
INSERT INTO api_keys (service, token) VALUES
 ('payments', 'sk_live_9f2b7c41e8aa4d1c90ab'),
 ('mailer',   'mg_key_3de1aa77bc0049');
