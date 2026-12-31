---
title: "xmtrackinglocate(3)"
name: "xmtrackinglocate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtrackinglocate/"
description: "XmTrackingLocate – A Toolkit function that provides a modal interaction \"XmTrackingLocate\" \"Toolkit functions\" \"XmTrackingLocate\""
---

<p><b>XmTrackingLocate</b> – A Toolkit function that provides a modal interaction &quot;XmTrackingLocate&quot; &quot;Toolkit functions&quot; &quot;XmTrackingLocate&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Widget XmTrackingLocate(
Widget widget,
Cursor cursor,
Boolean confine_to);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTrackingLocate</b> provides a modal interface for selection of a component. It is intended to support context help. This function is implemented as <b>XmTrackingEvent</b>.</p>
<p><b>NOTE:</b> This function is obsolete and exists for compatibility with previous releases. It has been replaced by <b>XmTrackingEvent</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the widget ID of a widget to use as the basis of the modal interaction. That is, the widget within which the interaction must occur, usually a top-level shell.</dd> 
<dt><i>cursor</i></dt> 
<dd>Specifies the cursor to be used for the pointer during the interaction. This is a standard X cursor name.</dd> 
<dt><i>confine_to</i></dt> 
<dd>Specifies whether or not the cursor should be confined to <i>widget</i></dd>
</dl> <h2>RETURN</h2>
<p>Returns the widget or gadget that contains the pointer when <b>BSelect</b> is released or a key is released. If no widget or gadget contains the pointer, the function returns NULL.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtrackingevent/">XmTrackingEvent</a></b>(3).</p>
