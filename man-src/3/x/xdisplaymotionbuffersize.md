---
title: "xdisplaymotionbuffersize(3)"
name: "xdisplaymotionbuffersize"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdisplaymotionbuffersize/"
description: "XSendEvent, XDisplayMotionBufferSize, XGetMotionEvents, XTimeCoord – send events and pointer motion history structure"
---

<p>XSendEvent, XDisplayMotionBufferSize, XGetMotionEvents, XTimeCoord – send events and pointer motion history structure</p> <h2>SYNTAX</h2>
<p>Status XSendEvent(Display *<i>display</i>, Window <i>w</i>, Bool <i>propagate</i>, long <i>event_mask</i>, XEvent *<i>event_send</i>);</p>
<p>unsigned long XDisplayMotionBufferSize(Display *<i>display</i>);</p>
<p>XTimeCoord *XGetMotionEvents(Display *<i>display</i>, Window <i>w</i>, Time <i>start</i>, Time <i>stop</i>, int *<i>nevents_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>event_mask</i></dt> 
<dd>Specifies the event mask.</dd> 
<dt><i>event_send</i></dt> 
<dd>Specifies the event that is to be sent.</dd> 
<dt><i>nevents_return</i></dt> 
<dd>Returns the number of events from the motion history buffer.</dd> 
<dt><i>propagate</i></dt> 
<dd>Specifies a Boolean value.</dd> 
<dt><i>start</i></dt> 
<dd></dd> 
<dt><i>stop</i></dt> 
<dd>Specify the time interval in which the events are returned from the motion history buffer. You can pass a timestamp or <b>CurrentTime</b>. <b>PointerWindow</b>, or <b>InputFocus</b>.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window the window the event is to be sent to.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSendEvent</b> function identifies the destination window, determines which clients should receive the specified events, and ignores any active grabs. This function requires you to pass an event mask. For a discussion of the valid event mask names, see section 10.3. This function uses the w argument to identify the destination window as follows:</p>
<ul> <li>If w is <b>PointerWindow</b>, the destination window is the window that contains the pointer.</li> <li>If w is <b>InputFocus</b> and if the focus window contains the pointer, the destination window is the window that contains the pointer; otherwise, the destination window is the focus window.</li>
</ul>
<p>To determine which clients should receive the specified events, <b>XSendEvent</b> uses the propagate argument as follows:</p>
<ul> <li>If event_mask is the empty set, the event is sent to the client that created the destination window. If that client no longer exists, no event is sent.</li> <li>If propagate is <b>False</b>, the event is sent to every client selecting on destination any of the event types in the event_mask argument.</li> <li>If propagate is <b>True</b> and no clients have selected on destination any of the event types in event-mask, the destination is replaced with the closest ancestor of destination for which some client has selected a type in event-mask and for which no intervening window has that type in its do-not-propagate-mask. If no such window exists or if the window is an ancestor of the focus window and <b>InputFocus</b> was originally specified as the destination, the event is not sent to any clients. Otherwise, the event is reported to every client selecting on the final destination any of the types specified in event_mask.</li>
</ul>
<p>The event in the <b>XEvent</b> structure must be one of the core events or one of the events defined by an extension (or a <b>BadValue</b> error results) so that the X server can correctly byte-swap the contents as necessary. The contents of the event are otherwise unaltered and unchecked by the X server except to force send_event to <b>True</b> in the forwarded event and to set the serial number in the event correctly; therefore these fields and the display field are ignored by <b>XSendEvent</b>.</p>
<p><b>XSendEvent</b> returns zero if the conversion to wire protocol format failed and returns nonzero otherwise. <b>XSendEvent</b> can generate <b>BadValue</b> and <b>BadWindow</b> errors.</p>
<p>The server may retain the recent history of the pointer motion and do so to a finer granularity than is reported by <b>MotionNotify</b> events. The <b>XGetMotionEvents</b> function makes this history available.</p>
<p>The <b>XGetMotionEvents</b> function returns all events in the motion history buffer that fall between the specified start and stop times, inclusive, and that have coordinates that lie within the specified window (including its borders) at its present placement. If the server does not support motion history, if the start time is later than the stop time, or if the start time is in the future, no events are returned; <b>XGetMotionEvents</b> returns NULL. If the stop time is in the future, it is equivalent to specifying <b>CurrentTime</b>. <b>XGetMotionEvents</b> can generate a <b>BadWindow</b> error.</p> <h2>STRUCTURES</h2>
<p>The <b>XTimeCoord</b> structure contains:</p>

<pre>typedef struct {
        Time time;
        short x, y;
} XTimeCoord;
</pre>
<p>The time member is set to the time, in milliseconds. The x and y members are set to the coordinates of the pointer and are reported relative to the origin of the specified window.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xanyevent/">XAnyEvent</a></b>(3), <b><a href="/docs/linux/man/3-xifevent/">XIfEvent</a></b>(3), <b><a href="/docs/linux/man/3-xnextevent/">XNextEvent</a></b>(3), <b><a href="/docs/linux/man/3-xputbackevent/">XPutBackEvent</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
