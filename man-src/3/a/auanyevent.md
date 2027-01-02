---
title: "AuAnyEvent(3)"
name: "auanyevent"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auanyevent/"
description: "AuAnyEvent"
---

<h2><b>Name</b></h2>
<p><b>AuAnyEvent</b> - any event structure</p> <h2><b>Structures</b></h2>
<p>#include &lt;audio/audiolib.h&gt;</p>
<p>typedef union _AuEvent <br/> { <br/> . . . <br/> <b>AuAnyEvent</b> <i>auany</i>; <br/> . . . <br/> }<b>AuEvent</b>;</p>
<p>typedef struct _AuAnyEvent <br/> { <br/> int <i>type</i>; <br/> <b>AuUint32</b> <i>serial</i>; <br/> <b>AuBool</b> <i>send_event</i>; <br/> <b>AuServer</b> *<i>server</i>; <br/> <b>AuTime</b> <i>time</i>; <br/> <b>AuID</b> <i>id</i>; <br/> }<b>AuAnyEvent</b>;</p> <h2><b>Members</b></h2>
<dl> 
<dt><i>type</i></dt> 
<dd>The event type. The currently defined event types are <b>AuEventTypeElementNotify</b>, <b>AuEventTypeGrabNotify</b>, and <b>AuEventTypeMonitorNotify</b>.</dd> 
<dt><i>serial</i></dt> 
<dd>The serial ID of the event expanded from the 16 bit value sent by the server.</dd> 
<dt><i>send_event</i></dt> 
<dd><b>AuTrue</b> if the event came from a <b>SendEvent</b> protocol request.</dd> 
<dt><i>server</i></dt> 
<dd>The connection to the audio server that the event was read from.</dd> 
<dt><i>time</i></dt> 
<dd>The server time in milliseconds when the event was generated.</dd> 
<dt><i>id</i></dt> 
<dd>The ID of the source of the event.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuAnyEvent</b> is a generic event structure containing members common to all event types.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuElementNotifyEvent</b>, <b>AuMonitorNotifyEvent</b>, <b>AuGrabNotifyEvent</b>, <b>AuErrorEvent</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
