---
title: "AuKillClient(3)"
name: "aukillclient"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aukillclient/"
description: "AuKillClient"
---

<h2><b>Name</b></h2>
<p><b>AuKillClient</b> - destroy a client or its remaining resources</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>void AuKillClient(server, resource, status) AuServer *server; AuID resource; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>resource</i></dt> 
<dd>Specifies the resource associated with the client to be destroyed or the constant <b>AuCloseDownDestroy</b>.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuKillClient</b> forces a close-down of the client that created <i>resource</i>. If the client has already terminated in either <b>AuCloseDownRetainPermanent</b> or <b>AuCloseDownRetainTemporary</b> mode, all of the client's resources are destroyed. If <i>resource</i> is <b>AuCloseDownDestroy</b>, the resources of all clients that have terminated in <b>AuCloseDownRetainTemporary</b> are destroyed.</p> <h2><b>Errors</b></h2>
<p><b>AuBadValue</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSetCloseDownMode</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
