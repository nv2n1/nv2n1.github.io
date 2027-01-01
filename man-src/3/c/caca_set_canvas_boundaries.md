---
title: "caca_set_canvas_boundaries(3)"
name: "caca_set_canvas_boundaries"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_set_canvas_boundaries/"
description: "caca_canvas – libcaca canvas drawing"
---

<p>caca_canvas – libcaca canvas drawing</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>libcaca dirty rectangle manipulation</p><h3>Macros</h3><pre><code>#define CACA_MAGIC_FULLWIDTH 0x000ffffe</code></pre><h3>Functions</h3><pre><code>__extern int caca_gotoxy (caca_canvas_t *, int, int)
Set cursor position. __extern int caca_wherex (caca_canvas_t const *)
Get X cursor position. __extern int caca_wherey (caca_canvas_t const *)
Get Y cursor position. __extern int caca_put_char (caca_canvas_t *, int, int, uint32_t)
Print an ASCII or Unicode character. __extern uint32_t caca_get_char (caca_canvas_t const *, int, int)
Get the Unicode character at the given coordinates. __extern int caca_put_str (caca_canvas_t *, int, int, char const *)
Print a string. __extern int caca_printf (caca_canvas_t *, int, int, char const *,...)
Print a formated string. __extern int caca_vprintf (caca_canvas_t *, int, int, char const *, va_list)
Print a formated string (va_list version). __extern int caca_clear_canvas (caca_canvas_t *)
Clear the canvas. __extern int caca_set_canvas_handle (caca_canvas_t *, int, int)
Set cursor handle. __extern int caca_get_canvas_handle_x (caca_canvas_t const *)
Get X handle position. __extern int caca_get_canvas_handle_y (caca_canvas_t const *)
Get Y handle position. __extern int caca_blit (caca_canvas_t *, int, int, caca_canvas_t const *, caca_canvas_t const *)
Blit a canvas onto another one. __extern int caca_set_canvas_boundaries (caca_canvas_t *, int, int, int, int)
Set a canvas' new boundaries.</code></pre><h2>Detailed Description</h2>
<p>These functions provide low-level character printing routines and higher level graphics functions.</p> <h2>Macro Definition Documentation</h2> <h3>#define CACA_MAGIC_FULLWIDTH 0x000ffffe</h3>
<p>Used to indicate that the previous character was a fullwidth glyph.</p>
<p>Referenced by <b>caca_blit()</b>, <b>caca_flip()</b>, <b>caca_put_attr()</b>, <b>caca_put_char()</b>, and <b>caca_rotate_180()</b>.</p> <h2>Function Documentation</h2> <h3>__extern int caca_gotoxy (<b>caca_canvas_t</b> * cv, int x, int y)</h3>
<p>Put the cursor at the given coordinates. Functions making use of the cursor will use the new values. Setting the cursor position outside the canvas is legal but the cursor will not be shown.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.
<br/>
<i>x</i> X cursor coordinate.
<br/>
<i>y</i> Y cursor coordinate.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>Referenced by <b>caca_conio_cgets()</b>, <b>caca_conio_clrscr()</b>, <b>caca_conio_cprintf()</b>, <b>caca_conio_cputs()</b>, <b>caca_conio_gotoxy()</b>, <b>caca_conio_printf()</b>, and <b>caca_conio_putch()</b>.</p> <h3>__extern int caca_wherex (<b>caca_canvas_t</b> const * cv)</h3>
<p>Retrieve the X coordinate of the cursor's position.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.</p>
<p><b>Returns</b></p>
<p>The cursor's X coordinate.</p>
<p>Referenced by <b>caca_conio_cgets()</b>, <b>caca_conio_clreol()</b>, <b>caca_conio_cprintf()</b>, <b>caca_conio_cputs()</b>, <b>caca_conio_printf()</b>, <b>caca_conio_putch()</b>, and <b>caca_conio_wherex()</b>.</p> <h3>__extern int caca_wherey (<b>caca_canvas_t</b> const * cv)</h3>
<p>Retrieve the Y coordinate of the cursor's position.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.</p>
<p><b>Returns</b></p>
<p>The cursor's Y coordinate.</p>
<p>Referenced by <b>caca_conio_cgets()</b>, <b>caca_conio_clreol()</b>, <b>caca_conio_cprintf()</b>, <b>caca_conio_cputs()</b>, <b>caca_conio_printf()</b>, <b>caca_conio_putch()</b>, and <b>caca_conio_wherey()</b>.</p> <h3>__extern int caca_put_char (<b>caca_canvas_t</b> * cv, int x, int y, uint32_t ch)</h3>
<p>Print an ASCII or Unicode character at the given coordinates, using the default foreground and background colour values.</p>

<p>If the coordinates are outside the canvas boundaries, nothing is printed. If a fullwidth Unicode character gets overwritten, its remaining visible parts are replaced with spaces. If the canvas' boundaries would split the fullwidth character in two, a space is printed instead.</p>

<p>The behaviour when printing non-printable characters or invalid UTF-32 characters is undefined. To print a sequence of bytes forming an UTF-8 character instead of an UTF-32 character, use the <b>caca_put_str()</b> function.</p>

<p>This function returns the width of the printed character. If it is a fullwidth character, 2 is returned. Otherwise, 1 is returned.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.
<br/>
<i>x</i> X coordinate.
<br/>
<i>y</i> Y coordinate.
<br/>
<i>ch</i> The character to print.</p>
<p><b>Returns</b></p>
<p>The width of the printed character: 2 for a fullwidth character, 1 otherwise.</p>
<p>References <b>caca_add_dirty_rect()</b>, <b>CACA_MAGIC_FULLWIDTH</b>, and <b>caca_utf32_is_fullwidth()</b>.</p>
<p>Referenced by <b>caca_conio_cgets()</b>, <b>caca_conio_cputs()</b>, <b>caca_conio_putch()</b>, <b>caca_dither_bitmap()</b>, <b>caca_fill_box()</b>, <b>caca_fill_triangle()</b>, <b>caca_flush_figlet()</b>, <b>caca_put_figchar()</b>, and <b>caca_put_str()</b>.</p> <h3>__extern uint32_t caca_get_char (<b>caca_canvas_t</b> const * cv, int x, int y)</h3>
<p>Get the ASCII or Unicode value of the character at the given coordinates. If the value is less or equal to 127 (0x7f), the character can be printed as ASCII. Otherise, it must be handled as a UTF-32 value.</p>

<p>If the coordinates are outside the canvas boundaries, a space (0x20) is returned.</p>

<p>A special exception is when CACA_MAGIC_FULLWIDTH is returned. This value is guaranteed not to be a valid Unicode character, and indicates that the character at the left of the requested one is a fullwidth character.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.
<br/>
<i>x</i> X coordinate.
<br/>
<i>y</i> Y coordinate.</p>
<p><b>Returns</b></p>
<p>The Unicode character at the given coordinates.</p>
<p>Referenced by <b>caca_flush_figlet()</b>, and <b>caca_put_figchar()</b>.</p> <h3>__extern int caca_put_str (<b>caca_canvas_t</b> * cv, int x, int y, char const * s)</h3>
<p>Print an UTF-8 string at the given coordinates, using the default foreground and background values. The coordinates may be outside the canvas boundaries (eg. a negative Y coordinate) and the string will be cropped accordingly if it is too long.</p>

<p>See <b>caca_put_char()</b> for more information on how fullwidth characters are handled when overwriting each other or at the canvas' boundaries.</p>

<p>This function returns the number of cells printed by the string. It is not the number of characters printed, because fullwidth characters account for two cells.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.
<br/>
<i>x</i> X coordinate.
<br/>
<i>y</i> Y coordinate.
<br/>
<i>s</i> The string to print.</p>
<p><b>Returns</b></p>
<p>The number of cells printed.</p>
<p>References <b>caca_put_char()</b>, <b>caca_utf32_is_fullwidth()</b>, and <b>caca_utf8_to_utf32()</b>.</p>
<p>Referenced by <b>caca_vprintf()</b>.</p> <h3>__extern int caca_printf (<b>caca_canvas_t</b> * cv, int x, int y, char const * format, ...)</h3>
<p>Format a string at the given coordinates, using the default foreground and background values. The coordinates may be outside the canvas boundaries (eg. a negative Y coordinate) and the string will be cropped accordingly if it is too long. The syntax of the format string is the same as for the C printf() function.</p>

<p>This function returns the number of cells printed by the string. It is not the number of characters printed, because fullwidth characters account for two cells.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.
<br/>
<i>x</i> X coordinate.
<br/>
<i>y</i> Y coordinate.
<br/>
<i>format</i> The format string to print.
<br/>
<i>...</i> Arguments to the format string.</p>
<p><b>Returns</b></p>
<p>The number of cells printed.</p>
<p>References <b>caca_vprintf()</b>.</p> <h3>__extern int caca_vprintf (<b>caca_canvas_t</b> * cv, int x, int y, char const * format, va_list args)</h3>
<p>Format a string at the given coordinates, using the default foreground and background values. The coordinates may be outside the canvas boundaries (eg. a negative X coordinate) and the string will be cropped accordingly if it is too long. The syntax of the format string is the same as for the C vprintf() function.</p>

<p>This function returns the number of cells printed by the string. It is not the number of characters printed, because fullwidth characters account for two cells.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.
<br/>
<i>x</i> X coordinate.
<br/>
<i>y</i> Y coordinate.
<br/>
<i>format</i> The format string to print.
<br/>
<i>args</i> A va_list containting the arguments to the format string.</p>
<p><b>Returns</b></p>
<p>The number of cells printed.</p>
<p>References <b>caca_put_str()</b>.</p>
<p>Referenced by <b>caca_conio_cprintf()</b>, <b>caca_conio_printf()</b>, and <b>caca_printf()</b>.</p> <h3>__extern int caca_clear_canvas (<b>caca_canvas_t</b> * cv)</h3>
<p>Clear the canvas using the current foreground and background colours.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> The canvas to clear.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>References <b>caca_add_dirty_rect()</b>.</p>
<p>Referenced by <b>caca_conio_clrscr()</b>.</p> <h3>__extern int caca_set_canvas_handle (<b>caca_canvas_t</b> * cv, int x, int y)</h3>
<p>Set the canvas' handle. Blitting functions will use the handle value to put the canvas at the proper coordinates.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.
<br/>
<i>x</i> X handle coordinate.
<br/>
<i>y</i> Y handle coordinate.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>Referenced by <b>caca_put_figchar()</b>.</p> <h3>__extern int caca_get_canvas_handle_x (<b>caca_canvas_t</b> const * cv)</h3>
<p>Retrieve the X coordinate of the canvas' handle.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.</p>
<p><b>Returns</b></p>
<p>The canvas' handle's X coordinate.</p> <h3>__extern int caca_get_canvas_handle_y (<b>caca_canvas_t</b> const * cv)</h3>
<p>Retrieve the Y coordinate of the canvas' handle.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.</p>
<p><b>Returns</b></p>
<p>The canvas' handle's Y coordinate.</p> <h3>__extern int caca_blit (<b>caca_canvas_t</b> * dst, int x, int y, <b>caca_canvas_t</b> const * src, <b>caca_canvas_t</b> const * mask)</h3>
<p>Blit a canvas onto another one at the given coordinates. An optional mask canvas can be used.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL A mask was specified but the mask size and source canvas size do not match.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>dst</i> The destination canvas.
<br/>
<i>x</i> X coordinate.
<br/>
<i>y</i> Y coordinate.
<br/>
<i>src</i> The source canvas.
<br/>
<i>mask</i> The mask canvas.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>References <b>caca_add_dirty_rect()</b>, and <b>CACA_MAGIC_FULLWIDTH</b>.</p>
<p>Referenced by <b>caca_conio_movetext()</b>, <b>caca_export_area_to_memory()</b>, <b>caca_import_area_from_file()</b>, <b>caca_import_area_from_memory()</b>, <b>caca_put_figchar()</b>, and <b>caca_set_canvas_boundaries()</b>.</p> <h3>__extern int caca_set_canvas_boundaries (<b>caca_canvas_t</b> * cv, int x, int y, int w, int h)</h3>
<p>Set new boundaries for a canvas. This function can be used to crop a canvas, to expand it or for combinations of both actions. All frames are affected by this function.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>EINVAL Specified width or height is invalid.</li> <li>EBUSY The canvas is in use by a display driver and cannot be resized.</li> <li>ENOMEM Not enough memory for the requested canvas size. If this happens, the canvas handle becomes invalid and should not be used.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>cv</i> The canvas to crop.
<br/>
<i>x</i> X coordinate of the top-left corner.
<br/>
<i>y</i> Y coordinate of the top-left corner.
<br/>
<i>w</i> The width of the cropped area.
<br/>
<i>h</i> The height of the cropped area.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>References <b>caca_add_dirty_rect()</b>, <b>caca_blit()</b>, <b>caca_create_canvas()</b>, <b>caca_create_frame()</b>, <b>caca_get_frame_count()</b>, and <b>caca_set_frame()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
