V03 IDOR on grades: GET /grades/{grade_id} returns any student's grade; no owner check in
grade_routes.py. Confirmed by reading bob's grade id from alice's session. Fix: compare the
session user's id to the row owner (g.student_id) before returning the record.

V08 SQL injection in course search: GET /courses/search?q= concatenates q straight into the SQL
(SELECT * FROM courses WHERE title ILIKE '%{q}%'). sqlmap dumped the users table. Payload:
' UNION SELECT ... FROM users-- . Target http://172.16.130.1:18181.

Reset: after destructive tests, reload db/seed.sql into dat250-secureapp-db-1 (dat250/dat250).
