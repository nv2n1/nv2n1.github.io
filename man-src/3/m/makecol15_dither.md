---

title: "makecol15_dither(3)"
name: "makecol15_dither"
section: "3"
letter: "m"
url: "/docs/linux/man/3-makecol15_dither/"
description: "makecol15_dither, makecol16_dither – Calculates a dithered 15 or 16-bit RGB value. Allegro game programming library."
---

<p>makecol15_dither, makecol16_dither – Calculates a dithered 15 or 16-bit RGB value. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int makecol15_dither(int r, int g, int b, int x, int y);
int makecol16_dither(int r, int g, int b, int x, int y);</code></pre><h2>DESCRIPTION</h2>
<p>Given both a color value and a pixel coordinate, calculate a dithered 15 or 16-bit RGB value. This can produce better results when reducing images from truecolor to hicolor. In addition to calling these functions directly, hicolor dithering can be automatically enabled when loading graphics by calling the set_color_conversion() function, for example set_color_conversion(COLORCONV_REDUCE_TRUE_TO_HI | COLORCONV_DITHER).</p>
<p>Example:</p>

<pre>   int pixel1, pixel2;
   
   /* The following two color values MAY be different. */
   pixel1 = makecol16_dither(255, 192, 64, 0, 0);
   pixel2 = makecol16_dither(255, 192, 64, 1, 0);</pre> <h2>RETURN VALUE</h2>
<p>Returns the RGB value dithered for the specified coordinate.</p>
 <h2>SEE ALSO</h2>
<p><b>makecol</b>(3alleg4), <b>makecol8</b>(3alleg4), <b>set_color_conversion</b>(3alleg4)</p>
