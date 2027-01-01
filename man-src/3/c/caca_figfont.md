---
title: "caca_figfont(3)"
name: "caca_figfont"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_figfont/"
description: "caca_figfont – libcaca FIGfont handling"
---

<p>caca_figfont – libcaca FIGfont handling</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>libcaca file IO</p><h3>Functions</h3><pre><code>__extern int caca_canvas_set_figfont (caca_canvas_t *, char const *)
load a figfont and attach it to a canvas __extern int caca_set_figfont_smush (caca_canvas_t *, char const *)
set the smushing mode of the figfont rendering __extern int caca_set_figfont_width (caca_canvas_t *, int)
set the width of the figfont rendering __extern int caca_put_figchar (caca_canvas_t *, uint32_t)
paste a character using the current figfont __extern int caca_flush_figlet (caca_canvas_t *)
flush the figlet context</code></pre><h2>Detailed Description</h2>
<p>These functions provide FIGlet and TOIlet font handling routines.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
