---
title: "AuGetScratchFlow(3)"
name: "augetscratchflow"
section: "3"
letter: "a"
url: "/docs/linux/man/3-augetscratchflow/"
description: "AuGetScratchFlow"
---

<h2><b>Name</b></h2>
<p><b>AuGetScratchFlow</b> - get a scratch flow</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>AuFlowID AuGetScratchFlow(server, status) AuServer *server; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuGetScratchFlow</b> gets one of the pre-allocated flow ID's if availible or creates a new flow if not and returns the flow ID or <b>AuNone</b> if there was an error.</p> <h2><b>Errors</b></h2>
<p><b>AuBadAlloc</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuCreateFlow</b>, <b>AuReleaseScratchFlow</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
