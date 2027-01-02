---
title: "AuCloseServer(3)"
name: "aucloseserver"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aucloseserver/"
description: "AuCloseServer"
---

<h2><b>Name</b></h2>
<p><b>AuCloseServer</b> - disconnect from audio server</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
void AuCloseServer(server)
AuServer *server;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuCloseServer</b> closes the connection to the audio server. If the client's close-down-mode is <b>AuCloseDownDestroy</b>, all resources associated with the client will be released. If the client's close-down-mode is <b>AuCloseDownRetainTemporary</b> or <b>AuCloseDownRetainPermanent</b>, the resources associated with the client are retained until the server is reset or <b>AuKillClient</b> is called.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuOpenServer</b>, <b>AuFlush</b>. <b>AuGetCloseDownMode</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
