---
title: "create_group(7)"
name: "create_group"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_group/"
description: "create_group – define a new database role"
---

<p>CREATE_GROUP – define a new database role</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE GROUP name [ [ WITH ] option [ ... ] ]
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
<p><b>CREATE GROUP</b> is now an alias for CREATE ROLE (<b><a href="/docs/linux/man/7-create_role/">CREATE_ROLE</a></b>(7)).</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>CREATE GROUP</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE ROLE (<b><a href="/docs/linux/man/7-create_role/">CREATE_ROLE</a></b>(7))</p>
