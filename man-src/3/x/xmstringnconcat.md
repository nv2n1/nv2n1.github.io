---
title: "xmstringnconcat(3)"
name: "xmstringnconcat"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringnconcat/"
description: "XmStringNConcat – A compound string function that appends a specified number of bytes to a compound string \"XmStringNConcat\" \"compound string functions\" \"XmStringNConcat\""
---

<p><b>XmStringNConcat</b> – A compound string function that appends a specified number of bytes to a compound string &quot;XmStringNConcat&quot; &quot;compound string functions&quot; &quot;XmStringNConcat&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmStringNConcat(
XmString s1,
XmString s2,
int num_bytes);</code></pre><h2>DESCRIPTION</h2>
<p>This function is obsolete and exists for compatibility with previous releases. It is replaced by <b>XmStringConcat</b>. <b>XmStringNConcat</b> appends a specified number of bytes from <i>s2</i> to the end of <i>s1</i>, including tags, directional indicators, and separators. It then returns the resulting compound string. The original strings are preserved. The function allocates space for the resulting compound string. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmStringFree</b>.</p>
<dl> 
<dt><i>s1</i></dt> 
<dd>Specifies the compound string to which a copy of <i>s2</i> is appended.</dd> 
<dt><i>s2</i></dt> 
<dd>Specifies the compound string that is appended to the end of <i>s1</i>.</dd> 
<dt><i>num_bytes</i></dt> 
<dd>Specifies the number of bytes of <i>s2</i> to append to <i>s1</i>. If this value is less than the length of <i>s2</i>, as many bytes as possible, but possibly fewer than this value, will be appended to <i>s1</i> such that the resulting string is still a valid compound string.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a new compound string.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3) and <b><a href="/docs/linux/man/3-xmstringfree/">XmStringFree</a></b>(3).</p>
