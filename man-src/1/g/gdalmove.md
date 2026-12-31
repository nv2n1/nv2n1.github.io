---

title: "gdalmove(1)"
name: "gdalmove"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdalmove/"
description: "gdalmove – Transform georeferencing of raster file in place."
---

<p>gdalmove – Transform georeferencing of raster file in place.</p> <h2>SYNOPSIS</h2>
<pre><code>gdalmove [--help] [--help-general]
            [-s_srs &lt;srs_defn&gt;] -t_srs &lt;srs_defn&gt;
            [-et &lt;max_pixel_err&gt;] &lt;target_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdalmove</b> script transforms the bounds of a raster file from one coordinate system to another, and then updates the coordinate system and geotransform of the file. This is done without altering pixel values at all. It is loosely similar to using gdalwarp to transform an image but avoiding the resampling step in order to avoid image damage. It is generally only suitable for transformations that are effectively linear in the area of the file.</p>
<p>If no error threshold value (<i>-et</i>) is provided then the file is not actually updated, but the errors that would be incurred are reported. If <i>-et</i> is provided then the file is only modify if the apparent error being introduced is less than the indicate threshold (in pixels).</p>
<p>Currently the transformed geotransform is computed based on the transformation of the top left, top right, and bottom left corners. A reduced overall error could be produced using a least squares fit of at least all four corner points.</p>
<p><b>NOTE:</b></p> <p>gdalmove is a Python utility, and is only available if GDAL Python bindings are available.</p><dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-s_srs &lt;srs_defn&gt;</b></dt> 
<dd>Override the coordinate system of the file with the indicated coordinate system definition. Optional. If not provided the source coordinate system is read from the source file.</dd>
</dl><dl> 
<dt><b>-t_srs &lt;srs_defn&gt;</b></dt> 
<dd>Defines the target coordinate system. This coordinate system will be written to the file after an update.</dd>
</dl><dl> 
<dt><b>-et &lt;max_pixel_err&gt;</b></dt> 
<dd>The error threshold (in pixels) beyond which the file will not be updated. If not provided no update will be applied to the file, but errors will be reported.</dd>
</dl><p>&lt;target_file&gt;</p> <p>The file to be operated on. To update this must be a file format that supports in place updates of the geotransform and SRS.</p><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
