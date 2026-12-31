---
title: "xmtabstackxytowidget(3)"
name: "xmtabstackxytowidget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtabstackxytowidget/"
description: "XmTabStackXYToWidget – A TabStack function that converts a pixel coordinate to the widget ID of the tab occupying that space \"XmTabStackXYToWidget\" \"TabStack functions\" \"XmTabStackXYToWidget\""
---

<p><b>XmTabStackXYToWidget</b> – A TabStack function that converts a pixel coordinate to the widget ID of the tab occupying that space &quot;XmTabStackXYToWidget&quot; &quot;TabStack functions&quot; &quot;XmTabStackXYToWidget&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TabStack.h&gt;
Widget XmTabStackXYToWidget(
Widget widget,
int    x,
int    y);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTabStackXYToWidget</b> converts an X/Y pixel coordinate in the window if TabStack to the widget ID of the tab occupying that space.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TabStack widget ID</dd> 
<dt><i>x</i></dt> 
<dd>Specifies X coordinate to convert</dd> 
<dt><i>y</i></dt> 
<dd>Specifies Y coordinate to convert</dd>
</dl> <h2>RETURN</h2>
<p>Returns the widget ID of the tab occurring in the cpecified coordinate.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtabstack/">XmTabStack</a></b>(3).</p>
