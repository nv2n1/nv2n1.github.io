---
title: "RkCvtRoma(3)"
name: "rkcvtroma"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkcvtroma/"
description: "RkCvtRoma – convert an entire character string from Romaji to kana by iteratively using RkMapRoma"
---

<p><b><i>RkCvtRoma</i></b> - convert an entire character string from Romaji to kana by iteratively using <b><i>RkMapRoma</i></b></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkCvtRoma(romaji, dst, maxdst, src, srclen, flags)
struct RkRxDic *romaji;
unsigned char *dst;
int maxdst;
unsigned char *src;
int srclen;
int flags;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkCvtRoma</i> converts an entire <i>src</i> character string from Romaji to kana by iteratively using <i>RkMapRoma</i>. The parameters are similar to <i>RkMapRoma(3)</i>, except that <i>status</i> is wanting.</p> <h2>RETURN VALUE</h2>
<p>This function returns the byte length of the conversion result.</p> <h2>SEE ALSO</h2>
<p><b><i>RkMapRoma</i></b>(3)</p>
