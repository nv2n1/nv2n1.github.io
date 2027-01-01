---
title: "caca_get_dither_antialias_list(3)"
name: "caca_get_dither_antialias_list"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_get_dither_antialias_list/"
description: "caca_dither – libcaca bitmap dithering"
---

<p>caca_dither – libcaca bitmap dithering</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>libcaca character font handling</p><h3>Functions</h3><pre><code>__extern caca_dither_t * caca_create_dither (int, int, int, int, uint32_t, uint32_t, uint32_t, uint32_t)
Create an internal dither object. __extern int caca_set_dither_palette (caca_dither_t *, uint32_t r[], uint32_t g[], uint32_t b[], uint32_t a[])
Set the palette of an 8bpp dither object. __extern int caca_set_dither_brightness (caca_dither_t *, float)
Set the brightness of a dither object. __extern float caca_get_dither_brightness (caca_dither_t const *)
Get the brightness of a dither object. __extern int caca_set_dither_gamma (caca_dither_t *, float)
Set the gamma of a dither object. __extern float caca_get_dither_gamma (caca_dither_t const *)
Get the gamma of a dither object. __extern int caca_set_dither_contrast (caca_dither_t *, float)
Set the contrast of a dither object. __extern float caca_get_dither_contrast (caca_dither_t const *)
Get the contrast of a dither object. __extern int caca_set_dither_antialias (caca_dither_t *, char const *)
Set dither antialiasing. __extern char const *const * caca_get_dither_antialias_list (caca_dither_t const *)
Get available antialiasing methods. __extern char const * caca_get_dither_antialias (caca_dither_t const *)
Get current antialiasing method. __extern int caca_set_dither_color (caca_dither_t *, char const *)
Choose colours used for dithering. __extern char const *const * caca_get_dither_color_list (caca_dither_t const *)
Get available colour modes. __extern char const * caca_get_dither_color (caca_dither_t const *)
Get current colour mode. __extern int caca_set_dither_charset (caca_dither_t *, char const *)
Choose characters used for dithering. __extern char const *const * caca_get_dither_charset_list (caca_dither_t const *)
Get available dither character sets. __extern char const * caca_get_dither_charset (caca_dither_t const *)
Get current character set. __extern int caca_set_dither_algorithm (caca_dither_t *, char const *)
Set dithering algorithm. __extern char const *const * caca_get_dither_algorithm_list (caca_dither_t const *)
Get dithering algorithms. __extern char const * caca_get_dither_algorithm (caca_dither_t const *)
Get current dithering algorithm. __extern int caca_dither_bitmap (caca_canvas_t *, int, int, int, int, caca_dither_t const *, void const *)
Dither a bitmap on the canvas. __extern int caca_free_dither (caca_dither_t *)
Free the memory associated with a dither.</code></pre><h2>Detailed Description</h2>
<p>These functions provide high level routines for dither allocation and rendering.</p> <h2>Function Documentation</h2> <h3>__extern <b>caca_dither_t</b> * caca_create_dither (int bpp, int w, int h, int pitch, uint32_t rmask, uint32_t gmask, uint32_t bmask, uint32_t amask)</h3>
<p>Create a dither structure from its coordinates (depth, width, height and pitch) and pixel mask values. If the depth is 8 bits per pixel, the mask values are ignored and the colour palette should be set using the <b>caca_set_dither_palette()</b> function. For depths greater than 8 bits per pixel, a zero alpha mask causes the alpha values to be ignored.</p>

<p>If an error occurs, NULL is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>EINVAL Requested width, height, pitch or bits per pixel value was invalid.</li> <li>ENOMEM Not enough memory to allocate dither structure.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>bpp</i> Bitmap depth in bits per pixel.
<br/>
<i>w</i> Bitmap width in pixels.
<br/>
<i>h</i> Bitmap height in pixels.
<br/>
<i>pitch</i> Bitmap pitch in bytes.
<br/>
<i>rmask</i> Bitmask for red values.
<br/>
<i>gmask</i> Bitmask for green values.
<br/>
<i>bmask</i> Bitmask for blue values.
<br/>
<i>amask</i> Bitmask for alpha values.</p>
<p><b>Returns</b></p>
<p>Dither object upon success, NULL if an error occurred.</p> <h3>__extern int caca_set_dither_palette (<b>caca_dither_t</b> * d, uint32_t red[], uint32_t green[], uint32_t blue[], uint32_t alpha[])</h3>
<p>Set the palette of an 8 bits per pixel bitmap. Values should be between 0 and 4095 (0xfff).</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Dither bits per pixel value is not 8, or one of the pixel values was outside the range 0 - 4095.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>d</i> Dither object.
<br/>
<i>red</i> Array of 256 red values.
<br/>
<i>green</i> Array of 256 green values.
<br/>
<i>blue</i> Array of 256 blue values.
<br/>
<i>alpha</i> Array of 256 alpha values.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p> <h3>__extern int caca_set_dither_brightness (<b>caca_dither_t</b> * d, float brightness)</h3>
<p>Set the brightness of dither.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Brightness value was out of range.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>d</i> Dither object.
<br/>
<i>brightness</i> brightness value.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p> <h3>__extern float caca_get_dither_brightness (<b>caca_dither_t</b> const * d)</h3>
<p>Get the brightness of the given dither object.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>d</i> Dither object.</p>
<p><b>Returns</b></p>
<p>Brightness value.</p> <h3>__extern int caca_set_dither_gamma (<b>caca_dither_t</b> * d, float gamma)</h3>
<p>Set the gamma of the given dither object. A negative value causes colour inversion.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Gamma value was out of range.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>d</i> Dither object.
<br/>
<i>gamma</i> Gamma value.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p> <h3>__extern float caca_get_dither_gamma (<b>caca_dither_t</b> const * d)</h3>
<p>Get the gamma of the given dither object.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>d</i> Dither object.</p>
<p><b>Returns</b></p>
<p>Gamma value.</p> <h3>__extern int caca_set_dither_contrast (<b>caca_dither_t</b> * d, float contrast)</h3>
<p>Set the contrast of dither.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Contrast value was out of range.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>d</i> Dither object.
<br/>
<i>contrast</i> contrast value.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p> <h3>__extern float caca_get_dither_contrast (<b>caca_dither_t</b> const * d)</h3>
<p>Get the contrast of the given dither object.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>d</i> Dither object.</p>
<p><b>Returns</b></p>
<p>Contrast value.</p> <h3>__extern int caca_set_dither_antialias (<b>caca_dither_t</b> * d, char const * str)</h3>
<p>Tell the renderer whether to antialias the dither. Antialiasing smoothens the rendered image and avoids the commonly seen staircase effect.</p>
<ul> <li>&quot;none&quot;: no antialiasing.</li> <li>&quot;prefilter&quot; or &quot;default&quot;: simple prefilter antialiasing. This is the default value.</li>
</ul>
<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Invalid antialiasing mode.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>d</i> Dither object.
<br/>
<i>str</i> A string describing the antialiasing method that will be used for the dithering.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p> <h3>__extern char const *const * caca_get_dither_antialias_list (<b>caca_dither_t</b> const * d)</h3>
<p>Return a list of available antialiasing methods for a given dither. The list is a NULL-terminated array of strings, interleaving a string containing the internal value for the antialiasing method to be used with <b>caca_set_dither_antialias()</b>, and a string containing the natural language description for that antialiasing method.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>d</i> Dither object.</p>
<p><b>Returns</b></p>
<p>An array of strings.</p> <h3>__extern char const * caca_get_dither_antialias (<b>caca_dither_t</b> const * d)</h3>
<p>Return the given dither's current antialiasing method.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>d</i> Dither object.</p>
<p><b>Returns</b></p>
<p>A static string.</p> <h3>__extern int caca_set_dither_color (<b>caca_dither_t</b> * d, char const * str)</h3>
<p>Tell the renderer which colours should be used to render the bitmap. Valid values for str are:</p>
<ul> <li>&quot;mono&quot;: use light gray on a black background.</li> <li>&quot;gray&quot;: use white and two shades of gray on a black background.</li> <li>&quot;8&quot;: use the 8 ANSI colours on a black background.</li> <li>&quot;16&quot;: use the 16 ANSI colours on a black background.</li> <li>&quot;fullgray&quot;: use black, white and two shades of gray for both the characters and the background.</li> <li>&quot;full8&quot;: use the 8 ANSI colours for both the characters and the background.</li> <li>&quot;full16&quot; or &quot;default&quot;: use the 16 ANSI colours for both the characters and the background. This is the default value.</li>
</ul>
<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Invalid colour set.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>d</i> Dither object.
<br/>
<i>str</i> A string describing the colour set that will be used for the dithering.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p> <h3>__extern char const *const * caca_get_dither_color_list (<b>caca_dither_t</b> const * d)</h3>
<p>Return a list of available colour modes for a given dither. The list is a NULL-terminated array of strings, interleaving a string containing the internal value for the colour mode, to be used with <b>caca_set_dither_color()</b>, and a string containing the natural language description for that colour mode.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>d</i> Dither object.</p>
<p><b>Returns</b></p>
<p>An array of strings.</p> <h3>__extern char const * caca_get_dither_color (<b>caca_dither_t</b> const * d)</h3>
<p>Return the given dither's current colour mode.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>d</i> Dither object.</p>
<p><b>Returns</b></p>
<p>A static string.</p> <h3>__extern int caca_set_dither_charset (<b>caca_dither_t</b> * d, char const * str)</h3>
<p>Tell the renderer which characters should be used to render the dither. Valid values for str are:</p>
<ul> <li>&quot;ascii&quot; or &quot;default&quot;: use only ASCII characters. This is the default value.</li> <li>&quot;shades&quot;: use Unicode characters &quot;U+2591 LIGHT SHADE&quot;, &quot;U+2592 MEDIUM SHADE&quot; and &quot;U+2593 DARK SHADE&quot;. These characters are also present in the CP437 codepage available on DOS and VGA.</li> <li>&quot;blocks&quot;: use Unicode quarter-cell block combinations. These characters are only found in the Unicode set.</li>
</ul>
<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Invalid character set.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>d</i> Dither object.
<br/>
<i>str</i> A string describing the characters that need to be used for the dithering.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p> <h3>__extern char const *const * caca_get_dither_charset_list (<b>caca_dither_t</b> const * d)</h3>
<p>Return a list of available character sets for a given dither. The list is a NULL-terminated array of strings, interleaving a string containing the internal value for the character set, to be used with <b>caca_set_dither_charset()</b>, and a string containing the natural language description for that character set.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>d</i> Dither object.</p>
<p><b>Returns</b></p>
<p>An array of strings.</p> <h3>__extern char const * caca_get_dither_charset (<b>caca_dither_t</b> const * d)</h3>
<p>Return the given dither's current character set.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>d</i> Dither object.</p>
<p><b>Returns</b></p>
<p>A static string.</p> <h3>__extern int caca_set_dither_algorithm (<b>caca_dither_t</b> * d, char const * str)</h3>
<p>Tell the renderer which dithering algorithm should be used. Dithering is necessary because the picture being rendered has usually far more colours than the available palette. Valid values for str are:</p>
<ul> <li>&quot;none&quot;: no dithering is used, the nearest matching colour is used.</li> <li>&quot;ordered2&quot;: use a 2x2 Bayer matrix for dithering.</li> <li>&quot;ordered4&quot;: use a 4x4 Bayer matrix for dithering.</li> <li>&quot;ordered8&quot;: use a 8x8 Bayer matrix for dithering.</li> <li>&quot;random&quot;: use random dithering.</li> <li>&quot;fstein&quot;: use Floyd-Steinberg dithering. This is the default value.</li>
</ul>
<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Unknown dithering mode.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>d</i> Dither object.
<br/>
<i>str</i> A string describing the algorithm that needs to be used for the dithering.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p> <h3>__extern char const *const * caca_get_dither_algorithm_list (<b>caca_dither_t</b> const * d)</h3>
<p>Return a list of available dithering algorithms for a given dither. The list is a NULL-terminated array of strings, interleaving a string containing the internal value for the dithering algorithm, to be used with caca_set_dither_dithering(), and a string containing the natural language description for that algorithm.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>d</i> Dither object.</p>
<p><b>Returns</b></p>
<p>An array of strings.</p> <h3>__extern char const * caca_get_dither_algorithm (<b>caca_dither_t</b> const * d)</h3>
<p>Return the given dither's current dithering algorithm.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>d</i> Dither object.</p>
<p><b>Returns</b></p>
<p>A static string.</p> <h3>__extern int caca_dither_bitmap (<b>caca_canvas_t</b> * cv, int x, int y, int w, int h, <b>caca_dither_t</b> const * d, void const * pixels)</h3>
<p>Dither a bitmap at the given coordinates. The dither can be of any size and will be stretched to the text area.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>cv</i> A handle to the libcaca canvas.
<br/>
<i>x</i> X coordinate of the upper-left corner of the drawing area.
<br/>
<i>y</i> Y coordinate of the upper-left corner of the drawing area.
<br/>
<i>w</i> Width of the drawing area.
<br/>
<i>h</i> Height of the drawing area.
<br/>
<i>d</i> Dither object to be drawn.
<br/>
<i>pixels</i> Bitmap's pixels.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>References <b>CACA_BLACK</b>, <b>caca_get_attr()</b>, <b>caca_put_char()</b>, <b>caca_set_attr()</b>, and <b>caca_set_color_ansi()</b>.</p> <h3>__extern int caca_free_dither (<b>caca_dither_t</b> * d)</h3>
<p>Free the memory allocated by <b>caca_create_dither()</b>.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>d</i> Dither object.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
