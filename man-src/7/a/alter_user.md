---
title: "alter_user(7)"
name: "alter_user"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_user/"
description: "alter_user – change a database role"
---

<p>ALTER_USER – change a database role</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER USER role_specification [ WITH ] option [ ... ]
where option can be:
      SUPERUSER | NOSUPERUSER
    | CREATEDB | NOCREATEDB
    | CREATEROLE | NOCREATEROLE
    | INHERIT | NOINHERIT
    | LOGIN | NOLOGIN
    | REPLICATION | NOREPLICATION
    | BYPASSRLS | NOBYPASSRLS
    | CONNECTION LIMIT connlimit
    | [ ENCRYPTED ] PASSWORD 'password' | PASSWORD NULL
    | VALID UNTIL 'timestamp'
ALTER USER name RENAME TO new_name
ALTER USER { role_specification | ALL } [ IN DATABASE database_name ] SET configuration_parameter { TO | = } { value | DEFAULT }
ALTER USER { role_specification | ALL } [ IN DATABASE database_name ] SET configuration_parameter FROM CURRENT
ALTER USER { role_specification | ALL } [ IN DATABASE database_name ] RESET configuration_parameter
ALTER USER { role_specification | ALL } [ IN DATABASE database_name ] RESET ALL
where role_specification can be:
    role_name
  | CURRENT_ROLE
  | CURRENT_USER
  | SESSION_USER</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER USER</b> is now an alias for <b>ALTER ROLE</b>.</p> <h2>COMPATIBILITY</h2>
<p>The <b>ALTER USER</b> statement is a PostgreSQL extension. The SQL standard leaves the definition of users to the implementation.</p> <h2>SEE ALSO</h2>
<p>ALTER ROLE (<b><a href="/docs/linux/man/7-alter_role/">ALTER_ROLE</a></b>(7))</p>
