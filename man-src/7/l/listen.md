---
title: "listen(7)"
name: "listen"
section: "7"
letter: "l"
url: "/docs/linux/man/7-listen/"
description: "listen – listen for a notification"
---

<p>LISTEN – listen for a notification</p> <h2>SYNOPSIS</h2>
<pre><code>LISTEN channel</code></pre><h2>DESCRIPTION</h2>
<p><b>LISTEN</b> registers the current session as a listener on the notification channel named <i>channel</i>. If the current session is already registered as a listener for this notification channel, nothing is done.</p>
<p>Whenever the command <b>NOTIFY </b><b></b><i>channel</i> is invoked, either by this session or another one connected to the same database, all the sessions currently listening on that notification channel are notified, and each will in turn notify its connected client application.</p>
<p>A session can be unregistered for a given notification channel with the <b>UNLISTEN</b> command. A session's listen registrations are automatically cleared when the session ends.</p>
<p>The method a client application must use to detect notification events depends on which PostgreSQL application programming interface it uses. With the libpq library, the application issues <b>LISTEN</b> as an ordinary SQL command, and then must periodically call the function <b>PQnotifies</b> to find out whether any notification events have been received. Other interfaces such as libpgtcl provide higher-level methods for handling notify events; indeed, with libpgtcl the application programmer should not even issue <b>LISTEN</b> or <b>UNLISTEN</b> directly. See the documentation for the interface you are using for more details.</p> <h2>PARAMETERS</h2>
<p><i>channel</i></p>
<p>Name of a notification channel (any identifier).</p> <h2>NOTES</h2>
<p><b>LISTEN</b> takes effect at transaction commit. If <b>LISTEN</b> or <b>UNLISTEN</b> is executed within a transaction that later rolls back, the set of notification channels being listened to is unchanged.</p>
<p>A transaction that has executed <b>LISTEN</b> cannot be prepared for two-phase commit.</p>
<p>There is a race condition when first setting up a listening session: if concurrently-committing transactions are sending notify events, exactly which of those will the newly listening session receive? The answer is that the session will receive all events committed after an instant during the transaction's commit step. But that is slightly later than any database state that the transaction could have observed in queries. This leads to the following rule for using <b>LISTEN</b>: first execute (and commit!) that command, then in a new transaction inspect the database state as needed by the application logic, then rely on notifications to find out about subsequent changes to the database state. The first few received notifications might refer to updates already observed in the initial database inspection, but this is usually harmless.</p>
<p><b><a href="/docs/linux/man/7-notify/">NOTIFY</a></b>(7) contains a more extensive discussion of the use of <b>LISTEN</b> and <b>NOTIFY</b>.</p> <h2>EXAMPLES</h2>
<p>Configure and execute a listen/notify sequence from psql:</p>
 <pre>LISTEN virtual;
NOTIFY virtual;
Asynchronous notification &quot;virtual&quot; received from server process with PID 8448.</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>LISTEN</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-notify/">NOTIFY</a></b>(7), <b><a href="/docs/linux/man/7-unlisten/">UNLISTEN</a></b>(7), max_notify_queue_pages</p>
