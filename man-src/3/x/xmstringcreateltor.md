---
title: "xmstringcreateltor(3)"
name: "xmstringcreateltor"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringcreateltor/"
description: "XmStringCreateLtoR – A compound string function that creates a compound string \"XmStringCreateLtoR\" \"compound string functions\" \"XmStringCreateLtoR\""
---

<p><b>XmStringCreateLtoR</b> – A compound string function that creates a compound string &quot;XmStringCreateLtoR&quot; &quot;compound string functions&quot; &quot;XmStringCreateLtoR&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmStringCreateLtoR(
char *text,
char *tag);</code></pre><h2>DESCRIPTION</h2>
<p>This function is obsolete and exists for compatibility with previous releases. It is replaced by <b>XmStringGenerate</b>. <b>XmStringCreateLtoR</b> creates a compound string with two components: text and a tag component. This function scans for <b>\n</b> characters in the text. When one is found, the text up to that point is put into a segment followed by a separator component. No final separator component is appended to the end of the compound string. The direction component defaults to left-to-right. This function assumes that the encoding is single byte rather than multibyte.</p>
<p>The function will allocate space to hold the returned compound string. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmStringFree</b>.</p>
<dl> 
<dt><i>text</i></dt> 
<dd>Specifies a NULL-terminated string to be used as the text component of the compound string.</dd> 
<dt><i>tag</i></dt> 
<dd>Specifies the tag component to be associated with the given text. The value <b>XmFONTLIST_DEFAULT_TAG</b> is retained for compatibility with previous releases.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a new compound string.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3) and <b><a href="/docs/linux/man/3-xmstringgenerate/">XmStringGenerate</a></b>(3).</p>
