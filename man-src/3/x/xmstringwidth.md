---
title: "xmstringwidth(3)"
name: "xmstringwidth"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringwidth/"
description: "XmStringWidth – A compound string function that returns the width of the widest line in a compound string \"XmStringWidth\" \"compound string functions\" \"XmStringWidth\""
---

<p><b>XmStringWidth</b> – A compound string function that returns the width of the widest line in a compound string &quot;XmStringWidth&quot; &quot;compound string functions&quot; &quot;XmStringWidth&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Dimension XmStringWidth(
XmRenderTable rendertable,
XmString string);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringWidth</b> returns the width, in pixels, of the widest line in the provided compound string.</p>
<dl> 
<dt><i>rendertable</i></dt> 
<dd>Specifies the render table</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the string</dd>
</dl> <h2>RETURN</h2>
<p>Returns the width of the compound string.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
