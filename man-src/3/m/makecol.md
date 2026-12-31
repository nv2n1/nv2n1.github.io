---

title: "makecol(3)"
name: "makecol"
section: "3"
letter: "m"
url: "/docs/linux/man/3-makecol/"
description: "makecol – Converts an RGB value into the current pixel format. Allegro game programming library."
---

<p>makecol – Converts an RGB value into the current pixel format. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int makecol(int r, int g, int b);</code></pre><h2>DESCRIPTION</h2>
<p>Converts colors from a hardware independent format (red, green, and blue values ranging 0-255) to the pixel format required by the current video mode, calling the preceding 8, 15, 16, 24, or 32-bit makecol functions as appropriate. Example:</p>

<pre>   /* Regardless of color depth, this will look green. */
   int green_color = makecol(0, 255, 0);</pre> <h2>RETURN VALUE</h2>
<p>Returns the requested RGB triplet in the current color depth.</p>
 <h2>SEE ALSO</h2>
<p><b>makeacol</b>(3alleg4), <b>makecol8</b>(3alleg4), <b>makecol_depth</b>(3alleg4), <b>makecol15_dither</b>(3alleg4), <b>rgb_map</b>(3alleg4), <b>set_color_depth</b>(3alleg4)</p>
