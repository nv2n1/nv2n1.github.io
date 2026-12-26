---
title: "fcutf8len(3)"
name: "fcutf8len"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcutf8len/"
description: "FcUtf8Len – count UTF-8 encoded chars"
---

<p>FcUtf8Len – count UTF-8 encoded chars</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcUtf8Len (FcChar8 *src, int len, int *nchar, int *wchar);</code></pre><h2>DESCRIPTION</h2>
<p>Counts the number of Unicode chars in <i>len</i> bytes of <i>src</i>. Places that count in <i>nchar</i>. <i>wchar</i> contains 1, 2 or 4 depending on the number of bytes needed to hold the largest Unicode char counted. The return value indicates whether <i>src</i> is a well-formed UTF8 string.</p>
