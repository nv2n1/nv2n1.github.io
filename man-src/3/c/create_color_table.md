---

title: "create_color_table(3)"
name: "create_color_table"
section: "3"
letter: "c"
url: "/docs/linux/man/3-create_color_table/"
description: "create_color_table – Fills a color mapping table for customised effects. Allegro game programming library."
---

<p>create_color_table – Fills a color mapping table for customised effects. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void create_color_table(COLOR_MAP *table, const PALETTE pal, void (*blend)(PALETTE pal, int x, int y, RGB *rgb), void (*callback)(int pos));</code></pre><h2>DESCRIPTION</h2>
<p>Fills the specified color mapping table with lookup data for doing customised effects with the specified palette, calling the blend function to determine the results of each color combination.</p>
<p>Your blend routine will be passed a pointer to the palette and the two indices of the colors which are to be combined, and should fill in the RGB structure with the desired result in 0-63 format. Allegro will then search the palette for the closest match to the RGB color that you requested, so it doesn't matter if the palette has no exact match for this color.</p>
<p>If the callback function is not NULL, it will be called 256 times during the calculation, allowing you to display a progress indicator. Example:</p>

<pre>   COLOR_MAP greyscale_table;
   ...
   void return_grey_color(const PALETTE pal,
                          int x, int y, RGB *rgb)
   {
      ...
   }
   ...
      /* Build a color lookup table for greyscale effect. */
      create_color_table(&amp;greyscale_table, pal,
                         return_grey_color, NULL);</pre>
 <h2>SEE ALSO</h2>
<p><b>color_map</b>(3alleg4), <b>create_light_table</b>(3alleg4), <b>create_trans_table</b>(3alleg4), <b>create_blender_table</b>(3alleg4), <b>draw_trans_sprite</b>(3alleg4), <b>draw_lit_sprite</b>(3alleg4), <b>draw_gouraud_sprite</b>(3alleg4), <b>rgb_map</b>(3alleg4), <b>excolmap</b>(3alleg4)</p>
