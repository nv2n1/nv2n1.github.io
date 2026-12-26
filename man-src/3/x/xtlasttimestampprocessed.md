---
title: "xtlasttimestampprocessed(3)"
name: "xtlasttimestampprocessed"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtlasttimestampprocessed/"
description: "XtLastEventProcessed, XtLastTimestampProcessed – last event, last timestamp processed"
---

<p>XtLastEventProcessed, XtLastTimestampProcessed – last event, last timestamp processed</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XEvent* XtLastEventProcessed(Display* <i>display</i>);</p>
<p>Time XtLastTimestampProcessed(Display* <i>display</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the open display connection.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtLastEventProcessed</b> returns the last event passed to <b>XtDispatchEvent</b> for the specified display and NULL if there has been no event. The client must not modify the contents of the returned event.</p>
<p><b>XtLastTimestampProcessed</b> returns the timestamp of the last <b>KeyPress</b>, <b>KeyRelease</b>, <b>ButtonPress</b>, <b>ButtonRelease</b>, <b>MotionNotify</b>, <b>EnterNotify</b>, <b>LeaveNotify</b>, <b>PropertyNotify</b>, or <b>SelectionClear</b> event that has been passed to <b>XtDispatchEvent</b> for the specified display and zero if there has been no such event.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
