---
title: "ficalib(1)"
name: "ficalib"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ficalib/"
description: "ficalib – performing various calibration steps on the input images"
---

<p>ficalib – performing various calibration steps on the input images</p> <h2>SYNOPSIS</h2>
<pre><code>ficalib [options] [-i|--input &lt;inputs&gt;] [-o|--output &lt;outputs&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of this program is to do various calibration steps on the input images, including mosaic frame joining, generic overscan corrections, bias and (exp. time scaled) dark subtraction and flat field corrections.</p> <h2>OPTIONS</h2> <h3>General options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Gives general summary about the command line options.</dd> 
<dt><b>--long-help</b>, <b>--help-long</b></dt> 
<dd>Gives a detailed list of command line options.</dd> 
<dt><b>--wiki-help</b>, <b>--help-wiki</b>, <b>--mediawiki-help</b>, <b>--help-mediawiki</b></dt> 
<dd>Gives a detailed list of command line options in Mediawiki format.</dd> 
<dt><b>--version</b>, <b>--version-short</b>, <b>--short-version</b></dt> 
<dd>Gives some version information about the program.</dd> 
<dt><b>-i</b>, <b>--input</b> &lt;inputs&gt;</dt> 
<dd>List of input images (up to the next option).</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;outputs&gt;</dt> 
<dd>List of output images (up to the next option).</dd> 
<dt><b>-r</b>, <b>--rewrite-output-name</b> '[&lt;from&gt;|]&lt;to&gt;'</dt> 
<dd>Rewrite the output file names according to the rule specified by the argument of this switch. The &lt;to&gt; part must contain a single asterix (*) that is replaced by the original file name or, if the &lt;from&gt; part is specified and it can be matched by the filename, the appropriate part of the filename is written to the output filename. For instance, '*.fits|*.calib.fits' will replace the `fits` extension to `calib.fits` if the original filename has a fits extension, otherwise, concatenates the `calib.fits` as an extension to the filename. Note that the &lt;from&gt; and &lt;to&gt; part must be separated by a vertical bar (the character used in UNIX shells for creating pipes), therefore either this character must be escaped or put into quotation marks (according to the current shell). If the <b>-o</b>|--output list of filenames are not, but this argument is specified, the list of original output files will be the same as the list of input filenames.</dd>
</dl> <h3>Generic calibration options:</h3>
<dl> 
<dt><b>--overscan</b> &lt;overscan&gt;</dt> 
<dd>Specifications for overscan corrections (see also &quot;Overscan correction parameters&quot; below).</dd> 
<dt><b>--mosaic</b> size=(&lt;sx&gt;,&lt;sy&gt;),(&lt;mosaic section 1&gt;),...</dt> 
<dd>Mosaic image topology specfications (see also &quot;Mosaic specification parameters&quot; below).</dd> 
<dt><b>-M</b>, <b>--input-mask</b> &lt;fits&gt;</dt> 
<dd>Input mask file to co-add to output image.</dd> 
<dt><b>-B</b>, <b>--input-master-bias</b> &lt;bias&gt;</dt> 
<dd>Master bias image (if any).</dd> 
<dt><b>-D</b>, <b>--input-master-dark</b> &lt;dark&gt;</dt> 
<dd>Master dark image (if any).</dd> 
<dt><b>-F</b>, <b>--input-master-flat</b> &lt;flat&gt;</dt> 
<dd>Master flat field image (if any).</dd> 
<dt><b>-s</b>, <b>--saturation</b> &lt;level&gt;</dt> 
<dd>Saturation level.</dd> 
<dt><b>--leak-left-right</b>, <b>--leak-lower-upper</b>, <b>--leak-any</b></dt> 
<dd>Pixel/readout &quot;blooming&quot; direction.</dd> 
<dt><b>-g</b>, <b>--gain</b> &lt;gain&gt;</dt> 
<dd>Nominal gain value.</dd> 
<dt><b>--gain-order</b> &lt;order&gt;</dt> 
<dd>Spatial polynomial order to describe gain variations.</dd> 
<dt><b>--exptime-correction</b></dt> 
<dd>Do exposure time correction during dark subtraction.</dd> 
<dt><b>--no-exptime-correction</b></dt> 
<dd>Don't do any exposure time correction for darks.</dd> 
<dt><b>--no-clobber</b></dt> 
<dd>Don't overwrite existing calibrated images.</dd>
</dl> <h3>Output postprocessing and pixel depts:</h3>
<dl> 
<dt><b>--image</b> &lt;x1&gt;:&lt;y1&gt;:&lt;x2&gt;:&lt;y2&gt;</dt> 
<dd>Final image area.</dd> 
<dt><b>--trim</b></dt> 
<dd>Trim output to final image area.</dd> 
<dt><b>--no-trim</b></dt> 
<dd>Don't trim output to final image area (default).</dd> 
<dt><b>--post-scale</b> &lt;mean&gt;</dt> 
<dd>Scale output to have the specified mean value.</dd> 
<dt><b>--post-multiply</b> &lt;factor&gt;</dt> 
<dd>Multiply output image by the given factor.</dd> 
<dt><b>--data</b> &lt;spec&gt;</dt> 
<dd>Output pixel data format specification.</dd> 
<dt><b>-b</b>, <b>--bitpix</b> &lt;bitpix&gt;</dt> 
<dd>Standard FITS output bitpix value.</dd>
</dl> <h3>Overscan correction parameters:</h3>
<dl> 
<dt>area=&lt;x1&gt;:&lt;y1&gt;:&lt;x2&gt;:&lt;y2&gt;</dt> 
<dd>Overscan area.</dd> 
<dt>spline</dt> 
<dd>Use cubic splines for overscan modelling.</dd> 
<dt>polynomial</dt> 
<dd>Use polynomials for overscan modelling.</dd> 
<dt>order=&lt;order&gt;</dt> 
<dd>Order for overscan variation (zero: constant).</dd> 
<dt>iterations=&lt;n&gt;</dt> 
<dd>Number of iterations for rejecting overscan outliers.</dd> 
<dt>sigma=&lt;s&gt;</dt> 
<dd>Overscan outlier limit in units of stddev.</dd>
</dl> <h3>Other corrections:</h3>
<dl> 
<dt><b>--horizontal-stripe-removal</b></dt> 
<dd>Remove horizontal stripes.</dd>
</dl> <h3>Mosaic specification parameters:</h3>
<dl> 
<dt>size=(&lt;xsize&gt;,&lt;ysize&gt;)</dt> 
<dd>Vertical and horizontal dimensions of the final image.</dd> 
<dt>name=&lt;extension name&gt;</dt> 
<dd>FITS extenison name of the given mosaic section.</dd> 
<dt>offset=(&lt;x0&gt;,&lt;y0&gt;)</dt> 
<dd>Offset of the given mosaic section in the final image.</dd> 
<dt>image=(&lt;x1&gt;:&lt;y1&gt;:&lt;x2&gt;:&lt;y2&gt;)</dt> 
<dd>Trim area of the given mosaic section.</dd> 
<dt>overscan=(&lt;overscan&gt;)</dt> 
<dd>Overscan parameters for the given mosaic section, in the same syntax and format as used after &quot;--overscan&quot;.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;apal@szofi.net&gt;, see also https://fitsh.net/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996, 2002, 2004-2008, 2010-2016, 2018-2020; Pal, Andras &lt;apal@szofi.net&gt;</p>
