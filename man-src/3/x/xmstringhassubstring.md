---
title: "xmstringhassubstring(3)"
name: "xmstringhassubstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringhassubstring/"
description: "XmStringHasSubstring – A compound string function that indicates whether one compound string is contained within another \"XmStringHasSubstring\" \"compound string functions\" \"XmStringHasSubstring\""
---

<p><b>XmStringHasSubstring</b> – A compound string function that indicates whether one compound string is contained within another &quot;XmStringHasSubstring&quot; &quot;compound string functions&quot; &quot;XmStringHasSubstring&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmStringHasSubstring(
XmString string,
XmString substring);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringHasSubstring</b> indicates whether or not one compound string is contained within another.</p>
<dl> 
<dt><i>string</i></dt> 
<dd>Specifies the compound string to be searched</dd> 
<dt><i>substring</i></dt> 
<dd>Specifies the compound string to be searched for</dd>
</dl> <h2>RETURN</h2>
<p>Returns True if <i>substring</i> has a single text component and if its text is completely contained within any single text component of <i>string</i>; otherwise, it returns False.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3) and <b><a href="/docs/linux/man/3-xmstringcreatelocalized/">XmStringCreateLocalized</a></b>(3).</p>
