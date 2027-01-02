---
title: "AuRegisterEventHandler(3)"
name: "auregistereventhandler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auregistereventhandler/"
description: "AuRegisterEventHandler"
---

<h2><b>Name</b></h2>
<p><b>AuRegisterEventHandler</b> - add an event handler.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuEventHandlerRec *AuRegisterEventHandler(server, value_mask, type, id, callback data)
AuServer *server;
AuMask value_mask;
int type;
AuID id;
AuBool (*callback)(AuServer *, AuEvent *, AuEventHandlerRec *);
AuPointer data;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>value_mask</i></dt> 
<dd>Specifies which values are checked to determine if this handler should handle an event. This should be an inclusive OR of <b>AuEventHandlerTypeMask</b> and <b>AuEventHandlerIDMask</b>.</dd> 
<dt><i>type</i></dt> 
<dd>Specifies the type of event that are to be handled by this handler. This should be one of these constants: <b>AuEventTypeElementNotify</b>, <b>AuEventTypeGrabNotify</b>, or <b>AuEventTypeMonitorNotify</b>.</dd> 
<dt><i>id</i></dt> 
<dd>Specifies the source id of the event that are to be handled by this handler.</dd> 
<dt><i>callback</i></dt> 
<dd>Specifies the procedure to handle the event.</dd> 
<dt><i>data</i></dt> 
<dd>Specifies additional data to be passed to the event handler.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuRegisterEventHandler</b> registers an event handler for future use by <b>AuDispatchEvent</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuUnregisterEventHandler</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
