---
title: "MongoDB::ClientSession(3)"
name: "mongodb-clientsession"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-clientsession/"
description: "MongoDB::ClientSession – MongoDB session and transaction management"
---

<p>MongoDB::ClientSession – MongoDB session and transaction management</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    my $session = $client-&gt;start_session( $options );
    # use session in operations
    my $result = $collection-&gt;find( { id =&gt; 1 }, { session =&gt; $session } );
    # use sessions for transactions
    $session-&gt;start_transaction;
    ...
    if ( $ok ) {
        $session-&gt;commit_transaction;
    }
    else {
        $session-&gt;abort_transaction;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class encapsulates an active session for use with the current client. Sessions support is new with MongoDB 3.6, and can be used in replica set and sharded MongoDB clusters.</p> <h3>Explicit and Implicit Sessions</h3>
<p>If you specifically apply a session to an operation, then the operation will be performed with that session id. If you do not provide a session for an operation, and the server supports sessions, then an implicit session will be created and used for this operation.</p>
<p>The only exception to this is for unacknowledged writes - the driver will not provide an implicit session for this, and if you provide a session then the driver will raise an error.</p> <h3>Cursors</h3>
<p>During cursors, if a session is not provided then an implicit session will be created which is then used for the lifetime of the cursor. If you provide a session, then note that ending the session and then continuing to use the cursor will raise an error.</p> <h3>Thread Safety</h3>
<p><b>NOTE</b>: Per threads documentation, use of Perl threads is discouraged by the maintainers of Perl and the MongoDB Perl driver does not test or provide support for use with threads.</p>
<p>Sessions are NOT thread safe, and should only be used by one thread at a time. Using a session across multiple threads is unsupported and unexpected issues and errors may occur. Note that the driver does not check for multi-threaded use.</p> <h3>Transactions</h3>
<p>A session may be associated with at most one open transaction (on MongoDB 4.0+). For detailed instructions on how to use transactions with drivers, see the MongoDB manual page: Transactions &lt;https://docs.mongodb.com/master/core/transactions&gt;.</p> <h2>ATTRIBUTES</h2> <h3>client</h3>
<p>The client this session was created using. Sessions may only be used with the client that created them.</p> <h3>cluster_time</h3>
<p>Stores the last received $clusterTime for the client session. This is an opaque value, to set it use the advance_cluster_time function.</p> <h3>options</h3>
<p>Options provided for this particular session. Available options include:</p>
<ul> <li>&quot;causalConsistency&quot; - If true, will enable causalConsistency for this session. For more information, see MongoDB documentation on Causal Consistency &lt;https://docs.mongodb.com/manual/core/read-isolation-consistency-recency/#causal-consistency&gt;. Note that causalConsistency does not apply for unacknowledged writes. Defaults to true.</li> <li>&quot;defaultTransactionOptions&quot; - Options to use by default for transactions created with this session. If when creating a transaction, none or only some of the transaction options are defined, these options will be used as a fallback. Defaults to inheriting from the parent client. See &quot;start_transaction&quot; for available options.</li>
</ul> <h3>operation_time</h3>
<p>The last operation time. This is updated when an operation is performed during this session, or when &quot;advance_operation_time&quot; is called. Used for causal consistency.</p> <h2>METHODS</h2> <h3>session_id</h3>
<p>The session id for this particular session. This should be considered an opaque value. If &quot;end_session&quot; has been called, this returns &quot;undef&quot;.</p> <h3>get_latest_cluster_time</h3>
<pre>    my $cluster_time = $session-&gt;get_latest_cluster_time;
</pre>
<p>Returns the latest cluster time, when compared with this session's recorded cluster time and the main client cluster time. If neither is defined, returns undef.</p> <h3>advance_cluster_time</h3>
<pre>    $session-&gt;advance_cluster_time( $cluster_time );
</pre>
<p>Update the $clusterTime for this session. Stores the value in &quot;cluster_time&quot;. If the cluster time provided is more recent than the sessions current cluster time, then the session will be updated to this provided value.</p>
<p>Setting the $clusterTime with a manually crafted value may cause a server error. It is recommended to only use $clusterTime values retrieved from database calls.</p> <h3>advance_operation_time</h3>
<pre>    $session-&gt;advance_operation_time( $operation_time );
</pre>
<p>Update the &quot;operation_time&quot; for this session. If the value provided is more recent than the sessions current operation time, then the session will be updated to this provided value.</p>
<p>Setting &quot;operation_time&quot; with a manually crafted value may cause a server error. It is recommended to only use an &quot;operation_time&quot; retrieved from another session or directly from a database call.</p> <h3>start_transaction</h3>
<pre>    $session-&gt;start_transaction;
    $session-&gt;start_transaction( $options );
</pre>
<p>Start a transaction in this session. If a transaction is already in progress or if the driver can detect that the client is connected to a topology that does not support transactions, this method will throw an error.</p>
<p>A hash reference of options may be provided. Valid keys include:</p>
<ul> <li>&quot;readConcern&quot; - The read concern to use for the first command in this transaction. If not defined here or in the &quot;defaultTransactionOptions&quot; in &quot;options&quot;, will inherit from the parent client.</li> <li>&quot;writeConcern&quot; - The write concern to use for committing or aborting this transaction. As per &quot;readConcern&quot;, if not defined here then the value defined in &quot;defaultTransactionOptions&quot; will be used, or the parent client if not defined.</li> <li>&quot;readPreference&quot; - The read preference to use for all read operations in this transaction. If not defined, then will inherit from &quot;defaultTransactionOptions&quot; or from the parent client. This value will override all other read preferences set in any subsequent commands inside this transaction.</li> <li>&quot;maxCommitTimeMS&quot; - The &quot;maxCommitTimeMS&quot; specifies a cumulative time limit in milliseconds for processing operations on the cursor. MongoDB interrupts the operation at the earliest following interrupt point.</li>
</ul> <h3>commit_transaction</h3>
<pre>    $session-&gt;commit_transaction;
</pre>
<p>Commit the current transaction. This will use the writeConcern set on this transaction.</p>
<p>If called when no transaction is in progress, then this method will throw an error.</p>
<p>If the commit operation encounters an error, an error is thrown. If the error is a transient commit error, the error object will have a label containing &quot;UnknownTransactionCommitResult&quot; as an element and the commit operation can be retried. This can be checked via the &quot;has_error_label&quot;:</p>

<pre>    LOOP: {
        eval {
            $session-&gt;commit_transaction;
        };
        if ( my $error = $@ ) {
            if ( $error-&gt;has_error_label(&quot;UnknownTransactionCommitResult&quot;) ) {
                redo LOOP;
            }
            else {
                die $error;
            }
        }
    }
</pre> <h3>abort_transaction</h3>
<pre>    $session-&gt;abort_transaction;
</pre>
<p>Aborts the current transaction. If no transaction is in progress, then this method will throw an error. Otherwise, this method will suppress all other errors (including network and database errors).</p> <h3>end_session</h3>
<pre>    $session-&gt;end_session;
</pre>
<p>Close this particular session and release the session ID for reuse or recycling. If a transaction is in progress, it will be aborted. Has no effect after calling for the first time.</p>
<p>This will be called automatically by the object destructor.</p> <h3>with_transaction</h3>
<pre>    $session-&gt;with_transaction($callback, $options);
</pre>
<p>Execute a callback in a transaction.</p>
<p>This method starts a transaction on this session, executes $callback, and then commits the transaction, returning the return value of the $callback. The $callback will be executed at least once.</p>
<p>If the $callback throws an error, the transaction will be aborted. If less than 120 seconds have passed since calling &quot;with_transaction&quot;, and the error has a &quot;TransientTransactionError&quot; label, the transaction will be restarted and the callback will be executed again. Otherwise, the error will be thrown.</p>
<p>If the $callback succeeds, then the transaction will be committed. If an error is thrown from committing the transaction, and it is less than 120 seconds since calling &quot;with_transaction&quot;, then:</p>
<ul> <li>If the error has a &quot;TransientTransactionError&quot; label, the transaction will be restarted.</li> <li>If the error has an &quot;UnknownTransactionCommitResult&quot; label, and is not a &quot;MaxTimeMSExpired&quot; error, then the commit will be retried.</li>
</ul>
<p>If the $callback aborts or commits the transaction, no other actions are taken and the return value of the $callback is returned.</p>
<p>The callback is called with the first (and only) argument being the session, after starting the transaction:</p>

<pre>    $session-&gt;with_transaction( sub {
        # this is the same session as used for with_transaction
        my $cb_session = shift;
        ...
    }, $options);
</pre>
<p>To pass arbitrary arguments to the $callback, wrap your callback in a coderef:</p>

<pre>    $session-&gt;with_transaction(sub { $callback-&gt;($session, $foo, ...) }, $options);
</pre>
<p><b>Warning</b>: you must either use the provided session within the callback, or otherwise pass the session in use to the callback. You must pass the $session as an option to all database operations that need to be included in the transaction.</p>
<p><b>Warning</b>: The $callback can be called multiple times, so it is recommended to make it idempotent.</p>
<p>A hash reference of options may be provided. these are the same as for &quot;start_transaction&quot;.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
