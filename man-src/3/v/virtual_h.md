---
title: "virtual_h(3)"
name: "virtual_h"
section: "3"
letter: "v"
url: "/docs/linux/man/3-virtual_h/"
description: "VIRTUAL_W, VIRTUAL_H – Global define to obtain the virtual size of the screen. Allegro game programming library."
---

<p>VIRTUAL_W, VIRTUAL_H – Global define to obtain the virtual size of the screen. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
#define VIRTUAL_W;
#define VIRTUAL_H;</code></pre><h2>DESCRIPTION</h2>
<p>Global defines that return the width and height of the virtual screen, or zero if the screen has not been initialised yet. Example:</p>

<pre>   char buf[100];
   ...
   uszprintf(buf, sizeof(buf),
             &quot;The virtual screen size is %d x %d pixels&quot;,
             SCREEN_W, SCREEN_H);</pre>
 <h2>SEE ALSO</h2>
<p><b>screen</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>SCREEN_H</b>(3alleg4)</p>
