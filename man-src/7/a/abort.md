---
title: "abort(7)"
name: "abort"
section: "7"
letter: "a"
url: "/docs/linux/man/7-abort/"
description: "abort – abort the current transaction"
---

<p>ABORT – abort the current transaction</p> <h2>SYNOPSIS</h2>
<pre><code>ABORT [ WORK | TRANSACTION ] [ AND [ NO ] CHAIN ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ABORT</b> rolls back the current transaction and causes all the updates made by the transaction to be discarded. This command is identical in behavior to the standard SQL command <b>ROLLBACK</b>, and is present only for historical reasons.</p> <h2>PARAMETERS</h2>
<p>WORK <br/> TRANSACTION</p>
<p>Optional key words. They have no effect.</p>
<p>AND CHAIN</p>
<p>If AND CHAIN is specified, a new transaction is immediately started with the same transaction characteristics (see <b>SET TRANSACTION</b>) as the just finished one. Otherwise, no new transaction is started.</p> <h2>NOTES</h2>
<p>Use <b>COMMIT</b> to successfully terminate a transaction.</p>
<p>Issuing <b>ABORT</b> outside of a transaction block emits a warning and otherwise has no effect.</p> <h2>EXAMPLES</h2>
<p>To abort all changes:</p>
 <pre>ABORT;</pre> <h2>COMPATIBILITY</h2>
<p>This command is a PostgreSQL extension present for historical reasons. <b>ROLLBACK</b> is the equivalent standard SQL command.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-begin/">BEGIN</a></b>(7), <b><a href="/docs/linux/man/7-commit/">COMMIT</a></b>(7), <b><a href="/docs/linux/man/7-rollback/">ROLLBACK</a></b>(7)</p>
