---
title: "drop_database(7)"
name: "drop_database"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_database/"
description: "drop_database – remove a database"
---

<p>DROP_DATABASE – remove a database</p> <h2>SYNOPSIS</h2>
<pre><code>DROP DATABASE [ IF EXISTS ] name [ [ WITH ] ( option [, ...] ) ]
where option can be:
    FORCE</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP DATABASE</b> drops a database. It removes the catalog entries for the database and deletes the directory containing the data. It can only be executed by the database owner. It cannot be executed while you are connected to the target database. (Connect to postgres or any other database to issue this command.) Also, if anyone else is connected to the target database, this command will fail unless you use the FORCE option described below.</p>
<p><b>DROP DATABASE</b> cannot be undone. Use it with care!</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the database does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of the database to remove.</p>
<p>FORCE</p>
<p>Attempt to terminate all existing connections to the target database. It doesn't terminate if prepared transactions, active logical replication slots or subscriptions are present in the target database.</p><p>This terminates background worker connections and connections that the current user has permission to terminate with <b>pg_terminate_backend</b>, described in Section 9.28.2. If connections would remain, this command will fail.</p> <h2>NOTES</h2>
<p><b>DROP DATABASE</b> cannot be executed inside a transaction block.</p>
<p>This command cannot be executed while connected to the target database. Thus, it might be more convenient to use the program <b><a href="/docs/linux/man/1-dropdb/">dropdb</a></b>(1) instead, which is a wrapper around this command.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>DROP DATABASE</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE DATABASE (<b><a href="/docs/linux/man/7-create_database/">CREATE_DATABASE</a></b>(7))</p>
