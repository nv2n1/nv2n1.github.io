---
title: "savepoint(7)"
name: "savepoint"
section: "7"
letter: "s"
url: "/docs/linux/man/7-savepoint/"
description: "savepoint – define a new savepoint within the current transaction"
---

<p>SAVEPOINT – define a new savepoint within the current transaction</p> <h2>SYNOPSIS</h2>
<pre><code>SAVEPOINT savepoint_name</code></pre><h2>DESCRIPTION</h2>
<p><b>SAVEPOINT</b> establishes a new savepoint within the current transaction.</p>
<p>A savepoint is a special mark inside a transaction that allows all commands that are executed after it was established to be rolled back, restoring the transaction state to what it was at the time of the savepoint.</p> <h2>PARAMETERS</h2>
<p><i>savepoint_name</i></p>
<p>The name to give to the new savepoint. If savepoints with the same name already exist, they will be inaccessible until newer identically-named savepoints are released.</p> <h2>NOTES</h2>
<p>Use <b>ROLLBACK TO</b> to rollback to a savepoint. Use <b>RELEASE SAVEPOINT</b> to destroy a savepoint, keeping the effects of commands executed after it was established.</p>
<p>Savepoints can only be established when inside a transaction block. There can be multiple savepoints defined within a transaction.</p> <h2>EXAMPLES</h2>
<p>To establish a savepoint and later undo the effects of all commands executed after it was established:</p>
 <pre>BEGIN;
    INSERT INTO table1 VALUES (1);
    SAVEPOINT my_savepoint;
    INSERT INTO table1 VALUES (2);
    ROLLBACK TO SAVEPOINT my_savepoint;
    INSERT INTO table1 VALUES (3);
COMMIT;</pre> <p>The above transaction will insert the values 1 and 3, but not 2.</p>
<p>To establish and later destroy a savepoint:</p>
 <pre>BEGIN;
    INSERT INTO table1 VALUES (3);
    SAVEPOINT my_savepoint;
    INSERT INTO table1 VALUES (4);
    RELEASE SAVEPOINT my_savepoint;
COMMIT;</pre> <p>The above transaction will insert both 3 and 4.</p>
<p>To use a single savepoint name:</p>
 <pre>BEGIN;
    INSERT INTO table1 VALUES (1);
    SAVEPOINT my_savepoint;
    INSERT INTO table1 VALUES (2);
    SAVEPOINT my_savepoint;
    INSERT INTO table1 VALUES (3);
    -- rollback to the second savepoint
    ROLLBACK TO SAVEPOINT my_savepoint;
    SELECT * FROM table1;               -- shows rows 1 and 2
    -- release the second savepoint
    RELEASE SAVEPOINT my_savepoint;
    -- rollback to the first savepoint
    ROLLBACK TO SAVEPOINT my_savepoint;
    SELECT * FROM table1;               -- shows only row 1
COMMIT;</pre> <p>The above transaction shows row 3 being rolled back first, then row 2.</p> <h2>COMPATIBILITY</h2>
<p>SQL requires a savepoint to be destroyed automatically when another savepoint with the same name is established. In PostgreSQL, the old savepoint is kept, though only the more recent one will be used when rolling back or releasing. (Releasing the newer savepoint with <b>RELEASE SAVEPOINT</b> will cause the older one to again become accessible to <b>ROLLBACK TO SAVEPOINT</b> and <b>RELEASE SAVEPOINT</b>.) Otherwise, <b>SAVEPOINT</b> is fully SQL conforming.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-begin/">BEGIN</a></b>(7), <b><a href="/docs/linux/man/7-commit/">COMMIT</a></b>(7), RELEASE SAVEPOINT (<b><a href="/docs/linux/man/7-release_savepoint/">RELEASE_SAVEPOINT</a></b>(7)), <b><a href="/docs/linux/man/7-rollback/">ROLLBACK</a></b>(7), ROLLBACK TO SAVEPOINT (<b><a href="/docs/linux/man/7-rollback_to_savepoint/">ROLLBACK_TO_SAVEPOINT</a></b>(7))</p>
