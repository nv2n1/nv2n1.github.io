---
title: "AuScanForTypedEvent(3)"
name: "auscanfortypedevent"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auscanfortypedevent/"
description: "AuScanForTypedEvent"
---

<h2><b>Name</b></h2>
<p><b>AuScanForTypedEvent</b> - return the first event of a specific type</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>AuBool AuScanForTypedEvent(server, mode, dequeue, type, event) AuServer *server; int mode; AuBool dequeue; int type; AuEvent *event; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies how far to look for a match. This should be one of these constants: <b>AuEventsQueuedAlready</b>, <b>AuEventsQueuedAfterReading</b>, or <b>AuEventsQueuedAfterFlush</b>.</dd> 
<dt><i>dequeue</i></dt> 
<dd>Specifies if a matching event is found, should it be removed from the queue.</dd> 
<dt><i>type</i></dt> 
<dd>Specifies the type of event to match. The type should be one of these constants: <b>AuEventTypeElementNotify</b>, <b>AuEventTypeGrabNotify</b>, or <b>AuEventTypeMonitorNotify</b>.</dd> 
<dt><i>event</i></dt> 
<dd>Returns the matching event if found.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuScanForTypedEvent</b> scans the event queue looking for the first event that matches <i>type</i>. If <i>mode</i> is <b>AuEventsQueuedAlready</b>, <b>AuScanForTypedEvent</b> only checks for events already in the queue. If <i>mode</i> is <b>AuEventsQueuedAfterReading</b>, and a matching event isn't found already in the queue, <b>AuScanForTypedEvent</b> attempts to read more events out of the application's connection. If <i>mode</i> is <b>AuEventsQueuedAfterFlush</b> and a matching event isn't already in the queue or isn't waiting to be read, <b>AuScanForTypedEvent</b> flushes the output queue and attempts to read more events out of the application's connection. If <i>dequeue</i> is <b>AuTrue</b>, and a matching event is found, it is removed from the queue.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuEventsQueued</b>, <b>AuScanEvents</b>, <b>AuNextEvent</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
