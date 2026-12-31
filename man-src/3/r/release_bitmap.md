---
title: "release_bitmap(3)"
name: "release_bitmap"
section: "3"
letter: "r"
url: "/docs/linux/man/3-release_bitmap/"
description: "release_bitmap – Releases a previously locked bitmap. Allegro game programming library."
---

<p>release_bitmap – Releases a previously locked bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void release_bitmap(BITMAP *bmp);</code></pre><h2>DESCRIPTION</h2>
<p>Releases a bitmap that was previously locked by calling acquire_bitmap(). If the bitmap was locked multiple times, you must release it the same number of times before it will truly be unlocked.</p>
 <h2>SEE ALSO</h2>
<p><b>acquire_bitmap</b>(3alleg4), <b>acquire_screen</b>(3alleg4), <b>release_screen</b>(3alleg4), <b>ex3buf</b>(3alleg4), <b>exaccel</b>(3alleg4), <b>expat</b>(3alleg4), <b>exquat</b>(3alleg4), <b>exscroll</b>(3alleg4), <b>exswitch</b>(3alleg4), <b>exupdate</b>(3alleg4)</p>
