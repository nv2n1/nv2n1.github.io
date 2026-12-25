---
title: "rollback(7)"
name: "rollback"
section: "7"
letter: "r"
url: "/docs/linux/man/7-rollback/"
description: "rollback – abort the current transaction"
---

<p>ROLLBACK – abort the current transaction</p> <h2>SYNOPSIS</h2>
<pre><code>ROLLBACK [ WORK | TRANSACTION ] [ AND [ NO ] CHAIN ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ROLLBACK</b> rolls back the current transaction and causes all the updates made by the transaction to be discarded.</p> <h2>PARAMETERS</h2>
<p>WORK <br/> TRANSACTION</p>
<p>Optional key words. They have no effect.</p>
<p>AND CHAIN</p>
<p>If AND CHAIN is specified, a new (not aborted) transaction is immediately started with the same transaction characteristics (see SET TRANSACTION (<b><a href="/docs/linux/man/7-set_transaction/">SET_TRANSACTION</a></b>(7))) as the just finished one. Otherwise, no new transaction is started.</p> <h2>NOTES</h2>
<p>Use <b>COMMIT</b> to successfully terminate a transaction.</p>
<p>Issuing <b>ROLLBACK</b> outside of a transaction block emits a warning and otherwise has no effect. <b>ROLLBACK AND CHAIN</b> outside of a transaction block is an error.</p> <h2>EXAMPLES</h2>
<p>To abort all changes:</p>
 <pre>ROLLBACK;</pre> <h2>COMPATIBILITY</h2>
<p>The command <b>ROLLBACK</b> conforms to the SQL standard. The form ROLLBACK TRANSACTION is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-begin/">BEGIN</a></b>(7), <b><a href="/docs/linux/man/7-commit/">COMMIT</a></b>(7), ROLLBACK TO SAVEPOINT (<b><a href="/docs/linux/man/7-rollback_to_savepoint/">ROLLBACK_TO_SAVEPOINT</a></b>(7))</p>
