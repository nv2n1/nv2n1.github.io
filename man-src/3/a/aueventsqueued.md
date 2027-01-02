---
title: "AuEventsQueued(3)"
name: "aueventsqueued"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aueventsqueued/"
description: "AuEventsQueued"
---

<h2><b>Name</b></h2>
<p><b>AuEventsQueued</b> - check the event queue</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
int AuEventsQueued(server, mode)
AuServer *server;
int mode;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies how the output buffer is handled when checking the queue. This should be one of these constants: <b>AuEventsQueuedAlready</b>, <b>AuEventsQueuedAfterReading</b>, or <b>AuEventsQueuedAfterFlush</b>.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>Not implemented</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuScanEvents</b>, <b>AuScanForTypedEvents</b>, <b>AuNextEvent</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
