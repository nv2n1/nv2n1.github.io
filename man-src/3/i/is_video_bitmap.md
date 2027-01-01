---
title: "is_video_bitmap(3)"
name: "is_video_bitmap"
section: "3"
letter: "i"
url: "/docs/linux/man/3-is_video_bitmap/"
description: "is_video_bitmap – Tells if a bitmap is a screen bitmap, video memory or sub bitmap. Allegro game programming library."
---

<p>is_video_bitmap – Tells if a bitmap is a screen bitmap, video memory or sub bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int is_video_bitmap(BITMAP *bmp);</code></pre><h2>DESCRIPTION</h2>
<p>Returns TRUE if bmp is the screen bitmap, a video memory bitmap, or a sub-bitmap of either.</p>
 <h2>SEE ALSO</h2>
<p><b>screen</b>(3alleg4), <b>create_video_bitmap</b>(3alleg4), <b>create_sub_bitmap</b>(3alleg4)</p>
