---
title: "screen_w(3)"
name: "screen_w"
section: "3"
letter: "s"
url: "/docs/linux/man/3-screen_w/"
description: "SCREEN_W, SCREEN_H – Global define to obtain the size of the screen. Allegro game programming library."
---

<p>SCREEN_W, SCREEN_H – Global define to obtain the size of the screen. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
#define SCREEN_W;
#define SCREEN_H;</code></pre><h2>DESCRIPTION</h2>
<p>Global defines that return the width and height of the screen, or zero if the screen has not been initialised yet. Example:</p>

<pre>   char buf[100];
   ...
   uszprintf(buf, sizeof(buf),
             &quot;The screen size is %d x %d pixels&quot;,
             SCREEN_W, SCREEN_H);</pre>
 <h2>SEE ALSO</h2>
<p><b>screen</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>VIRTUAL_W</b>(3alleg4), <b>VIRTUAL_H</b>(3alleg4)</p>
