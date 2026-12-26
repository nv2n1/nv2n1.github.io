---
title: "fcucs4toutf8(3)"
name: "fcucs4toutf8"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcucs4toutf8/"
description: "FcUcs4ToUtf8 – convert UCS4 to UTF-8"
---

<p>FcUcs4ToUtf8 – convert UCS4 to UTF-8</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
int FcUcs4ToUtf8 (FcChar32 src, FcChar8 dst[FC_UTF8_MAX_LEN]);</code></pre><h2>DESCRIPTION</h2>
<p>Converts the Unicode char from <i>src</i> into <i>dst</i> and returns the number of bytes needed to encode the char.</p>
