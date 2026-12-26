---
title: "fcutf16len(3)"
name: "fcutf16len"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcutf16len/"
description: "FcUtf16Len – count UTF-16 encoded chars"
---

<p>FcUtf16Len – count UTF-16 encoded chars</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcUtf16Len (FcChar8 *src, FcEndian endian, int len, int *nchar, int *wchar);</code></pre><h2>DESCRIPTION</h2>
<p>Counts the number of Unicode chars in <i>len</i> bytes of <i>src</i>. Bytes of <i>src</i> are combined into 16-bit units according to <i>endian</i>. Places that count in <i>nchar</i>. <i>wchar</i> contains 1, 2 or 4 depending on the number of bytes needed to hold the largest Unicode char counted. The return value indicates whether <i>string</i> is a well-formed UTF16 string.</p>
