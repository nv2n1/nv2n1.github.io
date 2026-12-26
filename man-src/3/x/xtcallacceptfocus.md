---
title: "xtcallacceptfocus(3)"
name: "xtcallacceptfocus"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtcallacceptfocus/"
description: "XtCallAcceptFocus – calla widget's accept_focus procedure"
---

<p>XtCallAcceptFocus – calla widget's accept_focus procedure</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>Boolean XtCallAcceptFocus(Widget <i>w</i>, Time *<i>time</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>time</i></dt> 
<dd>Specifies the X time of the event that is causing the accept focus.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtCallAcceptFocus</b> function calls the specified widget's accept_focus procedure, passing it the specified widget and time, and returns what the accept_focus procedure returns. If accept_focus is NULL, <b>XtCallAcceptFocus</b> returns <b>False</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtsetkeyboardfocus/">XtSetKeyboardFocus</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
