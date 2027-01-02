---
title: "x2goterminate-desktopsharing(8)"
name: "x2goterminate-desktopsharing"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2goterminate-desktopsharing/"
description: "x2goterminate-desktopsharing – Cleanly Terminate Desktop Sharing for a given X2Go Session"
---

<p>x2goterminate-desktopsharing – Cleanly Terminate Desktop Sharing for a given X2Go Session</p> <h2>SYNOPSIS</h2>
<pre><code>x2goterminate-desktopsharing &lt;session_id&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>x2goterminate-desktopsharing</b> allows one to detect a running and associated <b>x2godesktopsharing</b> applet and to cleanly terminate this applet.</p>
<p><b>x2goterminate-desktopsharing</b> is run with normal user privileges and it is used from within X2Go Server. There normally is no need to execute this command manually.</p> <h2>RETURN VALUES</h2>
<p>As exitcode <b>x2goterminate-desktopsharing</b> returns 0 if a <b>x2godesktopsharing</b> process could be identified and terminated. If not, the exit code is -1.</p> <h2>SEE ALSO</h2>
<p>x2godesktopsharing(1), x2goteminate-session(8), x2gosuspend-desktopsharing(8), x2goresume-desktopsharing(8)</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
