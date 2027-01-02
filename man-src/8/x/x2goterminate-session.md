---
title: "x2goterminate-session(8)"
name: "x2goterminate-session"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2goterminate-session/"
description: "x2goterminate-session – Terminate an X2Go Session"
---

<p>x2goterminate-session – Terminate an X2Go Session</p> <h2>SYNOPSIS</h2>
<pre><code>x2goterminate-session &lt;session_id&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>x2goterminate-session</b> cleanly terminates the running or suspended session with session ID &lt;session_id&gt;.</p>
<p>This command is normally issued by an X2Go client application with X2Go user privileges.</p> <h2>RETURN VALUES</h2>
<p>By <b>x2goterminate-session</b> nothing is reported on stdout or stderr.</p>
<p>As exitcode <b>x2goterminate-session</b> always returns 0.</p> <h2>SEE ALSO</h2>
<p>x2gostartagent(8), x2goruncommand(8), x2goresume-session(8), x2gosuspend-session(8)</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
