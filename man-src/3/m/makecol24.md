---

title: "makecol24(3)"
name: "makecol24"
section: "3"
letter: "m"
url: "/docs/linux/man/3-makecol24/"
description: "makecol8, makecol15, makecol16, makecol24, makecol32 – Converts an RGB value into a display dependent pixel format. Allegro game programming library."
---

<p>makecol8, makecol15, makecol16, makecol24, makecol32 – Converts an RGB value into a display dependent pixel format. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int makecol8(int r, int g, int b);
int makecol15(int r, int g, int b);
int makecol16(int r, int g, int b);
int makecol24(int r, int g, int b);
int makecol32(int r, int g, int b);</code></pre><h2>DESCRIPTION</h2>
<p>These functions convert colors from a hardware independent form (red, green, and blue values ranging 0-255) into various display dependent pixel formats. Converting to 15, 16, 24, or 32-bit formats only takes a few shifts, so it is fairly efficient. Converting to an 8-bit color involves searching the palette to find the closest match, which is quite slow unless you have set up an RGB mapping table (see below). Example:</p>

<pre>   /* 16 bit color version of green. */
   int green_color = makecol16(0, 255, 0);</pre> <h2>RETURN VALUE</h2>
<p>Returns the requested RGB triplet in the specified color depth.</p>
 <h2>SEE ALSO</h2>
<p><b>makeacol32</b>(3alleg4), <b>makecol</b>(3alleg4), <b>makecol_depth</b>(3alleg4), <b>makecol15_dither</b>(3alleg4), <b>rgb_map</b>(3alleg4), <b>bestfit_color</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>exrgbhsv</b>(3alleg4)</p>
