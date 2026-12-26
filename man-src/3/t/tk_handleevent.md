---
title: "tk_handleevent(3)"
name: "tk_handleevent"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_handleevent/"
description: "Tk_HandleEvent – invoke event handlers for window system events"
---

<p>Tk_HandleEvent – invoke event handlers for window system events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_HandleEvent(eventPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>XEvent <i>*eventPtr</i> (in)</dt> 
<dd>Pointer to X event to dispatch to relevant handler(s). It is important that all unused fields of the structure be set to zero.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_HandleEvent</b> is a lower-level procedure that deals with window events. It is called by <b>Tcl_ServiceEvent</b> (and indirectly by <b>Tcl_DoOneEvent</b>), and in a few other cases within Tk. It makes callbacks to any window event handlers (created by calls to <b>Tk_CreateEventHandler</b>) that match <i>eventPtr</i> and then returns. In some cases it may be useful for an application to bypass the Tk event queue and call <b>Tk_HandleEvent</b> directly instead of calling <b>Tcl_QueueEvent</b> followed by <b>Tcl_ServiceEvent</b>.</p>
<p>This procedure may be invoked recursively. For example, it is possible to invoke <b>Tk_HandleEvent</b> recursively from a handler called by <b>Tk_HandleEvent</b>. This sort of operation is useful in some modal situations, such as when a notifier has been popped up and an application wishes to wait for the user to click a button in the notifier before doing anything else.</p> <h2>KEYWORDS</h2>
<p>callback, event, handler, window</p>
