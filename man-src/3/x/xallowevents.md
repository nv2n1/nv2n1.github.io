---
title: "xallowevents(3)"
name: "xallowevents"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xallowevents/"
description: "XAllowEvents – release queued events"
---

<p>XAllowEvents – release queued events</p> <h2>SYNTAX</h2>
<p>int XAllowEvents(Display *<i>display</i>, int <i>event_mode</i>, Time <i>time</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>event_mode</i></dt> 
<dd>Specifies the event mode. You can pass <b>AsyncPointer</b>, <b>SyncPointer</b>, <b>AsyncKeyboard</b>, <b>SyncKeyboard</b>, <b>ReplayPointer</b>, <b>ReplayKeyboard</b>, <b>AsyncBoth</b>, or <b>SyncBoth</b>.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the time. You can pass either a timestamp or <b>CurrentTime</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XAllowEvents</b> function releases some queued events if the client has caused a device to freeze. It has no effect if the specified time is earlier than the last-grab time of the most recent active grab for the client or if the specified time is later than the current X server time.</p>
<p><b>XAllowEvents</b> can generate a <b>BadValue</b> error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>Xlib - C Language X Interface</i></p>
