---
title: "start_transaction(7)"
name: "start_transaction"
section: "7"
letter: "s"
url: "/docs/linux/man/7-start_transaction/"
description: "start_transaction – start a transaction block"
---

<p>START_TRANSACTION – start a transaction block</p> <h2>SYNOPSIS</h2>
<pre><code>START TRANSACTION [ transaction_mode [, ...] ]
where transaction_mode is one of:
    ISOLATION LEVEL { SERIALIZABLE | REPEATABLE READ | READ COMMITTED | READ UNCOMMITTED }
    READ WRITE | READ ONLY
    [ NOT ] DEFERRABLE</code></pre><h2>DESCRIPTION</h2>
<p>This command begins a new transaction block. If the isolation level, read/write mode, or deferrable mode is specified, the new transaction has those characteristics, as if <b>SET TRANSACTION</b> was executed. This is the same as the <b>BEGIN</b> command.</p> <h2>PARAMETERS</h2>
<p>Refer to SET TRANSACTION (<b><a href="/docs/linux/man/7-set_transaction/">SET_TRANSACTION</a></b>(7)) for information on the meaning of the parameters to this statement.</p> <h2>COMPATIBILITY</h2>
<p>In the standard, it is not necessary to issue <b>START TRANSACTION</b> to start a transaction block: any SQL command implicitly begins a block. PostgreSQL's behavior can be seen as implicitly issuing a <b>COMMIT</b> after each command that does not follow <b>START TRANSACTION</b> (or <b>BEGIN</b>), and it is therefore often called “autocommit”. Other relational database systems might offer an autocommit feature as a convenience.</p>
<p>The DEFERRABLE <i>transaction_mode</i> is a PostgreSQL language extension.</p>
<p>The SQL standard requires commas between successive <i>transaction_modes</i>, but for historical reasons PostgreSQL allows the commas to be omitted.</p>
<p>See also the compatibility section of SET TRANSACTION (<b><a href="/docs/linux/man/7-set_transaction/">SET_TRANSACTION</a></b>(7)).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-begin/">BEGIN</a></b>(7), <b><a href="/docs/linux/man/7-commit/">COMMIT</a></b>(7), <b><a href="/docs/linux/man/7-rollback/">ROLLBACK</a></b>(7), <b><a href="/docs/linux/man/7-savepoint/">SAVEPOINT</a></b>(7), SET TRANSACTION (<b><a href="/docs/linux/man/7-set_transaction/">SET_TRANSACTION</a></b>(7))</p>
