---
title: "xchecktypedwindowevent(3)"
name: "xchecktypedwindowevent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xchecktypedwindowevent/"
description: "XNextEvent, XPeekEvent, XWindowEvent, XCheckWindowEvent, XMaskEvent, XCheckMaskEvent, XCheckTypedEvent, XCheckTypedWindowEvent – select events by type"
---

<p>XNextEvent, XPeekEvent, XWindowEvent, XCheckWindowEvent, XMaskEvent, XCheckMaskEvent, XCheckTypedEvent, XCheckTypedWindowEvent – select events by type</p> <h2>SYNTAX</h2>
<p>int XNextEvent(Display *<i>display</i>, XEvent *<i>event_return</i>);</p>
<p>int XPeekEvent(Display *<i>display</i>, XEvent *<i>event_return</i>);</p>
<p>int XWindowEvent(Display *<i>display</i>, Window <i>w</i>, long <i>event_mask</i>, XEvent *<i>event_return</i>);</p>
<p>Bool XCheckWindowEvent(Display *<i>display</i>, Window <i>w</i>, long <i>event_mask</i>, XEvent *<i>event_return</i>);</p>
<p>int XMaskEvent(Display *<i>display</i>, long <i>event_mask</i>, XEvent *<i>event_return</i>);</p>
<p>Bool XCheckMaskEvent(Display *<i>display</i>, long <i>event_mask</i>, XEvent *<i>event_return</i>);</p>
<p>Bool XCheckTypedEvent(Display *<i>display</i>, int <i>event_type</i>, XEvent *<i>event_return</i>);</p>
<p>Bool XCheckTypedWindowEvent(Display *<i>display</i>, Window <i>w</i>, int <i>event_type</i>, XEvent *<i>event_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>event_mask</i></dt> 
<dd>Specifies the event mask.</dd> 
<dt><i>event_return</i></dt> 
<dd>Returns the matched event's associated structure.</dd> 
<dt><i>event_return</i></dt> 
<dd>Returns the next event in the queue.</dd> 
<dt><i>event_return</i></dt> 
<dd>Returns a copy of the matched event's associated structure.</dd> 
<dt><i>event_type</i></dt> 
<dd>Specifies the event type to be compared.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window whose event you are interested in.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XNextEvent</b> function copies the first event from the event queue into the specified <b>XEvent</b> structure and then removes it from the queue. If the event queue is empty, <b>XNextEvent</b> flushes the output buffer and blocks until an event is received.</p>
<p>The <b>XPeekEvent</b> function returns the first event from the event queue, but it does not remove the event from the queue. If the queue is empty, <b>XPeekEvent</b> flushes the output buffer and blocks until an event is received. It then copies the event into the client-supplied <b>XEvent</b> structure without removing it from the event queue.</p>
<p>The <b>XWindowEvent</b> function searches the event queue for an event that matches both the specified window and event mask. When it finds a match, <b>XWindowEvent</b> removes that event from the queue and copies it into the specified <b>XEvent</b> structure. The other events stored in the queue are not discarded. If a matching event is not in the queue, <b>XWindowEvent</b> flushes the output buffer and blocks until one is received.</p>
<p>The <b>XCheckWindowEvent</b> function searches the event queue and then the events available on the server connection for the first event that matches the specified window and event mask. If it finds a match, <b>XCheckWindowEvent</b> removes that event, copies it into the specified <b>XEvent</b> structure, and returns <b>True</b>. The other events stored in the queue are not discarded. If the event you requested is not available, <b>XCheckWindowEvent</b> returns <b>False</b>, and the output buffer will have been flushed.</p>
<p>The <b>XMaskEvent</b> function searches the event queue for the events associated with the specified mask. When it finds a match, <b>XMaskEvent</b> removes that event and copies it into the specified <b>XEvent</b> structure. The other events stored in the queue are not discarded. If the event you requested is not in the queue, <b>XMaskEvent</b> flushes the output buffer and blocks until one is received.</p>
<p>The <b>XCheckMaskEvent</b> function searches the event queue and then any events available on the server connection for the first event that matches the specified mask. If it finds a match, <b>XCheckMaskEvent</b> removes that event, copies it into the specified <b>XEvent</b> structure, and returns <b>True</b>. The other events stored in the queue are not discarded. If the event you requested is not available, <b>XCheckMaskEvent</b> returns <b>False</b>, and the output buffer will have been flushed.</p>
<p>The <b>XCheckTypedEvent</b> function searches the event queue and then any events available on the server connection for the first event that matches the specified type. If it finds a match, <b>XCheckTypedEvent</b> removes that event, copies it into the specified <b>XEvent</b> structure, and returns <b>True</b>. The other events in the queue are not discarded. If the event is not available, <b>XCheckTypedEvent</b> returns <b>False</b>, and the output buffer will have been flushed.</p>
<p>The <b>XCheckTypedWindowEvent</b> function searches the event queue and then any events available on the server connection for the first event that matches the specified type and window. If it finds a match, <b>XCheckTypedWindowEvent</b> removes the event from the queue, copies it into the specified <b>XEvent</b> structure, and returns <b>True</b>. The other events in the queue are not discarded. If the event is not available, <b>XCheckTypedWindowEvent</b> returns <b>False</b>, and the output buffer will have been flushed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xanyevent/">XAnyEvent</a></b>(3), <b><a href="/docs/linux/man/3-xifevent/">XIfEvent</a></b>(3), <b><a href="/docs/linux/man/3-xputbackevent/">XPutBackEvent</a></b>(3), <b><a href="/docs/linux/man/3-xsendevent/">XSendEvent</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
