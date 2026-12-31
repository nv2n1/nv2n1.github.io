---

title: "excolmap(3)"
name: "excolmap"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excolmap/"
description: "excolmap – Creating graphical effects with color mapping tables. Allegro game programming library."
---

<p>excolmap – Creating graphical effects with color mapping tables. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example excolmap</p><h2>DESCRIPTION</h2>
<p>This program demonstrates how to create custom graphic effects with the create_color_table function. Allegro drawing routines are affected by any color table you might have set up. In the first part of this example, a greyscale color table is set. The result is that a simple rectfill call, instead of drawing a rectangle with color zero, uses the already drawn pixels to determine the pixel to be drawn (read the comment of return_grey_color() for a precise description of the algorithm). In the second part of the test, the color table is changed to be an inverse table, meaning that any pixel drawn will be shown as its color values had been inverted.</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>COLOR_MAP</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>PALETTE</b>(3alleg4), <b>RGB</b>(3alleg4), <b>RGB_MAP</b>(3alleg4), <b>SCREEN_H</b>(3alleg4), <b>SCREEN_W</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>blit</b>(3alleg4), <b>circlefill</b>(3alleg4), <b>clear_keybuf</b>(3alleg4), <b>color_map</b>(3alleg4), <b>create_bitmap</b>(3alleg4), <b>create_color_table</b>(3alleg4), <b>create_rgb_table</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>drawing_mode</b>(3alleg4), <b>font</b>(3alleg4), <b>generate_332_palette</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>makecol</b>(3alleg4), <b>rectfill</b>(3alleg4), <b>rest</b>(3alleg4), <b>rgb_map</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>textout_centre_ex</b>(3alleg4), <b>vsync</b>(3alleg4)</p>
