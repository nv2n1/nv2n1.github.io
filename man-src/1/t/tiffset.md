---

title: "tiffset(1)"
name: "tiffset"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tiffset/"
description: "tiffset – set or unset a field in a TIFF header"
---

<p>tiffset – set or unset a field in a TIFF header</p> <h2>SYNOPSIS</h2>
<pre><code>tiffset [ options ] filename.tif</code></pre><h2>DESCRIPTION</h2>
<p><b>tiffset</b> sets the value of a TIFF header to a specified value or removes an existing setting.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-d dirnumber</b></dt> 
<dd>Change the current directory (starting at 0).</dd>
</dl><dl> 
<dt><b>-s tagnumber [ count ] value …</b></dt> 
<dd>Set the value of the named tag to the value or values specified.</dd>
</dl><dl> 
<dt><b>-sd diroffset</b></dt> 
<dd>Change the current directory by offset.</dd>
</dl><dl> 
<dt><b>-sf tagnumber filename</b></dt> 
<dd>Set the value of the tag to the contents of filename. This option is supported for ASCII tags only.</dd>
</dl><dl> 
<dt><b>-u tagnumber</b></dt> 
<dd>Unset the tag.</dd>
</dl><h2>EXAMPLES</h2>
<p>The following example sets the image description tag (270) of <b>a.tif</b> to the contents of the file <b>descrip</b>:</p> 
<pre>tiffset -sf 270 descrip a.tif
</pre>
<p>The following example sets the artist tag (315) of <b>a.tif</b> to the string <b>Anonymous</b>:</p> 
<pre>tiffset -s 315 Anonymous a.tif
</pre>
<p>This example sets the resolution of the file <b>a.tif</b> to 300 dpi:</p> 
<pre>tiffset -s 296 2 a.tif
tiffset -s 282 300.0 a.tif
tiffset -s 283 300.0 a.tif
</pre>
<p>Set the photometric interpretation of the third page of <b>a.tif</b> to min-is-black (ie. inverts it):</p> 
<pre>tiffset -d 2 -s 262 1 a.tif
</pre>
<h2>SEE ALSO</h2>
<p>tiffdump (1), tiffinfo (1), tiffcp (1), libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
