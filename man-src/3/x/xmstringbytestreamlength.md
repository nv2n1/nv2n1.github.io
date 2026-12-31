---
title: "xmstringbytestreamlength(3)"
name: "xmstringbytestreamlength"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringbytestreamlength/"
description: "XmStringByteStreamLength – A function that returns the size of a string \"XmStringByteStreamLength\""
---

<p><b>XmStringByteStreamLength</b> – A function that returns the size of a string &quot;XmStringByteStreamLength&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
unsigned int XmStringByteStreamLength (string)
        unsigned char   *string;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringByteStreamLength</b> receives a byte stream format string and returns the size, in bytes, of that stream, including the header. Because of this header information, even a NULL <i>string</i> will cause <b>XmStringByteStreamLength</b> to return a non-zero value.</p>
<dl> 
<dt><i>string</i></dt> 
<dd>Specifies the byte stream format string.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Returns the size of <i>string</i>, including the header.</p>
