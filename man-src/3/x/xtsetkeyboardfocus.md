---
title: "xtsetkeyboardfocus(3)"
name: "xtsetkeyboardfocus"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtsetkeyboardfocus/"
description: "XtSetKeyboardFocus – focus events on a child widget"
---

<p>XtSetKeyboardFocus – focus events on a child widget</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtSetKeyboardFocus(Widget <i>subtree</i>, Widget <i>descendant</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>subtree</i></dt> 
<dd>Specifies either the widget in the subtree structure which is to receive the keyboard event, or <b>None</b>. Note that it is not an error to specify <b>None</b> when no input focus was previously set.</dd> 
<dt><i>descendant</i></dt> 
<dd>Specifies the widget for which the keyboard focus is to be set.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If a future <b>KeyPress</b> or <b>KeyRelease</b> event occurs within the specified subtree, <b>XtSetKeyboardFocus</b> causes <b>XtDispatchEvent</b> to remap and send the event to the specified descendant widget.</p>
<p>When there is no modal cascade, keyboard events can occur within a widget W in one of three ways:</p>
<ul> <li>W has the X input focus.</li> <li>W has the keyboard focus of one of its ancestors, and the event occurs within the ancestor or one of the ancestor's descendants.</li> <li>No ancestor of W has a descendant within the keyboard focus, and the pointer is within W.</li>
</ul>
<p>When there is a modal cascade, a widget W receives keyboard events if an ancestor of W is in the active subset of the modal cascade and one or more of the previous conditions is <b>True</b>.</p>
<p>When subtree or one of its descendants acquires the X input focus or the pointer moves into the subtree such that keyboard events would now be delivered to subtree, a <b>FocusIn</b> event is generated for the descendant if <b>FocusNotify</b> events have been selected by the descendant. Similarly, when W loses the X input focus or the keyboard focus for one of its ancestors, a <b>FocusOut</b> event is generated for descendant if <b>FocusNotify</b> events have been selected by the descendant.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtcallacceptfocus/">XtCallAcceptFocus</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
