---
title: "AuGrabNotifyEvent(3)"
name: "augrabnotifyevent"
section: "3"
letter: "a"
url: "/docs/linux/man/3-augrabnotifyevent/"
description: "AuGrabNotifyEvent"
---

<h2><b>Name</b></h2>
<p><b>AuGrabNotifyEvent</b> - grab notify event structure</p> <h2><b>Structures</b></h2>
<p>#include &lt;audio/audiolib.h&gt;</p>
<p>typedef union _AuEvent <br/> { <br/> . . . <br/> <b>AuGrabNotifyEvent</b> <i>augrabnotify</i>; <br/> . . . <br/> }<b>AuEvent</b>;</p>
<p>typedef struct _AuGrabNotifyEvent <br/> { <br/> int <i>type</i>; <br/> <b>AuUint32</b> <i>serial</i>; <br/> <b>AuBool</b> <i>send_event</i>; <br/> <b>AuServer</b> *<i>server</i>; <br/> <b>AuTime</b> <i>time</i>; <br/> <b>AuID</b> <i>id</i>; <br/> unsigned char <i>kind</i>; <br/> unsigned char <i>pad1</i>; <br/> unsigned short <i>pad2</i>; <br/> <b>AuID</b> <i>client</i>; <br/> }<b>AuGrabNotifyEvent</b>;</p> <h2><b>Members</b></h2>
<dl> 
<dt><i>type</i></dt> 
<dd>The event type. GrabNotify events are type <b>AuEventTypeGrabNotify</b>.</dd> 
<dt><i>serial</i></dt> 
<dd>The serial ID of the event expanded from the 16 bit value sent by the server.</dd> 
<dt><i>send_event</i></dt> 
<dd><b>AuTrue</b> if the event came from a <b>SendEvent</b> protocol request.</dd> 
<dt><i>server</i></dt> 
<dd>The connection to the audio server that the event was read from.</dd> 
<dt><i>time</i></dt> 
<dd>The server time in milliseconds when the event was generated.</dd> 
<dt><i>id</i></dt> 
<dd>The ID of the component grabbed.</dd> 
<dt><i>kind</i></dt> 
<dd>Either <b>AuGrabNotifyKindRequested</b> or <b>AuGrabNotifyKindReleased</b>.</dd> 
<dt><i>pad1</i></dt> 
 
<dt><i>pad2</i></dt> 
 
<dt><i>client</i></dt> 
<dd>The client making the grab.</dd>
</dl> <h2><b>Description</b></h2>
<p>GrabNotify events are sent to client applications to notify them that a component has been grabbed or released.</p> <h2><b>Notes</b></h2>
<p><b>Not implemented</b>. So this is all just speculation.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuAnyEvent</b>, <b>AuElementNotifyEvent</b>, <b>AuErrorEvent</b>, <b>AuMonitorNotifyEvent</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
