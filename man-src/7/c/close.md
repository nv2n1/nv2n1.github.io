---
title: "close(7)"
name: "close"
section: "7"
letter: "c"
url: "/docs/linux/man/7-close/"
description: "close – close a cursor"
---

<p>CLOSE – close a cursor</p> <h2>SYNOPSIS</h2>
<pre><code>CLOSE { name | ALL }</code></pre><h2>DESCRIPTION</h2>
<p><b>CLOSE</b> frees the resources associated with an open cursor. After the cursor is closed, no subsequent operations are allowed on it. A cursor should be closed when it is no longer needed.</p>
<p>Every non-holdable open cursor is implicitly closed when a transaction is terminated by <b>COMMIT</b> or <b>ROLLBACK</b>. A holdable cursor is implicitly closed if the transaction that created it aborts via <b>ROLLBACK</b>. If the creating transaction successfully commits, the holdable cursor remains open until an explicit <b>CLOSE</b> is executed, or the client disconnects.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of an open cursor to close.</p>
<p>ALL</p>
<p>Close all open cursors.</p> <h2>NOTES</h2>
<p>PostgreSQL does not have an explicit <b>OPEN</b> cursor statement; a cursor is considered open when it is declared. Use the <b>DECLARE</b> statement to declare a cursor.</p>
<p>You can see all available cursors by querying the pg_cursors system view.</p>
<p>If a cursor is closed after a savepoint which is later rolled back, the <b>CLOSE</b> is not rolled back; that is, the cursor remains closed.</p> <h2>EXAMPLES</h2>
<p>Close the cursor liahona:</p>
 <pre>CLOSE liahona;</pre> <h2>COMPATIBILITY</h2>
<p><b>CLOSE</b> is fully conforming with the SQL standard. <b>CLOSE ALL</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-declare/">DECLARE</a></b>(7), <b><a href="/docs/linux/man/7-fetch/">FETCH</a></b>(7), <b><a href="/docs/linux/man/7-move/">MOVE</a></b>(7)</p>
