---
title: "AuCreateFlow(3)"
name: "aucreateflow"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aucreateflow/"
description: "AuCreateFlow"
---

<h2><b>Name</b></h2>
<p><b>AuCreateFlow</b> - create a flow</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>AuFlowID AuCreateFlow(server, status) AuServer *server; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuCreateFlow</b> creates a flow and returns the flow ID, or <b>AuNone</b> if there was an error.</p> <h2><b>Errors</b></h2>
<p><b>AuBadAlloc</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuDestroyFlow</b>, <b>AuGetFlowAttributes</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
