---
title: "get_gfx_mode(3)"
name: "get_gfx_mode"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_gfx_mode/"
description: "get_gfx_mode – Returns the id of the current graphics driver. Allegro game programming library."
---

<p>get_gfx_mode – Returns the id of the current graphics driver. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int get_gfx_mode();</code></pre><h2>DESCRIPTION</h2>
<p>This function will let you determine which graphics driver is currently set by allegro. If no graphics driver is set, it will return GFX_NONE.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the id of the current graphics driver if there is one, or GFX_NONE if none is set.</p>
 <h2>SEE ALSO</h2>
<p><b>set_gfx_mode</b>(3alleg4), <b>is_windowed_mode</b>(3alleg4)</p>
