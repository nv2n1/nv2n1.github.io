---
title: "release_savepoint(7)"
name: "release_savepoint"
section: "7"
letter: "r"
url: "/docs/linux/man/7-release_savepoint/"
description: "release_savepoint – release a previously defined savepoint"
---

<p>RELEASE_SAVEPOINT – release a previously defined savepoint</p> <h2>SYNOPSIS</h2>
<pre><code>RELEASE [ SAVEPOINT ] savepoint_name</code></pre><h2>DESCRIPTION</h2>
<p><b>RELEASE SAVEPOINT</b> releases the named savepoint and all active savepoints that were created after the named savepoint, and frees their resources. All changes made since the creation of the savepoint that didn't already get rolled back are merged into the transaction or savepoint that was active when the named savepoint was created. Changes made after <b>RELEASE SAVEPOINT</b> will also be part of this active transaction or savepoint.</p> <h2>PARAMETERS</h2>
<p><i>savepoint_name</i></p>
<p>The name of the savepoint to release.</p> <h2>NOTES</h2>
<p>Specifying a savepoint name that was not previously defined is an error.</p>
<p>It is not possible to release a savepoint when the transaction is in an aborted state; to do that, use ROLLBACK TO SAVEPOINT (<b><a href="/docs/linux/man/7-rollback_to_savepoint/">ROLLBACK_TO_SAVEPOINT</a></b>(7)).</p>
<p>If multiple savepoints have the same name, only the most recently defined unreleased one is released. Repeated commands will release progressively older savepoints.</p> <h2>EXAMPLES</h2>
<p>To establish and later release a savepoint:</p>
 <pre>BEGIN;
    INSERT INTO table1 VALUES (3);
    SAVEPOINT my_savepoint;
    INSERT INTO table1 VALUES (4);
    RELEASE SAVEPOINT my_savepoint;
COMMIT;</pre> <p>The above transaction will insert both 3 and 4.</p>
<p>A more complex example with multiple nested subtransactions:</p>
 <pre>BEGIN;
    INSERT INTO table1 VALUES (1);
    SAVEPOINT sp1;
    INSERT INTO table1 VALUES (2);
    SAVEPOINT sp2;
    INSERT INTO table1 VALUES (3);
    RELEASE SAVEPOINT sp2;
    INSERT INTO table1 VALUES (4))); -- generates an error</pre> <p>In this example, the application requests the release of the savepoint sp2, which inserted 3. This changes the insert's transaction context to sp1. When the statement attempting to insert value 4 generates an error, the insertion of 2 and 4 are lost because they are in the same, now-rolled back savepoint, and value 3 is in the same transaction context. The application can now only choose one of these two commands, since all other commands will be ignored:</p>
 <pre>ROLLBACK;
ROLLBACK TO SAVEPOINT sp1;</pre> <p>Choosing <b>ROLLBACK</b> will abort everything, including value 1, whereas <b>ROLLBACK TO SAVEPOINT sp1</b> will retain value 1 and allow the transaction to continue.</p> <h2>COMPATIBILITY</h2>
<p>This command conforms to the SQL standard. The standard specifies that the key word SAVEPOINT is mandatory, but PostgreSQL allows it to be omitted.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-begin/">BEGIN</a></b>(7), <b><a href="/docs/linux/man/7-commit/">COMMIT</a></b>(7), <b><a href="/docs/linux/man/7-rollback/">ROLLBACK</a></b>(7), ROLLBACK TO SAVEPOINT (<b><a href="/docs/linux/man/7-rollback_to_savepoint/">ROLLBACK_TO_SAVEPOINT</a></b>(7)), <b><a href="/docs/linux/man/7-savepoint/">SAVEPOINT</a></b>(7)</p>
