---
title: "xmstringbaseline(3)"
name: "xmstringbaseline"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringbaseline/"
description: "XmStringBaseline – A compound string function that returns the number of pixels between the top of the character box and the baseline of the first line of text \"XmStringBaseline\" \"compound string functions\"..."
---

<p><b>XmStringBaseline</b> – A compound string function that returns the number of pixels between the top of the character box and the baseline of the first line of text &quot;XmStringBaseline&quot; &quot;compound string functions&quot; &quot;XmStringBaseline&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Dimension XmStringBaseline(
XmRenderTable rendertable,
XmString string);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringBaseline</b> returns the number of pixels between the top of the character box and the baseline of the first line of text in the provided compound string.</p>
<dl> 
<dt><i>rendertable</i></dt> 
<dd>Specifies the render table</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the string</dd>
</dl> <h2>RETURN</h2>
<p>Returns the number of pixels between the top of the character box and the baseline of the first line of text.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
