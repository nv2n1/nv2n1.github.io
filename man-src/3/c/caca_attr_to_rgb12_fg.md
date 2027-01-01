---
title: "caca_attr_to_rgb12_fg(3)"
name: "caca_attr_to_rgb12_fg"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_attr_to_rgb12_fg/"
description: "caca_attributes – libcaca attribute conversions"
---

<p>caca_attributes – libcaca attribute conversions</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>libcaca character set conversions</p><h3>Functions</h3><pre><code>__extern uint32_t caca_get_attr (caca_canvas_t const *, int, int)
Get the text attribute at the given coordinates. __extern int caca_set_attr (caca_canvas_t *, uint32_t)
Set the default character attribute. __extern int caca_unset_attr (caca_canvas_t *, uint32_t)
Unset flags in the default character attribute. __extern int caca_toggle_attr (caca_canvas_t *, uint32_t)
Toggle flags in the default character attribute. __extern int caca_put_attr (caca_canvas_t *, int, int, uint32_t)
Set the character attribute at the given coordinates. __extern int caca_set_color_ansi (caca_canvas_t *, uint8_t, uint8_t)
Set the default colour pair for text (ANSI version). __extern int caca_set_color_argb (caca_canvas_t *, uint16_t, uint16_t)
Set the default colour pair for text (truecolor version). __extern uint8_t caca_attr_to_ansi (uint32_t)
Get DOS ANSI information from attribute. __extern uint8_t caca_attr_to_ansi_fg (uint32_t)
Get ANSI foreground information from attribute. __extern uint8_t caca_attr_to_ansi_bg (uint32_t)
Get ANSI background information from attribute. __extern uint16_t caca_attr_to_rgb12_fg (uint32_t)
Get 12-bit RGB foreground information from attribute. __extern uint16_t caca_attr_to_rgb12_bg (uint32_t)
Get 12-bit RGB background information from attribute. __extern void caca_attr_to_argb64 (uint32_t, uint8_t[8])
Get 64-bit ARGB information from attribute.</code></pre><h2>Detailed Description</h2>
<p>These functions perform conversions between attribute values.</p> <h2>Function Documentation</h2> <h3>__extern uint32_t caca_get_attr (<b>caca_canvas_t</b> const * cv, int x, int y)</h3>
<p>Get the internal <i>libcaca</i> attribute value of the character at the given coordinates. The attribute value has 32 significant bits, organised as follows from MSB to LSB:</p>
<ul> <li>3 bits for the background alpha</li> <li>4 bits for the background red component</li> <li>4 bits for the background green component</li> <li>3 bits for the background blue component</li> <li>3 bits for the foreground alpha</li> <li>4 bits for the foreground red component</li> <li>4 bits for the foreground green component</li> <li>3 bits for the foreground blue component</li> <li>4 bits for the bold, italics, underline and blink flags</li>
</ul>
<p>If the coordinates are outside the canvas boundaries, the current attribute is returned.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.
<br/>
<i>x</i> X coordinate.
<br/>
<i>y</i> Y coordinate.</p>
<p><b>Returns</b></p>
<p>The requested attribute.</p>
<p>Referenced by <b>caca_conio_textbackground()</b>, <b>caca_conio_textcolor()</b>, <b>caca_dither_bitmap()</b>, <b>caca_flush_figlet()</b>, and <b>caca_put_figchar()</b>.</p> <h3>__extern int caca_set_attr (<b>caca_canvas_t</b> * cv, uint32_t attr)</h3>
<p>Set the default character attribute for drawing. Attributes define foreground and background colour, transparency, bold, italics and underline styles, as well as blink. String functions such as <b>caca_printf()</b> and graphical primitive functions such as <b>caca_draw_line()</b> will use this attribute.</p>

<p>The value of <i>attr</i> is either:</p>
<ul> <li>a 32-bit integer as returned by <b>caca_get_attr()</b>, in which case it also contains colour information,</li> <li>a combination (bitwise OR) of style values (<i>CACA_UNDERLINE</i>, <i>CACA_BLINK</i>, <i>CACA_BOLD</i> and <i>CACA_ITALICS</i>), in which case setting the attribute does not modify the current colour information.</li>
</ul>
<p>To retrieve the current attribute value, use caca_get_attr(-1,-1).</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.
<br/>
<i>attr</i> The requested attribute value.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>Referenced by <b>caca_dither_bitmap()</b>, and <b>caca_put_figchar()</b>.</p> <h3>__extern int caca_unset_attr (<b>caca_canvas_t</b> * cv, uint32_t attr)</h3>
<p>Unset flags in the default character attribute for drawing. Attributes define foreground and background colour, transparency, bold, italics and underline styles, as well as blink. String functions such as <b>caca_printf()</b> and graphical primitive functions such as <b>caca_draw_line()</b> will use this attribute.</p>

<p>The value of <i>attr</i> is a combination (bitwise OR) of style values (<i>CACA_UNDERLINE</i>, <i>CACA_BLINK</i>, <i>CACA_BOLD</i> and <i>CACA_ITALICS</i>). Unsetting these attributes does not modify the current colour information.</p>

<p>To retrieve the current attribute value, use caca_get_attr(-1,-1).</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.
<br/>
<i>attr</i> The requested attribute values to unset.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p> <h3>__extern int caca_toggle_attr (<b>caca_canvas_t</b> * cv, uint32_t attr)</h3>
<p>Toggle flags in the default character attribute for drawing. Attributes define foreground and background colour, transparency, bold, italics and underline styles, as well as blink. String functions such as <b>caca_printf()</b> and graphical primitive functions such as <b>caca_draw_line()</b> will use this attribute.</p>

<p>The value of <i>attr</i> is a combination (bitwise OR) of style values (<i>CACA_UNDERLINE</i>, <i>CACA_BLINK</i>, <i>CACA_BOLD</i> and <i>CACA_ITALICS</i>). Toggling these attributes does not modify the current colour information.</p>

<p>To retrieve the current attribute value, use caca_get_attr(-1,-1).</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.
<br/>
<i>attr</i> The requested attribute values to toggle.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p> <h3>__extern int caca_put_attr (<b>caca_canvas_t</b> * cv, int x, int y, uint32_t attr)</h3>
<p>Set the character attribute, without changing the character's value. If the character at the given coordinates is a fullwidth character, both cells' attributes are replaced.</p>

<p>The value of <i>attr</i> is either:</p>
<ul> <li>a 32-bit integer as returned by <b>caca_get_attr()</b>, in which case it also contains colour information,</li> <li>a combination (bitwise OR) of style values (<i>CACA_UNDERLINE</i>, <i>CACA_BLINK</i>, <i>CACA_BOLD</i> and <i>CACA_ITALICS</i>), in which case setting the attribute does not modify the current colour information.</li>
</ul>
<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.
<br/>
<i>x</i> X coordinate.
<br/>
<i>y</i> Y coordinate.
<br/>
<i>attr</i> The requested attribute value.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>References <b>caca_add_dirty_rect()</b>, and <b>CACA_MAGIC_FULLWIDTH</b>.</p>
<p>Referenced by <b>caca_flush_figlet()</b>, and <b>caca_put_figchar()</b>.</p> <h3>__extern int caca_set_color_ansi (<b>caca_canvas_t</b> * cv, uint8_t fg, uint8_t bg)</h3>
<p>Set the default ANSI colour pair for text drawing. String functions such as <b>caca_printf()</b> and graphical primitive functions such as <b>caca_draw_line()</b> will use these attributes.</p>

<p>Color values are those defined in <b>caca.h</b>, such as CACA_RED or CACA_TRANSPARENT.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL At least one of the colour values is invalid.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.
<br/>
<i>fg</i> The requested ANSI foreground colour.
<br/>
<i>bg</i> The requested ANSI background colour.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>Referenced by <b>caca_conio_textbackground()</b>, <b>caca_conio_textcolor()</b>, <b>caca_create_canvas()</b>, and <b>caca_dither_bitmap()</b>.</p> <h3>__extern int caca_set_color_argb (<b>caca_canvas_t</b> * cv, uint16_t fg, uint16_t bg)</h3>
<p>Set the default ARGB colour pair for text drawing. String functions such as <b>caca_printf()</b> and graphical primitive functions such as <b>caca_draw_line()</b> will use these attributes.</p>

<p>Colors are 16-bit ARGB values, each component being coded on 4 bits. For instance, 0xf088 is solid dark cyan (A=15 R=0 G=8 B=8), and 0x8fff is white with 50% alpha (A=8 R=15 G=15 B=15).</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.
<br/>
<i>fg</i> The requested ARGB foreground colour.
<br/>
<i>bg</i> The requested ARGB background colour.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p> <h3>__extern uint8_t caca_attr_to_ansi (uint32_t attr)</h3>
<p>Get the ANSI colour pair for a given attribute. The returned value is an 8-bit value whose higher 4 bits are the background colour and lower 4 bits are the foreground colour.</p>

<p>If the attribute has ARGB colours, the nearest colour is used. Special attributes such as <i>CACA_DEFAULT</i> and <i>CACA_TRANSPARENT</i> are not handled and are both replaced with <i>CACA_LIGHTGRAY</i> for the foreground colour and <i>CACA_BLACK</i> for the background colour.</p>

<p>This function never fails. If the attribute value is outside the expected 32-bit range, higher order bits are simply ignored.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The requested attribute value.</p>
<p><b>Returns</b></p>
<p>The corresponding DOS ANSI value.</p>
<p>References <b>CACA_BLACK</b>, and <b>CACA_LIGHTGRAY</b>.</p> <h3>__extern uint8_t caca_attr_to_ansi_fg (uint32_t attr)</h3>
<p>Get the ANSI foreground colour value for a given attribute. The returned value is either one of the <i>CACA_RED</i>, <i>CACA_BLACK</i> etc. predefined colours, or the special value <i>CACA_DEFAULT</i> meaning the media's default foreground value, or the special value <i>CACA_TRANSPARENT</i>.</p>

<p>If the attribute has ARGB colours, the nearest colour is returned.</p>

<p>This function never fails. If the attribute value is outside the expected 32-bit range, higher order bits are simply ignored.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The requested attribute value.</p>
<p><b>Returns</b></p>
<p>The corresponding ANSI foreground value.</p>
<p>Referenced by <b>caca_conio_textbackground()</b>.</p> <h3>__extern uint8_t caca_attr_to_ansi_bg (uint32_t attr)</h3>
<p>Get the ANSI background colour value for a given attribute. The returned value is either one of the <i>CACA_RED</i>, <i>CACA_BLACK</i> etc. predefined colours, or the special value <i>CACA_DEFAULT</i> meaning the media's default background value, or the special value <i>CACA_TRANSPARENT</i>.</p>

<p>If the attribute has ARGB colours, the nearest colour is returned.</p>

<p>This function never fails. If the attribute value is outside the expected 32-bit range, higher order bits are simply ignored.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The requested attribute value.</p>
<p><b>Returns</b></p>
<p>The corresponding ANSI background value.</p>
<p>Referenced by <b>caca_conio_textcolor()</b>.</p> <h3>__extern uint16_t caca_attr_to_rgb12_fg (uint32_t attr)</h3>
<p>Get the 12-bit foreground colour value for a given attribute. The returned value is a native-endian encoded integer with each red, green and blue values encoded on 8 bits in the following order:</p>
<ul> <li>8-11 most significant bits: red</li> <li>4-7 most significant bits: green</li> <li>least significant bits: blue</li>
</ul>
<p>This function never fails. If the attribute value is outside the expected 32-bit range, higher order bits are simply ignored.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The requested attribute value.</p>
<p><b>Returns</b></p>
<p>The corresponding 12-bit RGB foreground value.</p>
<p>References <b>CACA_DEFAULT</b>, <b>CACA_LIGHTGRAY</b>, and <b>CACA_TRANSPARENT</b>.</p> <h3>__extern uint16_t caca_attr_to_rgb12_bg (uint32_t attr)</h3>
<p>Get the 12-bit background colour value for a given attribute. The returned value is a native-endian encoded integer with each red, green and blue values encoded on 8 bits in the following order:</p>
<ul> <li>8-11 most significant bits: red</li> <li>4-7 most significant bits: green</li> <li>least significant bits: blue</li>
</ul>
<p>This function never fails. If the attribute value is outside the expected 32-bit range, higher order bits are simply ignored.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The requested attribute value.</p>
<p><b>Returns</b></p>
<p>The corresponding 12-bit RGB background value.</p>
<p>References <b>CACA_BLACK</b>, <b>CACA_DEFAULT</b>, and <b>CACA_TRANSPARENT</b>.</p> <h3>__extern void caca_attr_to_argb64 (uint32_t attr, uint8_t argb[8])</h3>
<p>Get the 64-bit colour and alpha values for a given attribute. The values are written as 8-bit integers in the <i>argb</i> array in the following order:</p>
<ul> <li><i>argb</i>[0]: background alpha value</li> <li><i>argb</i>[1]: background red value</li> <li><i>argb</i>[2]: background green value</li> <li><i>argb</i>[3]: background blue value</li> <li><i>argb</i>[4]: foreground alpha value</li> <li><i>argb</i>[5]: foreground red value</li> <li><i>argb</i>[6]: foreground green value</li> <li><i>argb</i>[7]: foreground blue value</li>
</ul>
<p>This function never fails. If the attribute value is outside the expected 32-bit range, higher order bits are simply ignored.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> The requested attribute value.
<br/>
<i>argb</i> An array of 8-bit integers.</p>
<p>References <b>CACA_BLACK</b>, <b>CACA_DEFAULT</b>, <b>CACA_LIGHTGRAY</b>, and <b>CACA_TRANSPARENT</b>.</p>
<p>Referenced by <b>caca_render_canvas()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
