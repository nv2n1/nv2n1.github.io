---
title: "AuGetCloseDownMode(3)"
name: "augetclosedownmode"
section: "3"
letter: "a"
url: "/docs/linux/man/3-augetclosedownmode/"
description: "AuGetCloseDownMode"
---

<h2><b>Name</b></h2>
<p><b>AuGetCloseDownMode</b> - return the close down mode of a client</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>int AuGetCloseDownMode(server, status) AuServer *server; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuGetCloseDownMode</b> returns the value of the client's close down mode.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSetCloseDownMode</b>, <b>AuKillClient</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
