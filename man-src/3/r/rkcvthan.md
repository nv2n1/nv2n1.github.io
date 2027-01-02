---
title: "RkCvtHan(3)"
name: "rkcvthan"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkcvthan/"
description: "RkCvtHan , RkwCvtHan – convert double-width symbols, alphanumeric characters, hiragana, and katakana to single-width characters"
---

<p><b><i>RkCvtHan</i></b> , <b><i>RkwCvtHan</i></b> - convert double-width symbols, alphanumeric characters, hiragana, and katakana to single-width characters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkCvtHan(dst, maxdst, src, srclen)
unsigned char *dst;
int maxdst;
unsigned char *src;
int srclen;
int RkwCvtHan(dst, maxdst, src, srclen)
wchar_t *dst;
int maxdst;
wchar_t *src;
int srclen;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkCvtHan</i> converts the <i>srclen</i> bytes of double-width symbol, alphanumeric characters, hiragana, and katakana data to single-width characters, starting at the area <i>src</i>. A null character in <i>src</i> is not interpreted as the end of the string. The conversion result is stored in the area <i>dst</i>. Characters that are not subject to conversion are copied as they are. The conversion result is truncated to adjust to character boundaries in the EUC code when its byte length exceeds <i>maxdst</i> -1. <i>dst</i> is padded with null characters at the end if possible. EUC code is used to represent both <i>src</i> and <i>dst</i>.</p>
<p><i>RkwCvtHan</i> is the wchar_t version of <i>RkCvtHan</i>. Arguments which specify the length are regarded as they count the character length instead of byte length.</p>
<p><b><i>NULL</i></b> can be specified in <i>dst</i>. <b><i>NULL</i></b> overrides the entire conversion result.</p> <h2>RETURN VALUE</h2>
<p>This function returns the byte length (or character length for RkwCvtHan) of the conversion result, or returns <b><i>0</i></b> if the value of <i>maxdst</i> is invalid.</p>
