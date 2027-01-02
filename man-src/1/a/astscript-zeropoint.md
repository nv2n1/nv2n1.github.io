---
title: "astscript-zeropoint(1)"
name: "astscript-zeropoint"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astscript-zeropoint/"
description: "astscript-zeropoint – Estimate zero point of an image"
---

<p>astscript-zeropoint – Estimate zero point of an image</p> <h2>SYNOPSIS</h2>
<pre><code>astscript-zeropoint [OPTIONS] image.fits</code></pre><h2>DESCRIPTION</h2>
<p>Calculate the Zeropoint of the image based on a reference images or catalog.</p> <h3>astscript-zeropoint options:</h3>
<dl> 
 
<dd>Input(s):</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>HDU/Extension name or number of input.</dd> 
<dt><b>-S</b>, <b>--starcat</b>=<i>STR</i></dt> 
<dd>Catalog with positions for aperture photomery.</dd> 
<dt><b>--starcathdu</b>=<i>STR</i>/INT</dt> 
<dd>HDU of table in '--starcat'.</dd> 
<dt><b>--starcatra</b>=<i>STR</i>/INT</dt> 
<dd>Column in '--starcat' that contains RA.</dd> 
<dt><b>--starcatdec</b>=<i>STR</i>/INT</dt> 
<dd>Column in '--starcat' that contains DEC.</dd> 
<dt><b>--mksrc</b>=<i>STR</i></dt> 
<dd>Makefile (for developers when debugging).</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-o</b>, <b>--output</b></dt> 
<dd>Output file name.</dd> 
<dt><b>-t</b>, <b>--tmpdir</b></dt> 
<dd>Directory to keep temporary files.</dd> 
<dt><b>-k</b>, <b>--keeptmp</b></dt> 
<dd>Keep temporal/auxiliar files.</dd> 
<dt><b>-K</b>, <b>--keepzpap</b></dt> 
<dd>Keep each aperture's zp in a different HDU.</dd>
<dd>General settings</dd></dl>
<dl> 
<dt><b>-a</b>, <b>--aperarcsec</b>=<i>FLT[</i>,FLT]</dt> 
<dd>Aperture radius (in arc-seconds) for photometry.</dd>
</dl>
<p><b>-M</b>, <b>--magnituderange</b>=<i>FLT</i>,FLT Range of the magnitude to be considered.</p>
<dl> 
 
<dd>Reference catalog mode</dd>
</dl>
<dl> 
<dt><b>-c</b>, <b>--refcat</b>=<i>STR</i></dt> 
<dd>Reference catalog file name.</dd> 
<dt><b>-C</b>, <b>--refcathdu</b>=<i>STR</i>/INT</dt> 
<dd>Reference catalog HDU name of number.</dd> 
<dt><b>-r</b>, <b>--refcatra</b>=<i>STR</i></dt> 
<dd>Reference catalog Right Ascension (R.A.) column.</dd> 
<dt><b>-d</b>, <b>--refcatdec</b>=<i>STR</i></dt> 
<dd>Reference catalog Declination (Dec) column.</dd> 
<dt><b>-m</b>, <b>--refcatmag</b>=<i>STR</i></dt> 
<dd>Reference catalog Magnitude column.</dd> 
<dt><b>-s</b>, <b>--matchradius</b>=<i>FLT</i></dt> 
<dd>Radius (in arcsec) to match with reference.</dd>
<dd>Reference image mode</dd></dl>
<dl> 
<dt><b>-R</b>, <b>--refimgs</b>=<i>STR[</i>,STR]</dt> 
<dd>Reference image name(s) with known zeropoint.</dd> 
<dt><b>-H</b>, <b>--refimgshdu</b>=<i>STR</i>/INT</dt> 
<dd>Reference image HDU name(s) or number (s).</dd> 
<dt><b>-z</b>, <b>--refimgszp</b>=<i>FLT[</i>,FLT]</dt> 
<dd>Zero point(s) of the reference image(s).</dd>
<dd>Operating mode:</dd></dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this help.</dd> 
<dt><b>--cite</b></dt> 
<dd>BibTeX citation for this program.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't print any extra information in stdout.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version.</dd> 
<dt><b>-N</b>, <b>--numthreads</b>=<i>INT</i></dt> 
<dd>Number of threads; maximum if not given.</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponfing short options.</p>
<p>GNU Astronomy Utilities home page: http://www.gnu.org/software/gnuastro/</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-gnuastro@gnu.org</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2022-2025 Free Software Foundation, Inc. License GPLv3+: GNU General public license version 3 or later. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<p>Written/developed by Sepideh Eskandarlou et al.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>astscript-zeropoint</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>astscript-zeropoint</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info astscript-zeropoint</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
