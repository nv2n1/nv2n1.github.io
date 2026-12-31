---

title: "pct2rgb(1)"
name: "pct2rgb"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pct2rgb/"
description: "pct2rgb – Convert an 8bit paletted image to 24bit RGB."
---

<p>pct2rgb – Convert an 8bit paletted image to 24bit RGB.</p> <h2>SYNOPSIS</h2>
<pre><code>pct2rgb [--help] [--help-general]
           [-of format] [-b band] [-rgba] [-pct palette_file] &lt;source_file&gt; &lt;dest_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This utility will convert a pseudo-color band on the input file into an output RGB file of the desired format.</p>
<p><b>NOTE:</b></p> <p>pct2rgb is a Python utility, and is only available if GDAL Python bindings are available.</p><dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-of &lt;format&gt;</b></dt> 
<dd>Select the output format. If not specified, the format is guessed from the extension. Use the short format name.</dd>
</dl><dl> 
<dt><b>-b &lt;band&gt;</b></dt> 
<dd>Band to convert to RGB, defaults to 1.</dd>
</dl><dl> 
<dt><b>-rgba</b></dt> 
<dd>Generate a RGBA file (instead of a RGB file by default).</dd>
</dl><dl> 
<dt><b>-pct &lt;palette_file&gt;</b></dt> 
<dd>Extract the color table from &lt;palette_file&gt; instead of getting it from &lt;source_file&gt;. Can be used to have a consistent color table for multiple files. The &lt;palette_file&gt; must be either a raster file in a GDAL supported format with a palette or a color file in a supported format (txt, qml, qlr).</dd>
</dl><dl> 
<dt><b>&lt;source_file&gt;</b></dt> 
<dd>The input file.</dd>
</dl><dl> 
<dt><b>&lt;dest_file&gt;</b></dt> 
<dd>The output RGB file that will be created.</dd>
</dl><p>The '-expand rgb|rgba' option of <i>gdal_translate</i> obsoletes that utility.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;, Silke Reimer &lt;silke@intevation.de&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
