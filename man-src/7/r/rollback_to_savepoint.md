---
title: "rollback_to_savepoint(7)"
name: "rollback_to_savepoint"
section: "7"
letter: "r"
url: "/docs/linux/man/7-rollback_to_savepoint/"
description: "rollback_to_savepoint – roll back to a savepoint"
---

<p>ROLLBACK_TO_SAVEPOINT – roll back to a savepoint</p> <h2>SYNOPSIS</h2>
<pre><code>ROLLBACK [ WORK | TRANSACTION ] TO [ SAVEPOINT ] savepoint_name</code></pre><h2>DESCRIPTION</h2>
<p>Roll back all commands that were executed after the savepoint was established and then start a new subtransaction at the same transaction level. The savepoint remains valid and can be rolled back to again later, if needed.</p>
<p><b>ROLLBACK TO SAVEPOINT</b> implicitly destroys all savepoints that were established after the named savepoint.</p> <h2>PARAMETERS</h2>
<p><i>savepoint_name</i></p>
<p>The savepoint to roll back to.</p> <h2>NOTES</h2>
<p>Use <b>RELEASE SAVEPOINT</b> to destroy a savepoint without discarding the effects of commands executed after it was established.</p>
<p>Specifying a savepoint name that has not been established is an error.</p>
<p>Cursors have somewhat non-transactional behavior with respect to savepoints. Any cursor that is opened inside a savepoint will be closed when the savepoint is rolled back. If a previously opened cursor is affected by a <b>FETCH</b> or <b>MOVE</b> command inside a savepoint that is later rolled back, the cursor remains at the position that <b>FETCH</b> left it pointing to (that is, the cursor motion caused by <b>FETCH</b> is not rolled back). Closing a cursor is not undone by rolling back, either. However, other side-effects caused by the cursor's query (such as side-effects of volatile functions called by the query) <i>are</i> rolled back if they occur during a savepoint that is later rolled back. A cursor whose execution causes a transaction to abort is put in a cannot-execute state, so while the transaction can be restored using <b>ROLLBACK TO SAVEPOINT</b>, the cursor can no longer be used.</p> <h2>EXAMPLES</h2>
<p>To undo the effects of the commands executed after my_savepoint was established:</p>
 <pre>ROLLBACK TO SAVEPOINT my_savepoint;</pre> <p>Cursor positions are not affected by savepoint rollback:</p>
 <pre>BEGIN;
DECLARE foo CURSOR FOR SELECT 1 UNION SELECT 2;
SAVEPOINT foo;
FETCH 1 FROM foo;
 ?column?
----------
        1
ROLLBACK TO SAVEPOINT foo;
FETCH 1 FROM foo;
 ?column?
----------
        2
COMMIT;</pre> <h2>COMPATIBILITY</h2>
<p>The SQL standard specifies that the key word SAVEPOINT is mandatory, but PostgreSQL and Oracle allow it to be omitted. SQL allows only WORK, not TRANSACTION, as a noise word after ROLLBACK. Also, SQL has an optional clause AND [ NO ] CHAIN which is not currently supported by PostgreSQL. Otherwise, this command conforms to the SQL standard.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-begin/">BEGIN</a></b>(7), <b><a href="/docs/linux/man/7-commit/">COMMIT</a></b>(7), RELEASE SAVEPOINT (<b><a href="/docs/linux/man/7-release_savepoint/">RELEASE_SAVEPOINT</a></b>(7)), <b><a href="/docs/linux/man/7-rollback/">ROLLBACK</a></b>(7), <b><a href="/docs/linux/man/7-savepoint/">SAVEPOINT</a></b>(7)</p>
