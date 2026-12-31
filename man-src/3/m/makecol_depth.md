---

title: "makecol_depth(3)"
name: "makecol_depth"
section: "3"
letter: "m"
url: "/docs/linux/man/3-makecol_depth/"
description: "makecol_depth – Converts an RGB value into the specified pixel format. Allegro game programming library."
---

<p>makecol_depth – Converts an RGB value into the specified pixel format. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int makecol_depth(int color_depth, int r, int g, int b);</code></pre><h2>DESCRIPTION</h2>
<p>Converts colors from a hardware independent format (red, green, and blue values ranging 0-255) to the pixel format required by the specified color depth. Example:</p>

<pre>   /* Compose the green color for 15 bit color depth. */
   int green_15bit = makecol_depth(15, 0, 255, 0);</pre> <h2>RETURN VALUE</h2>
<p>Returns the requested RGB triplet in the specified color depth.</p>
 <h2>SEE ALSO</h2>
<p><b>makeacol</b>(3alleg4), <b>makecol</b>(3alleg4), <b>makecol8</b>(3alleg4), <b>makecol15_dither</b>(3alleg4), <b>rgb_map</b>(3alleg4), <b>set_color_depth</b>(3alleg4)</p>
