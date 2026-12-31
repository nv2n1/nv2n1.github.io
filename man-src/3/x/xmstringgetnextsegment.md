---
title: "xmstringgetnextsegment(3)"
name: "xmstringgetnextsegment"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringgetnextsegment/"
description: "XmStringGetNextSegment – A compound string function that fetches the bytes in the next segment of a compound string \"XmStringGetNextSegment\" \"compound string functions\" \"XmStringGetNextSegment\""
---

<p><b>XmStringGetNextSegment</b> – A compound string function that fetches the bytes in the next segment of a compound string &quot;XmStringGetNextSegment&quot; &quot;compound string functions&quot; &quot;XmStringGetNextSegment&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmStringGetNextSegment(
XmStringContext context,
char **text,
XmStringTag *tag,
XmStringDirection *direction,
Boolean *separator);</code></pre><h2>DESCRIPTION</h2>
<p>This routine is obsolete and exists for compatibility with previous releases. To read the contents of a compound string, read each component of the string with <b>XmStringGetNextTriple</b>. This <b>XmString</b> function returns the type, length, and value of the next component in the compound string. <b>XmStringGetNextSegment</b> fetches the bytes in the next segment; repeated calls fetch sequential segments. The <i>text</i>, <i>tag</i>, and <i>direction</i> of the fetched segment are returned each time. A Boolean status is returned to indicate whether a valid segment was successfully parsed.</p>
<p>If the function returns True, then the function allocates space to hold the returned <i>text</i> and <i>tag</i>. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>context</i></dt> 
<dd>Specifies the string context structure which was allocated by the <b>XmStringInitContext</b> function</dd> 
<dt><i>text</i></dt> 
<dd>Specifies a pointer to a NULL-terminated string</dd> 
<dt><i>tag</i></dt> 
<dd>Specifies a pointer to the font list element tag associated with the text</dd> 
<dt><i>direction</i></dt> 
<dd>Specifies a pointer to the direction of the text</dd> 
<dt><i>separator</i></dt> 
<dd>Specifies whether the next component of the compound string is a separator</dd>
</dl> <h2>RETURN</h2>
<p>Returns True if a valid segment is found.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3) and <b><a href="/docs/linux/man/3-xmstringinitcontext/">XmStringInitContext</a></b>(3).</p>
