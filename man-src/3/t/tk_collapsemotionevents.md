---
title: "tk_collapsemotionevents(3)"
name: "tk_collapsemotionevents"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_collapsemotionevents/"
description: "Tk_CollapseMotionEvents, Tk_QueueWindowEvent – Add a window event to the Tcl event queue"
---

<p>Tk_CollapseMotionEvents, Tk_QueueWindowEvent – Add a window event to the Tcl event queue</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_CollapseMotionEvents(display, collapse)
Tk_QueueWindowEvent(eventPtr, position)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Display <i>*display</i> (in)</dt> 
<dd>Display for which to control motion event collapsing.</dd> 
<dt>int <i>collapse</i> (in)</dt> 
<dd>Indicates whether motion events should be collapsed or not.</dd> 
<dt>XEvent <i>*eventPtr</i> (in)</dt> 
<dd>An event to add to the event queue. It is important that all unused fields of the structure be set to zero.</dd> 
<dt>Tcl_QueuePosition <i>position</i> (in)</dt> 
<dd>Where to add the new event in the queue: <b>TCL_QUEUE_TAIL</b>, <b>TCL_QUEUE_HEAD</b>, or <b>TCL_QUEUE_MARK</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_QueueWindowEvent</b> places a window event on Tcl's internal event queue for eventual servicing. It creates a Tcl_Event structure, copies the event into that structure, and calls <b>Tcl_QueueEvent</b> to add the event to the queue. When the event is eventually removed from the queue it is processed just like all window events.</p>
<p>When multiple motion events are received for the same window in rapid succession, they are collapsed by default. This behavior can be controlled with <b>Tk_CollapseMotionEvents</b>. <b>Tk_CollapseMotionEvents</b> always returns the previous value for collapse behavior on the <i>display</i>.</p>
<p>The <i>position</i> argument to <b>Tk_QueueWindowEvent</b> has the same significance as for <b>Tcl_QueueEvent</b>; see the documentation for <b>Tcl_QueueEvent</b> for details.</p> <h2>KEYWORDS</h2>
<p>callback, clock, handler, modal timeout, events</p>
