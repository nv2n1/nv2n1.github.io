---
title: "AuFlush(3)"
name: "auflush"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auflush/"
description: "AuFlush"
---

<h2><b>Name</b></h2>
<p><b>AuFlush</b> - flush output buffer</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
void AuFlush(server)
AuServer *server;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuFlush</b> flushes the output buffer. Not necessary when calling any of the audiolib routines.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuNextEvent</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
