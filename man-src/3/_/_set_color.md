---
title: "_set_color(3)"
name: "_set_color"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_set_color/"
description: "_set_color – Inline version of set_color(). Allegro game programming library."
---

<p>_set_color – Inline version of set_color(). Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void _set_color(int index, const RGB *p);</code></pre><h2>DESCRIPTION</h2>
<p>This is an inline version of set_color(), intended for use in the vertical retrace simulator callback function (retrace_proc, which is now deprecated).</p>
<p>If you really must use _set_color from retrace_proc, note that it should only be used under DOS, in VGA mode 13h and mode-X. Some SVGA chipsets aren't VGA compatible (set_color() and set_palette() will use VESA calls on these cards, but _set_color() doesn't know about that).</p>
 <h2>SEE ALSO</h2>
<p><b>set_color</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>ex3buf</b>(3alleg4)</p>
