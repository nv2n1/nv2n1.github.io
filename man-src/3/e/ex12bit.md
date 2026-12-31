---

title: "ex12bit(3)"
name: "ex12bit"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ex12bit/"
description: "ex12bit – How to fake a 12-bit truecolor mode on an 8-bit card. Allegro game programming library."
---

<p>ex12bit – How to fake a 12-bit truecolor mode on an 8-bit card. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example ex12bit</p><h2>DESCRIPTION</h2>
<p>This program sets up a 12-bit mode on any 8-bit card, by setting up a 256-colour palette that will fool the eye into grouping two 8-bit pixels into one 12-bit pixel. In order to do this, you make your 256-colour palette with all the combinations of blue and green, assuming green ranges from 0-15 and blue from 0-14. This takes up 16x15=240 colours. This leaves 16 colours to use as red (red ranges from 0-15). Then you put your green/blue in one pixel, and your red in the pixel next to it. The eye gets fooled into thinking it's all one pixel.</p>
<p>The example starts setting a normal 256 color mode, and construct a special palette for it. But then comes the trick: you need to write to a set of two adjacent pixels to form a single 12 bit dot. Two eight bit pixels is the same as one 16 bit pixel, so after setting the video mode you need to hack the screen bitmap about, halving the width and changing it to use the 16 bit drawing code. Then, once you have packed a color into the correct format (using the makecol12() function below), any of the normal Allegro drawing functions can be used with this 12 bit display!</p>
<p>Things to note:</p>
<p>The horizontal width is halved, so you get resolutions like 320x480, 400x600, and 512x768.</p>
<p>Because each dot is spread over two actual pixels, the display will be darker than in a normal video mode.</p>
<p>Any bitmap data will obviously need converting to the correct 12 bit format: regular 15 or 16 bit images won't display correctly...</p>
<p>Although this works like a truecolor mode, it is actually using a 256 color palette, so palette fades are still possible!</p>
<p>This code only works in linear screen modes (don't try Mode-X).</p>
 <h2>SEE ALSO</h2>
<p><b>BITMAP</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>MATRIX</b>(3alleg4), <b>PALETTE</b>(3alleg4), <b>RGB</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>apply_matrix</b>(3alleg4), <b>blit</b>(3alleg4), <b>circle</b>(3alleg4), <b>clear_bitmap</b>(3alleg4), <b>clear_keybuf</b>(3alleg4), <b>clear_to_color</b>(3alleg4), <b>create_bitmap</b>(3alleg4), <b>create_bitmap_ex</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>ellipsefill</b>(3alleg4), <b>fade_out</b>(3alleg4), <b>fixcos</b>(3alleg4), <b>fixed</b>(3alleg4), <b>fixsin</b>(3alleg4), <b>fixtoi</b>(3alleg4), <b>font</b>(3alleg4), <b>get_rotation_matrix</b>(3alleg4), <b>getpixel</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>itofix</b>(3alleg4), <b>keypressed</b>(3alleg4), <b>line</b>(3alleg4), <b>makecol</b>(3alleg4), <b>masked_blit</b>(3alleg4), <b>putpixel</b>(3alleg4), <b>rest</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_clip_rect</b>(3alleg4), <b>set_color</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>text_height</b>(3alleg4), <b>text_length</b>(3alleg4), <b>textout_ex</b>(3alleg4), <b>textprintf_ex</b>(3alleg4)</p>
