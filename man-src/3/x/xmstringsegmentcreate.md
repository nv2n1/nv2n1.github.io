---
title: "xmstringsegmentcreate(3)"
name: "xmstringsegmentcreate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringsegmentcreate/"
description: "XmStringSegmentCreate – A compound string function that creates a compound string \"XmStringSegmentCreate\" \"compound string functions\" \"XmStringSegmentCreate\""
---

<p><b>XmStringSegmentCreate</b> – A compound string function that creates a compound string &quot;XmStringSegmentCreate&quot; &quot;compound string functions&quot; &quot;XmStringSegmentCreate&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmStringSegmentCreate(
char * text,
XmStringTag tag,
XmStringDirection direction,
Boolean separator);</code></pre><h2>DESCRIPTION</h2>
<p>This function is obsolete and exists for compatibility with previous releases. It can be replaced by using a combination of <b>XmStringComponentCreate</b> and <b>XmStringConcat</b>. <b>XmStringSegmentCreate</b> is a high-level function that assembles a compound string consisting of a font list element tag, a direction component, a text component, and an optional separator component.</p>
<p>The function allocates space for the returned compound string. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmStringFree</b>.</p>
<dl> 
<dt><i>text</i></dt> 
<dd>Specifies a NULL-terminated string to be used as the text component of the compound string.</dd> 
<dt><i>tag</i></dt> 
<dd>Specifies the tag component to be associated with the text. The value <b>XmFONTLIST_DEFAULT_TAG</b> is for compatibility with previous releases.</dd> 
<dt><i>direction</i></dt> 
<dd>Specifies the direction of the text.</dd> 
<dt><i>separator</i></dt> 
<dd>A value of False means the compound string does not have a separator at the end. A value of True, means a separator immediately follows the text component.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a new compound string.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
