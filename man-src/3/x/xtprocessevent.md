---
title: "xtprocessevent(3)"
name: "xtprocessevent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtprocessevent/"
description: "XtNextEvent, XtPending, XtPeekEvent, XtProcessEvent, XtMainLoop – query and process events and input"
---

<p>XtNextEvent, XtPending, XtPeekEvent, XtProcessEvent, XtMainLoop – query and process events and input</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtNextEvent(XEvent *<i>event_return</i>);</p>
<p>Boolean XtPeekEvent(XEvent *<i>event_return</i>);</p>
<p>Boolean XtPending(void);</p>
<p>void XtProcessEvent(XtInputMask <i>mask</i>);</p>
<p>void XtMainLoop(void);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>event</i></dt> 
<dd>Specifies a pointer to the event structure that is to be dispatched to the appropriate event handler.</dd> 
<dt><i>event_return</i></dt> 
<dd>Returns the event information to the specified event structure.</dd> 
<dt><i>mask</i></dt> 
<dd>Specifies what types of events to process. The mask is the bitwise inclusive OR of any combination of <b>XtIMXEvent</b>, <b>XtIMTimer</b>, <b>XtIMAlternateInput</b>, and <b>XtIMSignal</b>. As a convenience, the X Toolkit defines the symbolic name <b>XtIMAll</b> to be the bitwise inclusive OR of all event types.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtNextEvent</b> has been replaced by <b>XtAppNextEvent</b>.</p>
<p><b>XtPeekEvent</b> has been replaced by <b>XtAppPeekEvent</b>.</p>
<p><b>XtPending</b> has been replaced by <b>XtAppPending</b>.</p>
<p><b>XtProcessEvent</b> has been replaced by <b>XtAppProcessEvent</b>.</p>
<p><b>XtMainLoop</b> has been replaced by <b>XtAppMainLoop</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappnextevent/">XtAppNextEvent</a>(3xt), <a href="/docs/linux/man/3-xtapppending/">XtAppPending</a>(3), <a href="/docs/linux/man/3-xtapppeekevent/">XtAppPeekEvent</a>(3), <a href="/docs/linux/man/3-xtappprocessevent/">XtAppProcessEvent</a>(3), <a href="/docs/linux/man/3-xtappmainloop/">XtAppMainLoop</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
