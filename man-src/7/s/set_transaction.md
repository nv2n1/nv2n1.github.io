---
title: "set_transaction(7)"
name: "set_transaction"
section: "7"
letter: "s"
url: "/docs/linux/man/7-set_transaction/"
description: "set_transaction – set the characteristics of the current transaction"
---

<p>SET_TRANSACTION – set the characteristics of the current transaction</p> <h2>SYNOPSIS</h2>
<pre><code>SET TRANSACTION transaction_mode [, ...]
SET TRANSACTION SNAPSHOT snapshot_id
SET SESSION CHARACTERISTICS AS TRANSACTION transaction_mode [, ...]
where transaction_mode is one of:
    ISOLATION LEVEL { SERIALIZABLE | REPEATABLE READ | READ COMMITTED | READ UNCOMMITTED }
    READ WRITE | READ ONLY
    [ NOT ] DEFERRABLE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>SET TRANSACTION</b> command sets the characteristics of the current transaction. It has no effect on any subsequent transactions. <b>SET SESSION CHARACTERISTICS</b> sets the default transaction characteristics for subsequent transactions of a session. These defaults can be overridden by <b>SET TRANSACTION</b> for an individual transaction.</p>
<p>The available transaction characteristics are the transaction isolation level, the transaction access mode (read/write or read-only), and the deferrable mode. In addition, a snapshot can be selected, though only for the current transaction, not as a session default.</p>
<p>The isolation level of a transaction determines what data the transaction can see when other transactions are running concurrently:</p>
<p>READ COMMITTED</p>
<p>A statement can only see rows committed before it began. This is the default.</p>
<p>REPEATABLE READ</p>
<p>All statements of the current transaction can only see rows committed before the first query or data-modification statement was executed in this transaction.</p>
<p>SERIALIZABLE</p>
<p>All statements of the current transaction can only see rows committed before the first query or data-modification statement was executed in this transaction. If a pattern of reads and writes among concurrent serializable transactions would create a situation which could not have occurred for any serial (one-at-a-time) execution of those transactions, one of them will be rolled back with a serialization_failure error.</p><p>The SQL standard defines one additional level, READ UNCOMMITTED. In PostgreSQL READ UNCOMMITTED is treated as READ COMMITTED.</p><p>The transaction isolation level cannot be changed after the first query or data-modification statement (<b>SELECT</b>, <b>INSERT</b>, <b>DELETE</b>, <b>UPDATE</b>, <b>MERGE</b>, <b>FETCH</b>, or <b>COPY</b>) of a transaction has been executed. See Chapter 13 for more information about transaction isolation and concurrency control.</p>
<p>The transaction access mode determines whether the transaction is read/write or read-only. Read/write is the default. When a transaction is read-only, the following SQL commands are disallowed: <b>INSERT</b>, <b>UPDATE</b>, <b>DELETE</b>, <b>MERGE</b>, and <b>COPY FROM</b> if the table they would write to is not a temporary table; all CREATE, ALTER, and DROP commands; COMMENT, GRANT, REVOKE, TRUNCATE; and EXPLAIN ANALYZE and EXECUTE if the command they would execute is among those listed. This is a high-level notion of read-only that does not prevent all writes to disk.</p>
<p>The DEFERRABLE transaction property has no effect unless the transaction is also SERIALIZABLE and READ ONLY. When all three of these properties are selected for a transaction, the transaction may block when first acquiring its snapshot, after which it is able to run without the normal overhead of a SERIALIZABLE transaction and without any risk of contributing to or being canceled by a serialization failure. This mode is well suited for long-running reports or backups.</p>
<p>The SET TRANSACTION SNAPSHOT command allows a new transaction to run with the same snapshot as an existing transaction. The pre-existing transaction must have exported its snapshot with the pg_export_snapshot function (see Section 9.28.5). That function returns a snapshot identifier, which must be given to SET TRANSACTION SNAPSHOT to specify which snapshot is to be imported. The identifier must be written as a string literal in this command, for example '00000003-0000001B-1'. SET TRANSACTION SNAPSHOT can only be executed at the start of a transaction, before the first query or data-modification statement (<b>SELECT</b>, <b>INSERT</b>, <b>DELETE</b>, <b>UPDATE</b>, <b>MERGE</b>, <b>FETCH</b>, or <b>COPY</b>) of the transaction. Furthermore, the transaction must already be set to SERIALIZABLE or REPEATABLE READ isolation level (otherwise, the snapshot would be discarded immediately, since READ COMMITTED mode takes a new snapshot for each command). If the importing transaction uses SERIALIZABLE isolation level, then the transaction that exported the snapshot must also use that isolation level. Also, a non-read-only serializable transaction cannot import a snapshot from a read-only transaction.</p> <h2>NOTES</h2>
<p>If <b>SET TRANSACTION</b> is executed without a prior <b>START TRANSACTION</b> or <b>BEGIN</b>, it emits a warning and otherwise has no effect.</p>
<p>It is possible to dispense with <b>SET TRANSACTION</b> by instead specifying the desired <i>transaction_modes</i> in <b>BEGIN</b> or <b>START TRANSACTION</b>. But that option is not available for <b>SET TRANSACTION SNAPSHOT</b>.</p>
<p>The session default transaction modes can also be set or examined via the configuration parameters default_transaction_isolation, default_transaction_read_only, and default_transaction_deferrable. (In fact <b>SET SESSION CHARACTERISTICS</b> is just a verbose equivalent for setting these variables with <b>SET</b>.) This means the defaults can be set in the configuration file, via <b>ALTER DATABASE</b>, etc. Consult Chapter 19 for more information.</p>
<p>The current transaction's modes can similarly be set or examined via the configuration parameters transaction_isolation, transaction_read_only, and transaction_deferrable. Setting one of these parameters acts the same as the corresponding <b>SET TRANSACTION</b> option, with the same restrictions on when it can be done. However, these parameters cannot be set in the configuration file, or from any source other than live SQL.</p> <h2>EXAMPLES</h2>
<p>To begin a new transaction with the same snapshot as an already existing transaction, first export the snapshot from the existing transaction. That will return the snapshot identifier, for example:</p>
 <pre>BEGIN TRANSACTION ISOLATION LEVEL REPEATABLE READ;
SELECT pg_export_snapshot();
 pg_export_snapshot
---------------------
 00000003-0000001B-1
(1 row)</pre> <p>Then give the snapshot identifier in a <b>SET TRANSACTION SNAPSHOT</b> command at the beginning of the newly opened transaction:</p>
 <pre>BEGIN TRANSACTION ISOLATION LEVEL REPEATABLE READ;
SET TRANSACTION SNAPSHOT '00000003-0000001B-1';</pre> <h2>COMPATIBILITY</h2>
<p>These commands are defined in the SQL standard, except for the DEFERRABLE transaction mode and the <b>SET TRANSACTION SNAPSHOT</b> form, which are PostgreSQL extensions.</p>
<p>SERIALIZABLE is the default transaction isolation level in the standard. In PostgreSQL the default is ordinarily READ COMMITTED, but you can change it as mentioned above.</p>
<p>In the SQL standard, there is one other transaction characteristic that can be set with these commands: the size of the diagnostics area. This concept is specific to embedded SQL, and therefore is not implemented in the PostgreSQL server.</p>
<p>The SQL standard requires commas between successive <i>transaction_modes</i>, but for historical reasons PostgreSQL allows the commas to be omitted.</p>
