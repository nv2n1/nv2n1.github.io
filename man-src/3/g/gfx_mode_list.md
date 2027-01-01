---
title: "GFX_MODE_LIST(3)"
name: "gfx_mode_list"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfx_mode_list/"
description: "GFX_MODE_LIST – Stores an array of GFX_MODE structures. Allegro game programming library."
---

<p>GFX_MODE_LIST – Stores an array of GFX_MODE structures. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct GFX_MODE_LIST</code></pre><h2>DESCRIPTION</h2>
<pre>   int num_modes;
   GFX_MODE *mode;
   </pre>
<p>Structure returned by get_gfx_mode_list, which contains an array of GFX_MODE structures.</p>
 <h2>SEE ALSO</h2>
<p><b>GFX_MODE</b>(3alleg4), <b>get_gfx_mode_list</b>(3alleg4)</p>
