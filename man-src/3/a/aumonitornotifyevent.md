---
title: "AuMonitorNotifyEvent(3)"
name: "aumonitornotifyevent"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumonitornotifyevent/"
description: "AuMonitorNotifyEvent"
---

<h2><b>Name</b></h2>
<p><b>AuMonitorNotifyEvent</b> - monitor notify event structure</p> <h2><b>Structures</b></h2>
<p>#include &lt;audio/audiolib.h&gt;</p>
<p>typedef union _AuEvent <br/> { <br/> . . . <br/> <b>AuMonitorNotifyEvent</b> <i>aumonitornotify</i>; <br/> . . . <br/> }<b>AuEvent</b>;</p>
<p>typedef struct _AuMonitorNotifyEvent <br/> { <br/> int <i>type</i>; <br/> <b>AuUint32</b> <i>serial</i>; <br/> <b>AuBool</b> <i>send_event</i>; <br/> <b>AuServer</b> *<i>server</i>; <br/> <b>AuTime</b> <i>time</i>; <br/> <b>AuFlowID</b> <i>flow</i>; <br/> unsigned char <i>element_num</i>; <br/> unsigned char <i>format</i>; <br/> unsigned char <i>num_tracks</i>; <br/> unsigned short <i>count</i>; <br/> unsigned short <i>num_fields</i>; <br/> <b>AuUint32</b> <i>data</i>; <br/> <b>AuUint32</b> <i>data1</i>; <br/> <b>AuUint32</b> <i>data2</i>; <br/> }<b>AuMonitorNotifyEvent</b>;</p> <h2><b>Members</b></h2>
<dl> 
<dt><i>type</i></dt> 
<dd>The event type. MonitorNotify events are type <b>AuEventTypeMonitorNotify</b>.</dd> 
<dt><i>serial</i></dt> 
<dd>The serial ID of the event expanded from the 16 bit value sent by the server.</dd> 
<dt><i>send_event</i></dt> 
<dd><b>AuTrue</b> if the event came from a <b>SendEvent</b> protocol request.</dd> 
<dt><i>server</i></dt> 
<dd>The connection to the audio server that the event was read from.</dd> 
<dt><i>time</i></dt> 
<dd>The server time in milliseconds when the event was generated.</dd> 
<dt><i>flow</i></dt> 
<dd>Specifies the ID of the flow that caused the event.</dd> 
<dt><i>element_num</i></dt> 
<dd>The index of the ExportMonitor element that gnerated this event.</dd> 
<dt><i>format</i></dt> 
<dd>The format of the monitor data. Currently, the following formats are defined: <b>AuFormatULAW8</b>, <b>AuFormatLinearUnsigned8</b>, <b>AuFormatLinearSigned8</b>, <b>AuFormatLinearSigned16MSB</b>, <b>AuFormatLinearUnsigned16MSB</b>, <b>AuFormatSignedLinear16LSB</b>, and <b>AuFormatLinearUnsigned16LSB</b>. Taken from the ExportMonitor element.</dd> 
<dt><i>num_tracks</i></dt> 
<dd>The number of tracks in the monitor data. Taken from the ExportMonitor element.</dd> 
<dt><i>count</i></dt> 
<dd>Always 0.</dd> 
<dt><i>num_fields</i></dt> 
<dd>Always 2.</dd> 
<dt><i>data</i></dt> 
<dd>Monitor data.</dd> 
<dt><i>data1</i></dt> 
<dd>Monitor data.</dd> 
<dt><i>data2</i></dt> 
<dd>Monitor data.</dd>
</dl> <h2><b>Description</b></h2>
<p>MonitorNotify events will be sent to clients with flows containing ExportMonitor elements.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuAnyEvent</b>, <b>AuElementNotifyEvent</b>, <b>AuErrorEvent</b>, <b>AuGrabNotifyEvent</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
