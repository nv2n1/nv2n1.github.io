---
title: "xgetxcbconnection(3)"
name: "xgetxcbconnection"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgetxcbconnection/"
description: "XGetXCBConnection – get the XCB connection for an Xlib Display"
---

<p>XGetXCBConnection – get the XCB connection for an Xlib Display</p> <h2>SYNTAX</h2>
<p> <br/> #include &lt;X11/Xlib-xcb.h&gt;</p>
<p>xcb_connection_t *XGetXCBConnection(Display *<i>dpy</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>XGetXCBConnection</i> function returns the XCB connection associated with an Xlib Display. Clients can use this XCB connection with functions from the XCB library, just as they would with an XCB connection created with XCB. Callers of this function must link to libX11-xcb and a version of Xlib built with XCB support.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xopendisplay/">XOpenDisplay</a></b>(3), <b><a href="/docs/linux/man/3-xseteventqueueowner/">XSetEventQueueOwner</a></b>(3), <br/> <i>Xlib - C Language X Interface</i></p>
