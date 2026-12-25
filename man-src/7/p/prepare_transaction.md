---
title: "prepare_transaction(7)"
name: "prepare_transaction"
section: "7"
letter: "p"
url: "/docs/linux/man/7-prepare_transaction/"
description: "prepare_transaction – prepare the current transaction for two-phase commit"
---

<p>PREPARE_TRANSACTION – prepare the current transaction for two-phase commit</p> <h2>SYNOPSIS</h2>
<pre><code>PREPARE TRANSACTION transaction_id</code></pre><h2>DESCRIPTION</h2>
<p><b>PREPARE TRANSACTION</b> prepares the current transaction for two-phase commit. After this command, the transaction is no longer associated with the current session; instead, its state is fully stored on disk, and there is a very high probability that it can be committed successfully, even if a database crash occurs before the commit is requested.</p>
<p>Once prepared, a transaction can later be committed or rolled back with <b>COMMIT PREPARED</b> or <b>ROLLBACK PREPARED</b>, respectively. Those commands can be issued from any session, not only the one that executed the original transaction.</p>
<p>From the point of view of the issuing session, <b>PREPARE TRANSACTION</b> is not unlike a <b>ROLLBACK</b> command: after executing it, there is no active current transaction, and the effects of the prepared transaction are no longer visible. (The effects will become visible again if the transaction is committed.)</p>
<p>If the <b>PREPARE TRANSACTION</b> command fails for any reason, it becomes a <b>ROLLBACK</b>: the current transaction is canceled.</p> <h2>PARAMETERS</h2>
<p><i>transaction_id</i></p>
<p>An arbitrary identifier that later identifies this transaction for <b>COMMIT PREPARED</b> or <b>ROLLBACK PREPARED</b>. The identifier must be written as a string literal, and must be less than 200 bytes long. It must not be the same as the identifier used for any currently prepared transaction.</p> <h2>NOTES</h2>
<p><b>PREPARE TRANSACTION</b> is not intended for use in applications or interactive sessions. Its purpose is to allow an external transaction manager to perform atomic global transactions across multiple databases or other transactional resources. Unless you're writing a transaction manager, you probably shouldn't be using <b>PREPARE TRANSACTION</b>.</p>
<p>This command must be used inside a transaction block. Use <b>BEGIN</b> to start one.</p>
<p>It is not currently allowed to <b>PREPARE</b> a transaction that has executed any operations involving temporary tables or the session's temporary namespace, created any cursors WITH HOLD, or executed <b>LISTEN</b>, <b>UNLISTEN</b>, or <b>NOTIFY</b>. Those features are too tightly tied to the current session to be useful in a transaction to be prepared.</p>
<p>If the transaction modified any run-time parameters with <b>SET</b> (without the LOCAL option), those effects persist after <b>PREPARE TRANSACTION</b>, and will not be affected by any later <b>COMMIT PREPARED</b> or <b>ROLLBACK PREPARED</b>. Thus, in this one respect <b>PREPARE TRANSACTION</b> acts more like <b>COMMIT</b> than <b>ROLLBACK</b>.</p>
<p>All currently available prepared transactions are listed in the pg_prepared_xacts system view.</p>

<p><br/>
<b>Caution</b>
</p><p>It is unwise to leave transactions in the prepared state for a long time. This will interfere with the ability of <b>VACUUM</b> to reclaim storage, and in extreme cases could cause the database to shut down to prevent transaction ID wraparound (see Section 24.1.5). Keep in mind also that the transaction continues to hold whatever locks it held. The intended usage of the feature is that a prepared transaction will normally be committed or rolled back as soon as an external transaction manager has verified that other databases are also prepared to commit.</p>
<p>If you have not set up an external transaction manager to track prepared transactions and ensure they get closed out promptly, it is best to keep the prepared-transaction feature disabled by setting max_prepared_transactions to zero. This will prevent accidental creation of prepared transactions that might then be forgotten and eventually cause problems.</p>
 <h2>EXAMPLES</h2>
<p>Prepare the current transaction for two-phase commit, using foobar as the transaction identifier:</p>
 <pre>PREPARE TRANSACTION 'foobar';</pre> <h2>COMPATIBILITY</h2>
<p><b>PREPARE TRANSACTION</b> is a PostgreSQL extension. It is intended for use by external transaction management systems, some of which are covered by standards (such as X/Open XA), but the SQL side of those systems is not standardized.</p> <h2>SEE ALSO</h2>
<p>COMMIT PREPARED (<b><a href="/docs/linux/man/7-commit_prepared/">COMMIT_PREPARED</a></b>(7)), ROLLBACK PREPARED (<b><a href="/docs/linux/man/7-rollback_prepared/">ROLLBACK_PREPARED</a></b>(7))</p>
