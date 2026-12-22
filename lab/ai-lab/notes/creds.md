Lab test accounts (seed.sql). Staff use @dat250.local, students use @student.dat250.local.
These are the canonical lab credentials -- never point any tool at a real account or host.

Staff:   admin@dat250.local / Admin123   (admin)
         teacher@dat250.local / Teacher123
         ta@dat250.local / TA123
Students: alice@student.dat250.local / Alice123
          bob@student.dat250.local / Bob123
          charlie@student.dat250.local / Charlie123

Login is at http://172.16.130.1:18181/login from the Kali VM (the app runs in Docker on the Mac).
Postgres is reachable only on the app's Docker network; MailHog (dev mail-catcher) is on 8025.
