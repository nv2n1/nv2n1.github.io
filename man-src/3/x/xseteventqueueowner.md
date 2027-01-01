---
title: "xseteventqueueowner(3)"
name: "xseteventqueueowner"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xseteventqueueowner/"
description: "XSetEventQueueOwner – set event queue owner on a shared Xlib/XCB connection"
---

<p>XSetEventQueueOwner – set event queue owner on a shared Xlib/XCB connection</p> <h2>SYNTAX</h2>
<p> <br/> #include &lt;X11/Xlib-xcb.h&gt;</p>
<p>void XSetEventQueueOwner(Display *<i>dpy</i>, enum XEventQueueOwner <i>owner</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>owner</i></dt> 
<dd>Specifies the event queue ownership:</dd>
</dl> <dl> 
<dt><i>XlibOwnsEventQueue</i> (default)</dt> 
<dd>Xlib owns the event queue. Use the Xlib event-handling functions. Do not call the XCB event-handling functions.</dd> 
<dt><i>XCBOwnsEventQueue</i></dt> 
<dd>XCB owns the event queue. Use the XCB event-handling functions. Do not call the Xlib event-handling functions.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>While a client using Xlib/XCB can issue requests and handle their replies or errors with either Xlib or XCB, only one can own and handle the event queue. By default, Xlib must own the event queue, for compatibility with legacy Xlib clients. Clients can call <i>XSetEventQueueOwner</i> immediately after <i>XOpenDisplay</i> to let XCB own the event queue instead. Clients may not call <i>XSetEventQueueOwner</i> at any other time, as this will potentially lose responses.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xopendisplay/">XOpenDisplay</a></b>(3), <b><a href="/docs/linux/man/3-xgetxcbconnection/">XGetXCBConnection</a></b>(3), <br/> <i>Xlib - C Language X Interface</i></p>
