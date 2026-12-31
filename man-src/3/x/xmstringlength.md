---
title: "xmstringlength(3)"
name: "xmstringlength"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringlength/"
description: "XmStringLength – A compound string function that obtains the length of a compound string \"XmStringLength\" \"compound string functions\" \"XmStringLength\""
---

<p><b>XmStringLength</b> – A compound string function that obtains the length of a compound string &quot;XmStringLength&quot; &quot;compound string functions&quot; &quot;XmStringLength&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
int XmStringLength(
XmString s1);</code></pre><h2>DESCRIPTION</h2>
<p>This function is obsolete and exists for compatibility with previous releases. It is replaced by <b>XmStringByteStreamLength</b>. <b>XmStringLength</b> obtains the length of a compound string. It returns the number of bytes in <i>s1</i> including all tags, direction indicators, and separators. If the compound string has an invalid structure, 0 (zero) is returned.</p>
<dl> 
<dt><i>s1</i></dt> 
<dd>Specifies the compound string</dd>
</dl> <h2>RETURN</h2>
<p>Returns the length of the compound string.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringbytestreamlength/">XmStringByteStreamLength</a></b>(3) and <b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
