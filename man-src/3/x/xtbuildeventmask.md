---
title: "xtbuildeventmask(3)"
name: "xtbuildeventmask"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtbuildeventmask/"
description: "XtBuildEventMask – retrieve a widget's event mask"
---

<p>XtBuildEventMask – retrieve a widget's event mask</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>EventMask XtBuildEventMask(Widget <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtBuildEventMask</b> function returns the event mask representing the logical OR of all event masks for event handlers registered on the widget with <b>XtAddEventHandler</b> and all event translations, including accelerators, installed on the widget. This is the same event mask stored into the <b>XSetWindowAttributes</b> structure by <b>XtRealizeWidget</b> and sent to the server when event handlers and translations are installed or removed on the realized widget.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtaddeventhandler/">XtAddEventHandler</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
