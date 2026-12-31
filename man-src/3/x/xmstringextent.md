---
title: "xmstringextent(3)"
name: "xmstringextent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringextent/"
description: "XmStringExtent – A compound string function that determines the size of the smallest rectangle that will enclose the compound string \"XmStringExtent\" \"compound string functions\" \"XmStringExtent\""
---

<p><b>XmStringExtent</b> – A compound string function that determines the size of the smallest rectangle that will enclose the compound string &quot;XmStringExtent&quot; &quot;compound string functions&quot; &quot;XmStringExtent&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmStringExtent(
XmRenderTable rendertable,
XmString string,
Dimension *width,
Dimension *height);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringExtent</b> determines the width and height, in pixels, of the smallest rectangle that will enclose the provided compound string.</p>
<dl> 
<dt><i>rendertable</i></dt> 
<dd>Specifies the render table</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the string</dd> 
<dt><i>width</i></dt> 
<dd>Specifies a pointer to the width of the rectangle</dd> 
<dt><i>height</i></dt> 
<dd>Specifies a pointer to the height of the rectangle</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
