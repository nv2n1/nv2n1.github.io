---
title: "AuSync(3)"
name: "ausync"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausync/"
description: "AuSync"
---

<h2><b>Name</b></h2>
<p><b>AuSync</b> - flush the output buffer and wait for all events and errors to be processed by the server</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
void AuSync(server, discard)
AuServer *server;
AuBool discard;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>discard</i></dt> 
<dd>Specifies if events in the input queue are discarded.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AySync</b> flushes the output buffer, then waits until all pending requests have been received and processed by the server. If <i>discard</i> is <b>AuTrue</b>, all events on the input queue are discarded.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuFlush</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
