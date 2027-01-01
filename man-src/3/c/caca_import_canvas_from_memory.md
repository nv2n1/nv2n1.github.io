---
title: "caca_import_canvas_from_memory(3)"
name: "caca_import_canvas_from_memory"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_import_canvas_from_memory/"
description: "caca_importexport – libcaca importers/exporters from/to various"
---

<p>caca_importexport – libcaca importers/exporters from/to various</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>libcaca display functions</p><h3>Functions</h3><pre><code>__extern ssize_t caca_import_canvas_from_memory (caca_canvas_t *, void const *, size_t, char const *)
Import a memory buffer into a canvas. __extern ssize_t caca_import_canvas_from_file (caca_canvas_t *, char const *, char const *)
Import a file into a canvas. __extern ssize_t caca_import_area_from_memory (caca_canvas_t *, int, int, void const *, size_t, char const *)
Import a memory buffer into a canvas area. __extern ssize_t caca_import_area_from_file (caca_canvas_t *, int, int, char const *, char const *)
Import a file into a canvas area. __extern char const *const * caca_get_import_list (void)
Get available import formats. __extern void * caca_export_canvas_to_memory (caca_canvas_t const *, char const *, size_t *)
Export a canvas into a foreign format. __extern void * caca_export_area_to_memory (caca_canvas_t const *, int, int, int, int, char const *, size_t *)
Export a canvas portion into a foreign format. __extern char const *const * caca_get_export_list (void)
Get available export formats.</code></pre><h2>Detailed Description</h2>
<p>formats</p>

<p>These functions import various file formats into a new canvas, or export the current canvas to various text formats.</p> <h2>Function Documentation</h2> <h3>__extern ssize_t caca_import_canvas_from_memory (<b>caca_canvas_t</b> * cv, void const * data, size_t len, char const * format)</h3>
<p>Import a memory buffer into the given libcaca canvas's current frame. The current frame is resized accordingly and its contents are replaced with the imported data.</p>

<p>Valid values for format are:</p>
<ul> <li>&quot;&quot;: attempt to autodetect the file format.</li> <li>&quot;caca&quot;: import native libcaca files.</li> <li>&quot;text&quot;: import ASCII text files.</li> <li>&quot;ansi&quot;: import ANSI files.</li> <li>&quot;utf8&quot;: import UTF-8 files with ANSI colour codes.</li> <li>&quot;bin&quot;: import BIN files.</li>
</ul>
<p>The number of bytes read is returned. If the file format is valid, but not enough data was available, 0 is returned.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>ENOMEM Not enough memory to allocate canvas.</li> <li>EOVERFLOW Importing data caused a value overflow.</li> <li>EINVAL Invalid format requested.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas in which to import the file.
<br/>
<i>data</i> A memory area containing the data to be loaded into the canvas.
<br/>
<i>len</i> The size in bytes of the memory area.
<br/>
<i>format</i> A string describing the input format.</p>
<p><b>Returns</b></p>
<p>The number of bytes read, or 0 if there was not enough data, or -1 if an error occurred.</p>
<p>Referenced by <b>caca_import_area_from_memory()</b>, and <b>caca_import_canvas_from_file()</b>.</p> <h3>__extern ssize_t caca_import_canvas_from_file (<b>caca_canvas_t</b> * cv, char const * filename, char const * format)</h3>
<p>Import a file into the given libcaca canvas's current frame. The current frame is resized accordingly and its contents are replaced with the imported data.</p>

<p>Valid values for format are:</p>
<ul> <li>&quot;&quot;: attempt to autodetect the file format.</li> <li>&quot;caca&quot;: import native libcaca files.</li> <li>&quot;text&quot;: import ASCII text files.</li> <li>&quot;ansi&quot;: import ANSI files.</li> <li>&quot;utf8&quot;: import UTF-8 files with ANSI colour codes.</li> <li>&quot;bin&quot;: import BIN files.</li>
</ul>
<p>The number of bytes read is returned. If the file format is valid, but not enough data was available, 0 is returned.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>ENOSYS File access is not implemented on this system.</li> <li>ENOMEM Not enough memory to allocate canvas.</li> <li>EINVAL Invalid format requested. caca_import_file() may also fail and set <b>errno</b> for any of the errors specified for the routine fopen().</li>
</ul>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas in which to import the file.
<br/>
<i>filename</i> The name of the file to load.
<br/>
<i>format</i> A string describing the input format.</p>
<p><b>Returns</b></p>
<p>The number of bytes read, or 0 if there was not enough data, or -1 if an error occurred.</p>
<p>References <b>caca_file_close()</b>, <b>caca_file_eof()</b>, <b>caca_file_open()</b>, <b>caca_file_read()</b>, and <b>caca_import_canvas_from_memory()</b>.</p>
<p>Referenced by <b>caca_import_area_from_file()</b>.</p> <h3>__extern ssize_t caca_import_area_from_memory (<b>caca_canvas_t</b> * cv, int x, int y, void const * data, size_t len, char const * format)</h3>
<p>Import a memory buffer into the given libcaca canvas's current frame, at the specified position. For more information, see <b>caca_import_canvas_from_memory()</b>.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>EINVAL Unsupported format requested or invalid coordinates.</li> <li>ENOMEM Not enough memory to allocate canvas.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas in which to import the file.
<br/>
<i>x</i> The leftmost coordinate of the area to import to.
<br/>
<i>y</i> The topmost coordinate of the area to import to.
<br/>
<i>data</i> A memory area containing the data to be loaded into the canvas.
<br/>
<i>len</i> The size in bytes of the memory area.
<br/>
<i>format</i> A string describing the input format.</p>
<p><b>Returns</b></p>
<p>The number of bytes read, or 0 if there was not enough data, or -1 if an error occurred.</p>
<p>References <b>caca_blit()</b>, <b>caca_create_canvas()</b>, <b>caca_free_canvas()</b>, and <b>caca_import_canvas_from_memory()</b>.</p> <h3>__extern ssize_t caca_import_area_from_file (<b>caca_canvas_t</b> * cv, int x, int y, char const * filename, char const * format)</h3>
<p>Import a file into the given libcaca canvas's current frame, at the specified position. For more information, see <b>caca_import_canvas_from_file()</b>.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>ENOSYS File access is not implemented on this system.</li> <li>ENOMEM Not enough memory to allocate canvas.</li> <li>EINVAL Unsupported format requested or invalid coordinates. caca_import_file() may also fail and set <b>errno</b> for any of the errors specified for the routine fopen().</li>
</ul>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas in which to import the file.
<br/>
<i>x</i> The leftmost coordinate of the area to import to.
<br/>
<i>y</i> The topmost coordinate of the area to import to.
<br/>
<i>filename</i> The name of the file to load.
<br/>
<i>format</i> A string describing the input format.</p>
<p><b>Returns</b></p>
<p>The number of bytes read, or 0 if there was not enough data, or -1 if an error occurred.</p>
<p>References <b>caca_blit()</b>, <b>caca_create_canvas()</b>, <b>caca_free_canvas()</b>, and <b>caca_import_canvas_from_file()</b>.</p> <h3>__extern char const *const * caca_get_import_list (void )</h3>
<p>Return a list of available import formats. The list is a NULL-terminated array of strings, interleaving a string containing the internal value for the import format, to be used with caca_import_canvas(), and a string containing the natural language description for that import format.</p>

<p>This function never fails.</p>

<p><b>Returns</b></p>
<p>An array of strings.</p> <h3>__extern void * caca_export_canvas_to_memory (<b>caca_canvas_t</b> const * cv, char const * format, size_t * bytes)</h3>
<p>This function exports a libcaca canvas into various foreign formats such as ANSI art, HTML, IRC colours, etc. The returned pointer should be passed to free() to release the allocated storage when it is no longer needed.</p>

<p>Valid values for format are:</p>
<ul> <li>&quot;caca&quot;: export native libcaca files.</li> <li>&quot;ansi&quot;: export ANSI art (CP437 charset with ANSI colour codes).</li> <li>&quot;html&quot;: export an HTML page with CSS information.</li> <li>&quot;html3&quot;: export an HTML table that should be compatible with most navigators, including textmode ones.</li> <li>&quot;irc&quot;: export UTF-8 text with mIRC colour codes.</li> <li>&quot;ps&quot;: export a PostScript document.</li> <li>&quot;svg&quot;: export an SVG vector image.</li> <li>&quot;tga&quot;: export a TGA image.</li> <li>&quot;troff&quot;: export a troff source.</li>
</ul>
<p>If an error occurs, NULL is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>EINVAL Unsupported format requested.</li> <li>ENOMEM Not enough memory to allocate output buffer.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas
<br/>
<i>format</i> A string describing the requested output format.
<br/>
<i>bytes</i> A pointer to a size_t where the number of allocated bytes will be written.</p>
<p><b>Returns</b></p>
<p>A pointer to the exported memory area, or NULL in case of error.</p>
<p>Referenced by <b>caca_export_area_to_memory()</b>.</p> <h3>__extern void * caca_export_area_to_memory (<b>caca_canvas_t</b> const * cv, int x, int y, int w, int h, char const * format, size_t * bytes)</h3>
<p>This function exports a portion of a <i>libcaca</i> canvas into various formats. For more information, see <b>caca_export_canvas_to_memory()</b>.</p>

<p>If an error occurs, NULL is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>EINVAL Unsupported format requested or invalid coordinates.</li> <li>ENOMEM Not enough memory to allocate output buffer.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>cv</i> A libcaca canvas
<br/>
<i>x</i> The leftmost coordinate of the area to export.
<br/>
<i>y</i> The topmost coordinate of the area to export.
<br/>
<i>w</i> The width of the area to export.
<br/>
<i>h</i> The height of the area to export.
<br/>
<i>format</i> A string describing the requested output format.
<br/>
<i>bytes</i> A pointer to a size_t where the number of allocated bytes will be written.</p>
<p><b>Returns</b></p>
<p>A pointer to the exported memory area, or NULL in case of error.</p>
<p>References <b>caca_blit()</b>, <b>caca_create_canvas()</b>, <b>caca_export_canvas_to_memory()</b>, and <b>caca_free_canvas()</b>.</p> <h3>__extern char const *const * caca_get_export_list (void )</h3>
<p>Return a list of available export formats. The list is a NULL-terminated array of strings, interleaving a string containing the internal value for the export format, to be used with caca_export_memory(), and a string containing the natural language description for that export format.</p>

<p>This function never fails.</p>

<p><b>Returns</b></p>
<p>An array of strings.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
