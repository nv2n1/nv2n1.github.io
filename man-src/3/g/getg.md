---

title: "getg(3)"
name: "getg"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getg/"
description: "getr, getg, getb, geta – Extract a color component from the current pixel format. Allegro game programming library."
---

<p>getr, getg, getb, geta – Extract a color component from the current pixel format. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int getr(int c);
int getg(int c);
int getb(int c);
int geta(int c);</code></pre><h2>DESCRIPTION</h2>
<p>Given a color in the format being used by the current video mode, these functions extract one of the red, green, blue, or alpha components (ranging 0-255), calling the preceding 8, 15, 16, 24, or 32-bit get functions as appropriate. The alpha part is only meaningful for 32-bit pixels. Example:</p>

<pre>   int r, g, b, color_value;
   
   color_value = getpixel(screen, 100, 100);
   r = getr(color_value);
   g = getg(color_value);
   b = getb(color_value);</pre>
 <h2>SEE ALSO</h2>
<p><b>getr8</b>(3alleg4), <b>getr_depth</b>(3alleg4), <b>makecol</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>exalpha</b>(3alleg4)</p>
