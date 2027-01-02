---
title: "AuEvent(3)"
name: "auevent"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auevent/"
description: "AuEvent"
---

<h2><b>Name</b></h2>
<p><b>AuEvent</b> - event union</p> <h2><b>Structures</b></h2>
<p>#include &lt;audio/audiolib.h&gt;</p>
<p>typedef union _AuEvent <br/> { <br/> int <i>type</i>; <br/> <b>AuAnyEvent</b> <i>auany</i>; <br/> <b>AuElementNotifyEvent</b> <i>auelementnotify</i>; <br/> <b>AuMonitorNotifyEvent</b> <i>aumonitornotify</i>; <br/> <b>AuGrabNotifyEvent</b> <i>augrabnotify</i>; <br/> <b>AuErrorEvent</b> <i>auerror</i>; <br/> }<b>AuEvent</b>;</p> <h2><b>Members</b></h2>
<dl> 
<dt><i>type</i></dt> 
<dd>Specifies the event type. Currently, the following event types are defined: <b>AuEventTypeElementNotify</b>, <b>AuEventTypeGrabNotify</b>, or <b>AuEventTypeMonitorNotify</b>.</dd> 
<dt><i>auany</i></dt> 
<dd>Specifies a generic event structure containing members common to all event types.</dd> 
<dt><i>auelementnotify</i></dt> 
<dd>Sent to client applications to notify them of a watermark condition or a state change.</dd> 
<dt><i>aumonitornotify</i></dt> 
<dd>Sent to client applications to notify them of monitor data.</dd> 
<dt><i>augrabnotify</i></dt> 
<dd>Not Implemented.</dd> 
<dt><i>auerror</i></dt> 
<dd>Sent to client applications to notify them of non-fatal errors encountered while processing requests.</dd>
</dl> <h2><b>Description</b></h2>
<p>Events are the principal mechanism for the server to communicate with a client application.</p> <h2><b>See</b> <b>Also</b></h2>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
