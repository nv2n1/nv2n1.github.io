---
title: "begin(7)"
name: "begin"
section: "7"
letter: "b"
url: "/docs/linux/man/7-begin/"
description: "begin – start a transaction block"
---

<p>BEGIN – start a transaction block</p> <h2>SYNOPSIS</h2>
<pre><code>BEGIN [ WORK | TRANSACTION ] [ transaction_mode [, ...] ]
where transaction_mode is one of:
    ISOLATION LEVEL { SERIALIZABLE | REPEATABLE READ | READ COMMITTED | READ UNCOMMITTED }
    READ WRITE | READ ONLY
    [ NOT ] DEFERRABLE</code></pre><h2>DESCRIPTION</h2>
<p><b>BEGIN</b> initiates a transaction block, that is, all statements after a <b>BEGIN</b> command will be executed in a single transaction until an explicit <b>COMMIT</b> or <b>ROLLBACK</b> is given. By default (without <b>BEGIN</b>), PostgreSQL executes transactions in “autocommit” mode, that is, each statement is executed in its own transaction and a commit is implicitly performed at the end of the statement (if execution was successful, otherwise a rollback is done).</p>
<p>Statements are executed more quickly in a transaction block, because transaction start/commit requires significant CPU and disk activity. Execution of multiple statements inside a transaction is also useful to ensure consistency when making several related changes: other sessions will be unable to see the intermediate states wherein not all the related updates have been done.</p>
<p>If the isolation level, read/write mode, or deferrable mode is specified, the new transaction has those characteristics, as if <b>SET TRANSACTION</b> was executed.</p> <h2>PARAMETERS</h2>
<p>WORK <br/> TRANSACTION</p>
<p>Optional key words. They have no effect.</p>
<p>Refer to SET TRANSACTION (<b><a href="/docs/linux/man/7-set_transaction/">SET_TRANSACTION</a></b>(7)) for information on the meaning of the other parameters to this statement.</p> <h2>NOTES</h2>
<p><b>START TRANSACTION</b> has the same functionality as <b>BEGIN</b>.</p>
<p>Use <b>COMMIT</b> or <b>ROLLBACK</b> to terminate a transaction block.</p>
<p>Issuing <b>BEGIN</b> when already inside a transaction block will provoke a warning message. The state of the transaction is not affected. To nest transactions within a transaction block, use savepoints (see <b><a href="/docs/linux/man/7-savepoint/">SAVEPOINT</a></b>(7)).</p>
<p>For reasons of backwards compatibility, the commas between successive <i>transaction_modes</i> can be omitted.</p> <h2>EXAMPLES</h2>
<p>To begin a transaction block:</p>
 <pre>BEGIN;</pre> <h2>COMPATIBILITY</h2>
<p><b>BEGIN</b> is a PostgreSQL language extension. It is equivalent to the SQL-standard command <b>START TRANSACTION</b>, whose reference page contains additional compatibility information.</p>
<p>The DEFERRABLE <i>transaction_mode</i> is a PostgreSQL language extension.</p>
<p>Incidentally, the BEGIN key word is used for a different purpose in embedded SQL. You are advised to be careful about the transaction semantics when porting database applications.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-commit/">COMMIT</a></b>(7), <b><a href="/docs/linux/man/7-rollback/">ROLLBACK</a></b>(7), START TRANSACTION (<b><a href="/docs/linux/man/7-start_transaction/">START_TRANSACTION</a></b>(7)), <b><a href="/docs/linux/man/7-savepoint/">SAVEPOINT</a></b>(7)</p>
