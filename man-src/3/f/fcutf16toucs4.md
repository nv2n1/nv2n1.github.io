---
title: "fcutf16toucs4(3)"
name: "fcutf16toucs4"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcutf16toucs4/"
description: "FcUtf16ToUcs4 – convert UTF-16 to UCS4"
---

<p>FcUtf16ToUcs4 – convert UTF-16 to UCS4</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
int FcUtf16ToUcs4 (FcChar8 *src, FcEndian endian, FcChar32 *dst, int len);</code></pre><h2>DESCRIPTION</h2>
<p>Converts the next Unicode char from <i>src</i> into <i>dst</i> and returns the number of bytes containing the char. <i>src</i> must be at least <i>len</i> bytes long. Bytes of <i>src</i> are combined into 16-bit units according to <i>endian</i>.</p>
