---
title: "gui_get_screen(3)"
name: "gui_get_screen"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gui_get_screen/"
description: "gui_get_screen – Returns the bitmap surface GUI routines draw to. Allegro game programming library."
---

<p>gui_get_screen – Returns the bitmap surface GUI routines draw to. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
BITMAP *gui_get_screen(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns the current bitmap surface the GUI routines will use for drawing. Note that this function will return screen if you have called gui_set_screen(NULL) previously, and will never return NULL.</p>
 <h2>SEE ALSO</h2>
<p><b>gui_set_screen</b>(3alleg4)</p>
