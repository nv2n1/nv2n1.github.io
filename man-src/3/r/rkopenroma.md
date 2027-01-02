---
title: "RkOpenRoma(3)"
name: "rkopenroma"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkopenroma/"
description: "RkOpenRoma – open the dictionary to use for Romaji-kana conversion"
---

<p><b><i>RkOpenRoma</i></b> - open the dictionary to use for Romaji-kana conversion</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
struct RkRxDic RkOpenRoma(filename)
char *filename;</code></pre><h2>DESCRIPTION</h2>
<p>Romaji-kana conversion is effected by using a Romaji-kana conversion table created by <i><a href="/docs/linux/man/1-mkromdic/">mkromdic</a>(1)</i>. <i>RkOpenRoma</i> opens this Romaji-kana conversion table. <i>filename</i> names the Romaji-kana conversion table file.</p> <h2>RETURN VALUE</h2>
<p>This function returns a pointer to the Romaji-kana conversion table if it has successfully been opened; otherwise, it returns <b><i>NULL</i></b>. This pointer must be passed to the Romaji-kana conversion functions.</p> <h2>SEE ALSO</h2>
<p><b><i>RkCloseRoma</i></b>(3), <b><i>mkromdic</i></b>(1)</p>
