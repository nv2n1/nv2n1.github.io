---
title: "xmstringbytecompare(3)"
name: "xmstringbytecompare"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringbytecompare/"
description: "XmStringByteCompare – A compound string function that indicates the results of a byte-by-byte comparison \"XmStringByteCompare\" \"compound string functions\" \"XmStringByteCompare\""
---

<p><b>XmStringByteCompare</b> – A compound string function that indicates the results of a byte-by-byte comparison &quot;XmStringByteCompare&quot; &quot;compound string functions&quot; &quot;XmStringByteCompare&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmStringByteCompare(
XmString s1,
XmString s2);</code></pre><h2>DESCRIPTION</h2>
<p>This function is obsolete and exists for compatibility with previous releases. <b>XmStringByteCompare</b> returns a Boolean indicating the results of a byte-by-byte comparison of two compound strings.</p>
<p>In general, if two compound strings are created with the same (<b>char *</b>) string using <b>XmStringCreateLocalized</b> in the same language environment, the compound strings compare as equal. If two compound strings are created with the same (<b>char *</b>) string and the same font list element tag set other than <b>XmFONTLIST_DEFAULT_TAG</b> using <b>XmStringCreate</b>, the strings compare as equal.</p>
<p>In some cases, once a compound string is put into a widget, that string is converted into an internal form to allow faster processing. Part of the conversion process strips out unnecessary or redundant information. If an application then does an <b>XtGetValues</b> to retrieve a compound string from a widget (specifically, Label and all of its subclasses), it is not guaranteed that the compound string returned is byte-for-byte the same as the string given to the widget originally.</p>
<dl> 
<dt><i>s1</i></dt> 
<dd>Specifies a compound string to be compared with <i>s2</i></dd> 
<dt><i>s2</i></dt> 
<dd>Specifies a compound string to be compared with <i>s1</i></dd>
</dl> <h2>RETURN</h2>
<p>Returns True if two compound strings are identical byte-by-byte.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3) and <b><a href="/docs/linux/man/3-xmstringcreatelocalized/">XmStringCreateLocalized</a></b>(3).</p>
