---
title: "AuHandleEvents(3)"
name: "auhandleevents"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auhandleevents/"
description: "AuHandleEvents"
---

<h2><b>Name</b></h2>
<p><b>AuHandleEvents</b> - dispatch multiple events</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
void AuHandleEvents(server)
AuServer *server;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuHandleEvents</b> dispatches events to the event handlers.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuDispatchEvent</b>, <b>AuEventsQueued</b>, <b>AuNextEvent</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
