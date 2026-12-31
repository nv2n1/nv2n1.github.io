---

title: "destroy_gfx_mode_list(3)"
name: "destroy_gfx_mode_list"
section: "3"
letter: "d"
url: "/docs/linux/man/3-destroy_gfx_mode_list/"
description: "destroy_gfx_mode_list – Frees the list created by get_gfx_mode_list(). Allegro game programming library."
---

<p>destroy_gfx_mode_list – Frees the list created by get_gfx_mode_list(). Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void destroy_gfx_mode_list(GFX_MODE_LIST *mode_list);</code></pre><h2>DESCRIPTION</h2>
<p>Removes the mode list created by get_gfx_mode_list() from memory. Use this once you are done with the generated mode list to avoid memory leaks in your program.</p>
 <h2>SEE ALSO</h2>
<p><b>get_gfx_mode_list</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_color_depth</b>(3alleg4)</p>
