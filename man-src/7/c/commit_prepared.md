---
title: "commit_prepared(7)"
name: "commit_prepared"
section: "7"
letter: "c"
url: "/docs/linux/man/7-commit_prepared/"
description: "commit_prepared – commit a transaction that was earlier prepared for two-phase commit"
---

<p>COMMIT_PREPARED – commit a transaction that was earlier prepared for two-phase commit</p> <h2>SYNOPSIS</h2>
<pre><code>COMMIT PREPARED transaction_id</code></pre><h2>DESCRIPTION</h2>
<p><b>COMMIT PREPARED</b> commits a transaction that is in prepared state.</p> <h2>PARAMETERS</h2>
<p><i>transaction_id</i></p>
<p>The transaction identifier of the transaction that is to be committed.</p> <h2>NOTES</h2>
<p>To commit a prepared transaction, you must be either the same user that executed the transaction originally, or a superuser. But you do not have to be in the same session that executed the transaction.</p>
<p>This command cannot be executed inside a transaction block. The prepared transaction is committed immediately.</p>
<p>All currently available prepared transactions are listed in the pg_prepared_xacts system view.</p> <h2>EXAMPLES</h2>
<p>Commit the transaction identified by the transaction identifier foobar:</p>
 <pre>COMMIT PREPARED 'foobar';</pre> <h2>COMPATIBILITY</h2>
<p><b>COMMIT PREPARED</b> is a PostgreSQL extension. It is intended for use by external transaction management systems, some of which are covered by standards (such as X/Open XA), but the SQL side of those systems is not standardized.</p> <h2>SEE ALSO</h2>
<p>PREPARE TRANSACTION (<b><a href="/docs/linux/man/7-prepare_transaction/">PREPARE_TRANSACTION</a></b>(7)), ROLLBACK PREPARED (<b><a href="/docs/linux/man/7-rollback_prepared/">ROLLBACK_PREPARED</a></b>(7))</p>
