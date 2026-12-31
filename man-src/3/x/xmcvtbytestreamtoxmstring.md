---
title: "xmcvtbytestreamtoxmstring(3)"
name: "xmcvtbytestreamtoxmstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcvtbytestreamtoxmstring/"
description: "XmCvtByteStreamToXmString – A compound string function that converts from a compound string in Byte Stream format to a compound string \"XmCvtByteStreamToXmString\" \"compound string functions\" \"XmCvtByteStreamToXmString\""
---

<p><b>XmCvtByteStreamToXmString</b> – A compound string function that converts from a compound string in Byte Stream format to a compound string &quot;XmCvtByteStreamToXmString&quot; &quot;compound string functions&quot; &quot;XmCvtByteStreamToXmString&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmCvtByteStreamToXmString(
unsigned char *property);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCvtByteStreamToXmString</b> converts a stream of bytes representing a compound string in Byte Stream format to a compound string. This routine is typically used by the destination of a data transfer operation to produce a compound string from a transferred Byte Stream representation.</p>
<dl> 
<dt><i>property</i></dt> 
<dd>Specifies a compound string representation in Byte Stream format.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a compound string. The function allocates space to hold the returned compound string. The application is responsible for managing this allocated space. The application can recover this allocated space by calling <b>XmStringFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3), <b><a href="/docs/linux/man/3-xmcvtxmstringtobytestream/">XmCvtXmStringToByteStream</a></b>(3), and <b><a href="/docs/linux/man/3-xmstringfree/">XmStringFree</a></b>(3).</p>
