---
title: "AuRequeueEvent(3)"
name: "aurequeueevent"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aurequeueevent/"
description: "AuRequeueEvent"
---

<h2><b>Name</b></h2>
<p><b>AuRequeueEvent</b> - put an event back on the queue</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
void AuRequeueEvent(server, event, skip)
AuServer *server;
AuEvent *event;
int skip;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>event</i></dt> 
<dd>Specifies the event to put back on the queue.</dd> 
<dt><i>skip</i></dt> 
<dd>Specifies how far from the front of the queue to place the event.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuRequeueEvent</b> puts the specified event on the event queue. The event can be placed at any position in the queue, <i>skip</i> determines how from the front of the queue the event is placed. If <i>skip</i> is less than or equal zero, the event is placed at the head of the queue. If <i>skip</i> is greater than zero and greater than or equal the number of events already in the queue, the event is placed at the end of the queue, otherwise, the event is placed at the specified offset in the queue.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuNextEvent</b>, <b>AuEventsQueued</b>, <b>AuScanEvents</b>, <b>AuScanForTypedEvent</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
