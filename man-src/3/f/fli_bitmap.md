---
title: "fli_bitmap(3)"
name: "fli_bitmap"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fli_bitmap/"
description: "fli_bitmap – Contains the current frame of the animation. Allegro game programming library."
---

<p>fli_bitmap – Contains the current frame of the animation. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern BITMAP *fli_bitmap;</code></pre><h2>DESCRIPTION</h2>
<p>Contains the current frame of the FLI/FLC animation. If there is no open animation, its value will be NULL.</p>
 <h2>SEE ALSO</h2>
<p><b>next_fli_frame</b>(3alleg4), <b>fli_bmp_dirty_from</b>(3alleg4), <b>fli_palette</b>(3alleg4)</p>
