---
title: "AuNextEvent(3)"
name: "aunextevent"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aunextevent/"
description: "AuNextEvent"
---

<h2><b>Name</b></h2>
<p><b>AuNextEvent</b> - return the next event</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>void AuNextEvent(server, dequeue, event) AuServer *server; AuBool dequeue; AuEvent *event; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>dequeue</i></dt> 
<dd>Specifies if the event should be removed from the queue.</dd> 
<dt><i>event</i></dt> 
<dd>Returns the event.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuNextEvent</b> copies the next availible event into <i>event</i>. If <i>dequeue</i> is <b>AuTrue</b> the event is removed from the queue. If the event queue is empty, <b>AuNextEvent</b> flushes the output queue and blocks until one arrives.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuEventsQueued</b>, <b>AuScanEvents</b>, <b>AuScanForTypedEvent</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
