---
title: "RkCloseRoma(3)"
name: "rkcloseroma"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkcloseroma/"
description: "RkCloseRoma , RkwCloseRoma – close the dictionary used for Romaji-kana conversion"
---

<p><b><i>RkCloseRoma</i></b> , <b><i>RkwCloseRoma</i></b> - close the dictionary used for Romaji-kana conversion</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
RkCloseRoma(romaji)
struct RkRxDic *romaji;
RkwCloseRoma(romaji)
struct RkRxDic *romaji;</code></pre><h2>DESCRIPTION</h2>
<p>Romaji-kana conversion is effected by using a Romaji-kana conversion table created by <i><a href="/docs/linux/man/1-mkromdic/">mkromdic</a>(1)</i>. <i>RkCloseRoma</i> closes this Romaji-kana conversion table. <i>romaji</i> specifies the pointer to the Romaji-kana conversion table returned by <i>RkOpenRoma(3)</i>.</p>
<p><i>RkwCloseRoma</i> is the similar function of <i>RkCloseRoma</i>. This is provided just because of naming convention.</p> <h2>SEE ALSO</h2>
<p><b><i>RkOpenRoma</i></b>(3)</p>
