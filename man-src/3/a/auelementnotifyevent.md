---
title: "AuElementNotifyEvent(3)"
name: "auelementnotifyevent"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auelementnotifyevent/"
description: "AuElementNotifyEvent"
---

<h2><b>Name</b></h2>
<p><b>AuElementNotifyEvent</b> - element notify event structure</p> <h2><b>Structures</b></h2>
<p>#include &lt;audio/audiolib.h&gt;</p>
<p>typedef union _AuEvent <br/> { <br/> . . . <br/> <b>AuElementNotifyEvent</b> <i>auelementnotify</i>; <br/> . . . <br/> }<b>AuEvent</b>;</p>
<p>typedef struct _AuElementNotifyEvent <br/> { <br/> int <i>type</i>; <br/> <b>AuUint32</b> <i>serial</i>; <br/> <b>AuBool</b> <i>send_event</i>; <br/> <b>AuServer</b> *<i>server</i>; <br/> <b>AuTime</b> <i>time</i>; <br/> <b>AuFlowID</b> <i>flow</i>; <br/> unsigned char <i>element_num</i>; <br/> unsigned char <i>kind</i>; <br/> unsigned char <i>prev_state</i>; <br/> unsigned char <i>cur_state</i>; <br/> unsigned char <i>reason</i>; <br/> <b>AuUint32</b> <i>num_bytes</i>; <br/> }<b>AuElementNotifyEvent</b>;</p> <h2><b>Members</b></h2>
<dl> 
<dt><i>type</i></dt> 
<dd>The event type. ElementNotify events are type <b>AuEventTypeElementNotify</b>.</dd> 
<dt><i>serial</i></dt> 
<dd>The serial ID of the event expanded from the 16 bit value sent by the server.</dd> 
<dt><i>send_event</i></dt> 
<dd><b>AuTrue</b> if the event came from a <b>SendEvent</b> protocol request.</dd> 
<dt><i>server</i></dt> 
<dd>The connection to the audio server that the event was read from.</dd> 
<dt><i>time</i></dt> 
<dd>The server time in milliseconds when the event was generated.</dd> 
<dt><i>flow</i></dt> 
<dd>The ID of the flow that caused the event.</dd> 
<dt><i>element_num</i></dt> 
<dd>The index of the element that caused the event or <b>AuElementAll</b> to indicate the flow.</dd> 
<dt><i>kind</i></dt> 
<dd>The kind of notify event. This will be one of these constants: <b>AuElementNotifyKindLowWater</b>, <b>AuElementNotifyKindHighWater</b>, or <b>AuElementNotifyKindState</b>.</dd> 
<dt><i>prev_state</i></dt> 
<dd>The previous state of the element indexed by <i>element_num</i>. This will be one of these constants: <b>AuStateStop</b>, <b>AuStateStart</b>, or <b>AuStatePause</b>.</dd> 
<dt><i>cur_state</i></dt> 
<dd>The current state of the element indexed by <i>element_num</i>. This will be one of these constants: <b>AuStateStop</b>, <b>AuStateStart</b>, or <b>AuStatePause</b>.</dd> 
<dt><i>reason</i></dt> 
<dd>The reason for the notify event. This will be one of these constants: <b>AuReasonUser</b>, <b>AuReasonUnderrun</b>, <b>AuReasonOverrun</b>, <b>AuReasonEOF</b>, <b>AuReasonWatermark</b>, or <b>AuReasonHardware</b>.</dd> 
<dt><i>num_bytes</i></dt> 
<dd>The number of bytes to send or receive. Only valid if the the element indexed by <i>element_num</i> is an ImportClient or ExportClient.</dd>
</dl> <h2><b>Description</b></h2>
<p>ElementNotify events are sent to client applications to notify them of a watermark condition or state change. If <i>kind</i> is <b>AuElementNotifyKindLowWater</b>, the ImportClient element indexed by <i>element_num</i> in <i>flow</i> is ready to receive <i>num_bytes</i> of audio data from the client application. If <i>kind</i> is <b>AuElementNotifyKindHighWater</b>, the ExportClient element indexed by <i>element_num</i> in <i>flow</i> is ready to send <i>num_bytes</i> of audio data to the client application. If <i>kind</i> is <b>AuElementNotifyKindState</b>, the element indexed by <i>element_num</i> (or flow if <i>element_num</i> is <b>AuElementAll</b>) has made a state transition from <i>prev_state</i> to <i>cur_state</i> triggering the event. Reguardless of <i>kind</i>, <i>prev_state</i> and <i>cur_state</i> contain the old and new states and <i>reason</i> contains the reason for the event.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuAnyEvent</b>, <b>AuErrorEvent</b>, <b>AuGrabNotifyEvent</b>, <b>AuMakeSendNotifyAction</b>, <b>AuMonitorNotifyEvent</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
