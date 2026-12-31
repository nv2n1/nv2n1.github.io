---
title: "save_bitmap(3)"
name: "save_bitmap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-save_bitmap/"
description: "save_bitmap – Saves a bitmap into any supported file format. Allegro game programming library."
---

<p>save_bitmap – Saves a bitmap into any supported file format. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int save_bitmap(const char *filename, BITMAP *bmp, const RGB *pal);</code></pre><h2>DESCRIPTION</h2>
<p>Writes a bitmap into a file, using the specified palette, which should be an array of 256 RGB structures. The output format is determined from the filename extension: at present this function supports BMP, PCX and TGA formats.</p>
<p>Two things to watch out for: on some video cards it may be faster to copy the screen to a memory bitmap and save the latter, and if you use this to dump the screen into a file you may end up with an image much larger than you were expecting, because Allegro often creates virtual screens larger than the visible screen. You can get around this by using a sub-bitmap to specify which part of the screen to save, eg:</p>

<pre>   BITMAP *bmp;
   PALETTE pal;
   ...
   get_palette(pal);
   bmp = create_sub_bitmap(screen, 0, 0, SCREEN_W, SCREEN_H);
   save_bitmap(&quot;dump.pcx&quot;, bmp, pal);
   destroy_bitmap(bmp);</pre> <h2>RETURN VALUE</h2>
<p>Returns non-zero on error.</p>
 <h2>SEE ALSO</h2>
<p><b>save_bmp</b>(3alleg4), <b>save_pcx</b>(3alleg4), <b>save_tga</b>(3alleg4), <b>load_bitmap</b>(3alleg4), <b>register_bitmap_file_type</b>(3alleg4)</p>
