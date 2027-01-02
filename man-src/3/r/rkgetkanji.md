---
title: "RkGetKanji(3)"
name: "rkgetkanji"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkgetkanji/"
description: "RkGetKanji – get the current candidate for the current clause"
---

<p><b><i>RkGetKanji</i></b> - get the current candidate for the current clause</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkGetkanji(cxnum, kanji, maxkanji)
int cxnum;
unsigned char *kanji;
int maxkanji;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkGetKanji</i> sets kanji in the area <i>kanji</i>. The resulting character string is truncated when its byte length exceeds <i>maxkanji</i> -1.</p> <h2>RETURN VALUE</h2>
<p>This function returns the length of the current candidate, or returns <b><i>-1</i></b>, without doing anything, if it has been run in a nonconversion mode context.</p>
