---
title: "AuSetCloseDownMode(3)"
name: "ausetclosedownmode"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausetclosedownmode/"
description: "AuSetCloseDownMode"
---

<h2><b>Name</b></h2>
<p><b>AuSetCloseDownMode</b> - change the close down mode of a client</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>void AuSetCloseDownMode(server, mode, status) AuServer *server; int mode; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies the client close-down mode. This must be one of these constants: <b>AuCloseDownDestroy</b>, <b>AuCloseDownRetainPermanent</b>, or <b>AuCloseDownRetainTemporary</b>.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSetCloseDownMode</b> sets the close-down-mode for <i>client</i> to <i>mode</i>. The close-down-mode determines what happens to the resources created by <i>client</i> when the connection is closed or <i>client</i> is killed via <b>AuKillClient</b>.</p> <h2><b>Errors</b></h2>
<p><b>AuBadValue</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuCloseServer</b>, <b>AuGetCloseDownMode</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
