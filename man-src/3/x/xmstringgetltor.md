---
title: "xmstringgetltor(3)"
name: "xmstringgetltor"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringgetltor/"
description: "XmStringGetLtoR – A compound string function that searches for a text segment in the input compound string \"XmStringGetLtoR\" \"compound string functions\" \"XmStringGetLtoR\""
---

<p><b>XmStringGetLtoR</b> – A compound string function that searches for a text segment in the input compound string &quot;XmStringGetLtoR&quot; &quot;compound string functions&quot; &quot;XmStringGetLtoR&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmStringGetLtoR(
XmString string,
XmStringCharSet tag,
char **text);</code></pre><h2>DESCRIPTION</h2>
<p>This function is obsolete and exists for compatibility with previous releases. It is replaced by <b>XmStringUnparse</b>. <b>XmStringGetLtoR</b> returns the first text component in the input compound string that is tagged with the given tag component. The returned text is to be a NULL-terminated sequence of single byte characters. If the function returns True, the function will allocate space to hold the returned <i>text</i>. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>string</i></dt> 
<dd>Specifies the compound string.</dd> 
<dt><i>tag</i></dt> 
<dd>Specifies the font list element tag associated with the text. A value of <b>XmFONTLIST_DEFAULT_TAG</b> identifies a locale text segment.</dd> 
<dt><i>text</i></dt> 
<dd>Specifies a pointer to a NULL terminated string.</dd>
</dl> <h2>RETURN</h2>
<p>Returns True if the matching text segment can be found. On return, <i>text</i> will have a NULL terminated byte sequence containing the matched segment.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
