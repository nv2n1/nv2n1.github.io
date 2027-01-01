---
title: "caca_get_font_blocks(3)"
name: "caca_get_font_blocks"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_get_font_blocks/"
description: "caca_font – libcaca bitmap font handling"
---

<p>caca_font – libcaca bitmap font handling</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>libcaca FIGfont handling</p><h3>Functions</h3><pre><code>__extern caca_font_t * caca_load_font (void const *, size_t)
Load a font from memory for future use. __extern char const *const * caca_get_font_list (void)
Get available builtin fonts. __extern int caca_get_font_width (caca_font_t const *)
Get a font's standard glyph width. __extern int caca_get_font_height (caca_font_t const *)
Get a font's standard glyph height. __extern uint32_t const * caca_get_font_blocks (caca_font_t const *)
Get a font's list of supported glyphs. __extern int caca_render_canvas (caca_canvas_t const *, caca_font_t const *, void *, int, int, int)
Render the canvas onto an image buffer. __extern int caca_free_font (caca_font_t *)
Free a font structure.</code></pre><h2>Detailed Description</h2>
<p>These functions provide bitmap font handling routines and high quality canvas to bitmap rendering.</p> <h2>Function Documentation</h2> <h3>__extern <b>caca_font_t</b> * caca_load_font (void const * data, size_t size)</h3>
<p>This function loads a font and returns a handle to its internal structure. The handle can then be used with <b>caca_render_canvas()</b> for bitmap output.</p>

<p>Internal fonts can also be loaded: if size is set to 0, data must be a string containing the internal font name.</p>

<p>If size is non-zero, the size bytes of memory at address data are loaded as a font. This memory are must not be freed by the calling program until the font handle has been freed with <b>caca_free_font()</b>.</p>

<p>If an error occurs, NULL is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>ENOENT Requested built-in font does not exist.</li> <li>EINVAL Invalid font data in memory area.</li> <li>ENOMEM Not enough memory to allocate font structure.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>data</i> The memory area containing the font or its name.
<br/>
<i>size</i> The size of the memory area, or 0 if the font name is given.</p>
<p><b>Returns</b></p>
<p>A font handle or NULL in case of error.</p>
<p>References <b>caca_load_font()</b>, and <b>caca_load_font()</b>.</p>
<p>Referenced by <b>caca_load_font()</b>.</p> <h3>__extern char const *const * caca_get_font_list (void )</h3>
<p>Return a list of available builtin fonts. The list is a NULL-terminated array of strings.</p>

<p>This function never fails.</p>

<p><b>Returns</b></p>
<p>An array of strings.</p> <h3>__extern int caca_get_font_width (<b>caca_font_t</b> const * f)</h3>
<p>Return the standard value for the current font's glyphs. Most glyphs in the font will have this width, except fullwidth characters.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>f</i> The font, as returned by <b>caca_load_font()</b></p>
<p><b>Returns</b></p>
<p>The standard glyph width.</p> <h3>__extern int caca_get_font_height (<b>caca_font_t</b> const * f)</h3>
<p>Returns the standard value for the current font's glyphs. Most glyphs in the font will have this height.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>f</i> The font, as returned by <b>caca_load_font()</b></p>
<p><b>Returns</b></p>
<p>The standard glyph height.</p> <h3>__extern uint32_t const * caca_get_font_blocks (<b>caca_font_t</b> const * f)</h3>
<p>This function returns the list of Unicode blocks supported by the given font. The list is a zero-terminated list of indices. Here is an example:</p>

<pre>{
   0x0000, 0x0080,   // Basic latin: A, B, C, a, b, c
   0x0080, 0x0100,   // Latin-1 supplement: &quot;A, 'e, ^u
   0x0530, 0x0590,   // Armenian
   0x0000, 0x0000,   // END
};</pre>
<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>f</i> The font, as returned by <b>caca_load_font()</b></p>
<p><b>Returns</b></p>
<p>The list of Unicode blocks supported by the font.</p> <h3>__extern int caca_render_canvas (<b>caca_canvas_t</b> const * cv, <b>caca_font_t</b> const * f, void * buf, int width, int height, int pitch)</h3>
<p>This function renders the given canvas on an image buffer using a specific font. The pixel format is fixed (32-bit ARGB, 8 bits for each component).</p>

<p>The required image width can be computed using <b>caca_get_canvas_width()</b> and <b>caca_get_font_width()</b>. The required height can be computed using <b>caca_get_canvas_height()</b> and <b>caca_get_font_height()</b>.</p>

<p>Glyphs that do not fit in the image buffer are currently not rendered at all. They may be cropped instead in future versions.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Specified width, height or pitch is invalid.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cv</i> The canvas to render
<br/>
<i>f</i> The font, as returned by <b>caca_load_font()</b>
<br/>
<i>buf</i> The image buffer
<br/>
<i>width</i> The width (in pixels) of the image buffer
<br/>
<i>height</i> The height (in pixels) of the image buffer
<br/>
<i>pitch</i> The pitch (in bytes) of an image buffer line.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p>
<p>References <b>caca_attr_to_argb64()</b>.</p> <h3>__extern int caca_free_font (<b>caca_font_t</b> * f)</h3>
<p>This function frees all data allocated by <b>caca_load_font()</b>. The font structure is no longer usable by other libcaca functions. Once this function has returned, the memory area that was given to <b>caca_load_font()</b> can be freed.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>f</i> The font, as returned by <b>caca_load_font()</b></p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
