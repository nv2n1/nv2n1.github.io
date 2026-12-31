---
title: "xmstringcompare(3)"
name: "xmstringcompare"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringcompare/"
description: "XmStringCompare – A compound string function that compares two strings \"XmStringCompare\" \"compound string functions\" \"XmStringCompare\""
---

<p><b>XmStringCompare</b> – A compound string function that compares two strings &quot;XmStringCompare&quot; &quot;compound string functions&quot; &quot;XmStringCompare&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmStringCompare(
XmString s1,
XmString s2);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringCompare</b> returns a Boolean value indicating the results of a semantically equivalent comparison of two compound strings.</p>
<p>Semantically equivalent means that the strings have the same text components, font list element tags, directions, and separators. In general, if two compound strings are created with the same (<b>char *</b>) string using <b>XmStringCreateLocalized</b> in the same language environment, the compound strings compare as equal. If two compound strings are created with the same text and tag argument using <b>XmStringCreate</b>, the strings compare as equal.</p>
<dl> 
<dt><i>s1</i></dt> 
<dd>Specifies a compound string to be compared with <i>s2</i></dd> 
<dt><i>s2</i></dt> 
<dd>Specifies a compound string to be compared with <i>s1</i></dd>
</dl> <h2>RETURN</h2>
<p>Returns True if two compound strings are equivalent.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3) and <b><a href="/docs/linux/man/3-xmstringcreatelocalized/">XmStringCreateLocalized</a></b>(3).</p>
