---
title: "gui_textout_ex(3)"
name: "gui_textout_ex"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gui_textout_ex/"
description: "gui_textout_ex – Draws a text string onto the screen with keyboard shortcut underbars. Allegro game programming library."
---

<p>gui_textout_ex – Draws a text string onto the screen with keyboard shortcut underbars. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int gui_textout_ex(BITMAP *bmp, const char *s, int x, y, color, bg, centre);</code></pre><h2>DESCRIPTION</h2>
<p>Helper function for use by the GUI routines. Draws a text string onto the screen, interpreting the '&amp;' character as an underbar for displaying keyboard shortcuts. Returns the width of the output string in pixels.</p>
 <h2>SEE ALSO</h2>
<p><b>gui_strlen</b>(3alleg4)</p>
