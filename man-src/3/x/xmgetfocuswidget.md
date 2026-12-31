---
title: "xmgetfocuswidget(3)"
name: "xmgetfocuswidget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmgetfocuswidget/"
description: "XmGetFocusWidget – Returns the ID of the widget that has keyboard focus \"XmGetFocusWidget\" \"traversal functions\" \"XmGetFocusWidget\""
---

<p><b>XmGetFocusWidget</b> – Returns the ID of the widget that has keyboard focus &quot;XmGetFocusWidget&quot; &quot;traversal functions&quot; &quot;XmGetFocusWidget&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Widget XmGetFocusWidget(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmGetFocusWidget</b> examines the hierarchy that contains the specified widget and returns the ID of the widget that has keyboard focus. The function extracts the widget ID from the associated Shell widget; therefore, the specified widget can be located anywhere in the hierarchy.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies a widget ID within a given hierarchy</dd>
</dl> <h2>RETURN</h2>
<p>Returns the ID of the widget with keyboard focus. If no child of the Shell has focus, the function returns NULL.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmprocesstraversal/">XmProcessTraversal</a></b>(3).</p>
