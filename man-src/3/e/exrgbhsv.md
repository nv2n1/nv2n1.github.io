---

title: "exrgbhsv(3)"
name: "exrgbhsv"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exrgbhsv/"
description: "exrgbhsv – RGB <-> HSV color space conversions. Allegro game programming library."
---

<p>exrgbhsv – RGB &lt;-&gt; HSV color space conversions. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example exrgbhsv</p><h2>DESCRIPTION</h2>
<p>This program shows how to convert colors between the different color-space representations. The central area of the screen will display the current color. On the top left corner of the screen, three sliders allow you to modify the red, green and blue value of the color. On the bottom right corner of the screen, three sliders allow you to modify the hue, saturation and value of the color. The color bars beneath the sliders show what the resulting color will look like when the slider is dragged to that position.</p>
<p>Additionally this example also shows how to &quot;inherit&quot; the behaviour of a GUI object and extend it, here used to create the sliders.</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>DIALOG</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>PALETTE</b>(3alleg4), <b>RGB</b>(3alleg4), <b>RGB_MAP</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>clear_to_color</b>(3alleg4), <b>create_bitmap_ex</b>(3alleg4), <b>create_rgb_table</b>(3alleg4), <b>d_bitmap_proc</b>(3alleg4), <b>d_box_proc</b>(3alleg4), <b>d_slider_proc</b>(3alleg4), <b>d_text_proc</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>do_dialog</b>(3alleg4), <b>font</b>(3alleg4), <b>generate_332_palette</b>(3alleg4), <b>get_color_depth</b>(3alleg4), <b>hsv_to_rgb</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>install_mouse</b>(3alleg4), <b>install_timer</b>(3alleg4), <b>key</b>(3alleg4), <b>makecol</b>(3alleg4), <b>makecol32</b>(3alleg4), <b>makecol8</b>(3alleg4), <b>object_message</b>(3alleg4), <b>rgb_map</b>(3alleg4), <b>rgb_to_hsv</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_color</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>textout_ex</b>(3alleg4), <b>vline</b>(3alleg4), <b>vsync</b>(3alleg4)</p>
