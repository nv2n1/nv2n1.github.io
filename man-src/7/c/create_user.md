---
title: "create_user(7)"
name: "create_user"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_user/"
description: "create_user – define a new database role"
---

<p>CREATE_USER – define a new database role</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE USER name [ [ WITH ] option [ ... ] ]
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
    | IN ROLE role_name [, ...]
    | IN GROUP role_name [, ...]
    | ROLE role_name [, ...]
    | ADMIN role_name [, ...]
    | USER role_name [, ...]
    | SYSID uid</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE USER</b> is now an alias for <b>CREATE ROLE</b>. The only difference is that when the command is spelled <b>CREATE USER</b>, LOGIN is assumed by default, whereas NOLOGIN is assumed when the command is spelled <b>CREATE ROLE</b>.</p> <h2>COMPATIBILITY</h2>
<p>The <b>CREATE USER</b> statement is a PostgreSQL extension. The SQL standard leaves the definition of users to the implementation.</p> <h2>SEE ALSO</h2>
<p>CREATE ROLE (<b><a href="/docs/linux/man/7-create_role/">CREATE_ROLE</a></b>(7))</p>
