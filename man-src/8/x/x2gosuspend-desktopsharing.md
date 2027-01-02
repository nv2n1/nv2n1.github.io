---
title: "x2gosuspend-desktopsharing(8)"
name: "x2gosuspend-desktopsharing"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2gosuspend-desktopsharing/"
description: "x2gosuspend-desktopsharing – Suspend Desktop Sharing for a given X2Go Session"
---

<p>x2gosuspend-desktopsharing – Suspend Desktop Sharing for a given X2Go Session</p> <h2>SYNOPSIS</h2>
<pre><code>x2gosuspend-desktopsharing &lt;session_id&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>x2gosuspend-desktopsharing</b> executes <b>x2goterminate-desktopsharing</b> and places a reminder file</p>
<p> <br/> ,,resume-desktopsharing''</p>
<p>into</p>
<p> <br/> $HOME/.x2go/C-&lt;session_id&gt;/</p>
<p>so that <b>x2godesktopsharing</b> can be resumed on session resume.</p>
<p><b>x2gosuspend-desktopsharing</b> is run with normal user privileges and it is used from within X2Go Server. There normally is no need to execute this command manually.</p> <h2>RETURN VALUES</h2>
<p>As exitcode <b>x2gosuspend-desktopsharing</b> always returns 0.</p> <h2>SEE ALSO</h2>
<p>x2godesktopsharing(1), x2gosuspend-session(8), x2goterminate-desktopsharing(8), x2goresume-desktopsharing(8)</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
