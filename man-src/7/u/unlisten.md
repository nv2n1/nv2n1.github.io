---
title: "unlisten(7)"
name: "unlisten"
section: "7"
letter: "u"
url: "/docs/linux/man/7-unlisten/"
description: "unlisten – stop listening for a notification"
---

<p>UNLISTEN – stop listening for a notification</p> <h2>SYNOPSIS</h2>
<pre><code>UNLISTEN { channel | * }</code></pre><h2>DESCRIPTION</h2>
<p><b>UNLISTEN</b> is used to remove an existing registration for <b>NOTIFY</b> events. <b>UNLISTEN</b> cancels any existing registration of the current PostgreSQL session as a listener on the notification channel named <i>channel</i>. The special wildcard * cancels all listener registrations for the current session.</p>
<p><b><a href="/docs/linux/man/7-notify/">NOTIFY</a></b>(7) contains a more extensive discussion of the use of <b>LISTEN</b> and <b>NOTIFY</b>.</p> <h2>PARAMETERS</h2>
<p><i>channel</i></p>
<p>Name of a notification channel (any identifier).</p>
<p>*</p>
<p>All current listen registrations for this session are cleared.</p> <h2>NOTES</h2>
<p>You can unlisten something you were not listening for; no warning or error will appear.</p>
<p>At the end of each session, <b>UNLISTEN *</b> is automatically executed.</p>
<p>A transaction that has executed <b>UNLISTEN</b> cannot be prepared for two-phase commit.</p> <h2>EXAMPLES</h2>
<p>To make a registration:</p>
 <pre>LISTEN virtual;
NOTIFY virtual;
Asynchronous notification &quot;virtual&quot; received from server process with PID 8448.</pre> <p>Once <b>UNLISTEN</b> has been executed, further <b>NOTIFY</b> messages will be ignored:</p>
 <pre>UNLISTEN virtual;
NOTIFY virtual;
-- no NOTIFY event is received</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>UNLISTEN</b> command in the SQL standard.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-listen/">LISTEN</a></b>(7), <b><a href="/docs/linux/man/7-notify/">NOTIFY</a></b>(7)</p>
