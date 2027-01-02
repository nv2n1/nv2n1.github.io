---
title: "RkCvtKana(3)"
name: "rkcvtkana"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkcvtkana/"
description: "RkCvtKana – convert double-width hiragana to double-width katakana"
---

<p><b><i>RkCvtKana</i></b> - convert double-width hiragana to double-width katakana</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkCvtKana(dst, maxdst, src, srclen)
unsigned char *dst;
int maxdst;
unsigned char *src;
int srclen;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkCvtKana</i> converts the <i>srclen</i> bytes of double-width hiragana data to double-width katakana, starting at the area <i>src</i>. A null character in <i>src</i> is not interpreted as the end of the string. The conversion result is stored in the area <i>dst</i>. Characters that are not subject to conversion are copied as they area. The conversion result is truncated to adjust to character boundaries in the EUC code when its byte length exceeds <i>maxdst</i> -1. <i>dst</i> is padded with null characters at the end if possible. EUC code is used to represent both <i>src</i> and <i>dst</i>.</p>
<p><b><i>NULL</i></b> can be specified in <i>dst</i>. <b><i>NULL</i></b> overrides the entire conversion result.</p> <h2>RETURN VALUE</h2>
<p>This function returns the byte length of the conversion result, or returns <b><i>0</i></b> if the value of <i>maxdst</i> is invalid.</p>
