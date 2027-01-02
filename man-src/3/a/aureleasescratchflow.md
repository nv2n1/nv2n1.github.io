---
title: "AuReleaseScratchFlow(3)"
name: "aureleasescratchflow"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aureleasescratchflow/"
description: "AuReleaseScratchFlow"
---

<h2><b>Name</b></h2>
<p><b>AuReleaseScratchFlow</b> - release a scratch flow.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>void AuReleaseScratchFlow(server, flow, status) AuServer *server; AuFlowID flow; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>flow</i></dt> 
<dd>Specifies the ID of the flow to release.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuReleaseScratchFlow</b> releases <i>flow</i>. If <i>flow</i> is not one of the pre-allocated flows, it will be destroyed.</p> <h2><b>Errors</b></h2>
<p><b>AuBadFlow</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuGetSratchFlow</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
