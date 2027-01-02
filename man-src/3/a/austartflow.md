---
title: "AuStartFlow(3)"
name: "austartflow"
section: "3"
letter: "a"
url: "/docs/linux/man/3-austartflow/"
description: "AuStartFlow"
---

<h2><b>Name</b></h2>
<p><b>AuStartFlow</b> - start a flow.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>void AuStartFlow(server, flow, status) AuServer *server; AuFlowID flow; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>flow</i></dt> 
<dd>Specifies the ID of the flow to start.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuStartFlow</b> starts <i>flow</i>. of the elements in <i>flow</i> will have their state set to <b>AuStateStart</b>.</p> <h2><b>Errors</b></h2>
<p><b>AuBadFlow</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuPauseFlow</b>, <b>AuStopFlow</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
