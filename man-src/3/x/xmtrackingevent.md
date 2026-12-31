---
title: "xmtrackingevent(3)"
name: "xmtrackingevent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtrackingevent/"
description: "XmTrackingEvent – A Toolkit function that provides a modal interaction \"XmTrackingEvent\" \"Toolkit functions\" \"XmTrackingEvent\""
---

<p><b>XmTrackingEvent</b> – A Toolkit function that provides a modal interaction &quot;XmTrackingEvent&quot; &quot;Toolkit functions&quot; &quot;XmTrackingEvent&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Widget XmTrackingEvent(
Widget widget,
Cursor cursor,
Boolean confine_to,
XEvent *event_return);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTrackingEvent</b> provides a modal interface for selection of a component. It is intended to support context help. The function calls the <b>XmUpdateDisplay</b> function. <b>XmTrackingEvent</b> then grabs the pointer and discards succeeding events until <b>BSelect</b> is released or a key is pressed and then released. The function then returns the widget or gadget that contains the pointer when <b>BSelect</b> is released or a key is released, and ungrabs the pointer.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the widget ID of a widget to use as the basis of the modal interaction. That is, the widget within which the interaction must occur, usually a top-level shell.</dd> 
<dt><i>cursor</i></dt> 
<dd>Specifies the cursor to be used for the pointer during the interaction. This is a standard X cursor name.</dd> 
<dt><i>confine_to</i></dt> 
<dd>Specifies whether or not the cursor should be confined to <i>widget</i>.</dd> 
<dt><i>event_return</i></dt> 
<dd>Returns the ButtonRelease or KeyRelease event that causes the function to return.</dd>
</dl> <h2>RETURN</h2>
<p>Returns the widget or gadget that contains the pointer when <b>BSelect</b> is released or a key is released. If no widget or gadget contains the pointer, the function returns NULL.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtrackinglocate/">XmTrackingLocate</a></b>(3).</p>
