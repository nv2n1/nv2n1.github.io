---
title: "AuScanEvents(3)"
name: "auscanevents"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auscanevents/"
description: "AuScanEvents"
---

<h2><b>Name</b></h2>
<p><b>AuScanEvents</b> - return the first event that satisfies the predicate</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>AuBool AuScanEvents(server, mode, dequeue, predicate, arg, event) AuServer *server; int mode; AuBool dequeue; AuBool (*predicate)(AuServer *,AuEvent *, AuPointer); AuPointer arg; AuEvent *event; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies how far to look for a match. This should be one of these constants: <b>AuEventsQueuedAlready</b>, <b>AuEventsQueuedAfterReading</b>, or <b>AuEventsQueuedAfterFlush</b>.</dd> 
<dt><i>dequeue</i></dt> 
<dd>Specifies if a matching event is found, should it be removed from the queue.</dd> 
<dt><i>predicate</i></dt> 
<dd>Specifies the procedure that is called to determine if an event matches the criteria.</dd> 
<dt><i>arg</i></dt> 
<dd>Specifies any additional arguments to be passed to the predicate procedure.</dd> 
<dt><i>event</i></dt> 
<dd>Returns the matching event if found.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuScanEvents</b> scans the event queue looking for the first event that satisfies the caller-supplied predicate. If <i>mode</i> is <b>AuEventsQueuedAlready</b>, <b>AuScanEvents</b> only checks for events already in the queue. If <i>mode</i> is <b>AuEventsQueuedAfterReading</b>, and a matching event isn't found already in the queue, <b>AuScanEvents</b> attempts to read more events out of the application's connection. If <i>mode</i> is <b>AuEventsQueuedAfterFlush</b> and a matching event isn't already in the queue or isn't waiting to be read, <b>AuScanEvents</b> flushes the output queue and attempts to read more events out of the application's connection. If <i>dequeue</i> is <b>AuTrue</b>, and a matching event is found, it is removed from the queue. The predicate procedure is called with the arguments <i>server</i>, <i>event</i>, and <i>arg</i> and should return <b>AuTrue</b> to indicate a match.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuEventsQueued</b>, <b>AuScanForTypedEvent</b>, <b>AuNextEvent</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
