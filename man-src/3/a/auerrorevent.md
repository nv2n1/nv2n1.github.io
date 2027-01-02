---
title: "AuErrorEvent(3)"
name: "auerrorevent"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auerrorevent/"
description: "AuErrorEvent"
---

<h2><b>Name</b></h2>
<p><b>AuErrorEvent</b> - error event structure</p> <h2><b>Structures</b></h2>
<p>#include &lt;audio/audiolib.h&gt;</p>
<p>typedef union _AuEvent <br/> { <br/> . . . <br/> <b>AuErrorEvent</b> <i>auerror</i>; <br/> . . . <br/> }<b>AuEvent</b>;</p>
<p>typedef struct _AuErrorEvent <br/> { <br/> int <i>type</i>; <br/> <b>AuUint32</b> <i>serial</i>; <br/> <b>AuBool</b> <i>send_event</i>; <br/> <b>AuServer</b> *<i>server</i>; <br/> <b>AuTime</b> <i>time</i>; <br/> <b>AuID</b> <i>resourceid</i>; <br/> unsigned char <i>error_code</i>; <br/> unsigned char <i>request_code</i>; <br/> unsigned char <i>minor_code</i>; <br/> union <br/> { <br/> <b>AuUint32</b> <i>l</i>[4]; <br/> }<i>data</i>; <br/> }<b>AuErrorEvent</b>;</p> <h2><b>Members</b></h2>
<dl> 
<dt><i>type</i></dt> 
<dd>The event type. Error events are type 0.</dd> 
<dt><i>serial</i></dt> 
<dd>The serial number of the failed request.</dd> 
<dt><i>send_event</i></dt> 
<dd><b>AuTrue</b> if the event came from a <b>SendEvent</b> protocol request.</dd> 
<dt><i>server</i></dt> 
<dd>The connection to the audio server that the event was read from.</dd> 
<dt><i>time</i></dt> 
<dd>The server time in milliseconds when the event was generated.</dd> 
<dt><i>resourceid</i></dt> 
<dd>The resource ID or other value of the failed request.</dd> 
<dt><i>error_code</i></dt> 
<dd>The error code of the failed request.</dd> 
<dt><i>request_code</i></dt> 
<dd>The protocol major request code of the failed request.</dd> 
<dt><i>minor_code</i></dt> 
<dd>The protocol minor request code of the failed request.</dd> 
<dt><i>data</i></dt> 
<dd>Never used?</dd>
</dl> <h2><b>Description</b></h2>
<p>Error events are sent to clients to alert them of non-fatal errors encountered while processing requests.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuAnyEvent</b>, <b>AuElementNotifyEvent</b>, <b>AuGrabNotifyEvent</b>, <b>AuMonitorNotifyEvent</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
