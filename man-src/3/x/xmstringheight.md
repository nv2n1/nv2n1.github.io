---
title: "xmstringheight(3)"
name: "xmstringheight"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringheight/"
description: "XmStringHeight – A compound string function that returns the line height of the given compound string \"XmStringHeight\" \"compound string functions\" \"XmStringHeight\""
---

<p><b>XmStringHeight</b> – A compound string function that returns the line height of the given compound string &quot;XmStringHeight&quot; &quot;compound string functions&quot; &quot;XmStringHeight&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Dimension XmStringHeight(
XmRenderTable rendertable,
XmString string);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringHeight</b> returns the height, in pixels, of the sum of all the line heights of the given compound string. Separator components delimit lines.</p>
<dl> 
<dt><i>rendertable</i></dt> 
<dd>Specifies the render table</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the string</dd>
</dl> <h2>RETURN</h2>
<p>Returns the height of the specified string.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
