---
title: "commit(7)"
name: "commit"
section: "7"
letter: "c"
url: "/docs/linux/man/7-commit/"
description: "commit – commit the current transaction"
---

<p>COMMIT – commit the current transaction</p> <h2>SYNOPSIS</h2>
<pre><code>COMMIT [ WORK | TRANSACTION ] [ AND [ NO ] CHAIN ]</code></pre><h2>DESCRIPTION</h2>
<p><b>COMMIT</b> commits the current transaction. All changes made by the transaction become visible to others and are guaranteed to be durable if a crash occurs.</p> <h2>PARAMETERS</h2>
<p>WORK <br/> TRANSACTION</p>
<p>Optional key words. They have no effect.</p>
<p>AND CHAIN</p>
<p>If AND CHAIN is specified, a new transaction is immediately started with the same transaction characteristics (see SET TRANSACTION (<b><a href="/docs/linux/man/7-set_transaction/">SET_TRANSACTION</a></b>(7))) as the just finished one. Otherwise, no new transaction is started.</p> <h2>NOTES</h2>
<p>Use <b><a href="/docs/linux/man/7-rollback/">ROLLBACK</a></b>(7) to abort a transaction.</p>
<p>Issuing <b>COMMIT</b> when not inside a transaction does no harm, but it will provoke a warning message. <b>COMMIT AND CHAIN</b> when not inside a transaction is an error.</p> <h2>EXAMPLES</h2>
<p>To commit the current transaction and make all changes permanent:</p>
 <pre>COMMIT;</pre> <h2>COMPATIBILITY</h2>
<p>The command <b>COMMIT</b> conforms to the SQL standard. The form COMMIT TRANSACTION is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-begin/">BEGIN</a></b>(7), <b><a href="/docs/linux/man/7-rollback/">ROLLBACK</a></b>(7)</p>
