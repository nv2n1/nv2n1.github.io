---

title: "load_font(3)"
name: "load_font"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_font/"
description: "load_font – Loads a font from a file. Allegro game programming library."
---

<p>load_font – Loads a font from a file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
FONT *load_font(const char *filename, RGB *pal, void *param);</code></pre><h2>DESCRIPTION</h2>
<p>Loads a font from a file. At present, this supports loading fonts from a GRX format .fnt file, a 8x8 or 8x16 BIOS format .fnt file, a datafile or any bitmap format that can be loaded by load_bitmap().</p>
<p>If the font contains palette information, then the palette is returned in the second parameter, which should be an array of 256 RGB structures (a PALETTE). The pal argument may be NULL. In this case, the palette data, if present, is simply not returned.</p>
<p>The third parameter can be used to pass specific information to a custom loader routine. Normally, you can just leave this as NULL. Note that another way of loading fonts is embedding them into a datafile and using the datafile related functions.</p>
<p>Example:</p>

<pre>   FONT *myfont;
   PALETTE palette;
   ...
   myfont = load_font(&quot;my_font.pcx&quot;, palette, NULL);
   if (!myfont)
      abort_on_error(&quot;Couldn't load font!&quot;);
   ...
   textout_centre_ex(screen, myfont, &quot;This is my own pretty font!&quot;,
                     SCREEN_W / 2, SCREEN_H / 2, white, black);
   ...
   destroy_font(myfont);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the font or NULL on error. Remember that you are responsible for destroying the font when you are finished with it to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>register_font_file_type</b>(3alleg4), <b>load_bitmap</b>(3alleg4), <b>load_dat_font</b>(3alleg4), <b>load_bios_font</b>(3alleg4), <b>load_grx_font</b>(3alleg4), <b>load_grx_or_bios_font</b>(3alleg4), <b>load_bitmap_font</b>(3alleg4), <b>load_txt_font</b>(3alleg4), <b>destroy_font</b>(3alleg4), <b>exfont</b>(3alleg4)</p>
