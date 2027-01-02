---
title: "astscript-pointing-simulate(1)"
name: "astscript-pointing-simulate"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astscript-pointing-simulate/"
description: "astscript-pointing-simulate – Simulate the exposure map of a pointing pattern"
---

<p>astscript-pointing-simulate – Simulate the exposure map of a pointing pattern</p> <h2>SYNOPSIS</h2>
<pre><code>astscript-pointing-simulate positions-cat.fits --center=1.23,4.56 --width=2,2 --img=image.fits [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Given a set of dithering positions ('positions-cat.fits' in the example above), and an image ('image.fits' which can be from any part of the sky, only its distortion and orientation are important), build the exposure map of the output coadd after applying that dither (where each pixel contains the number of exposures that were used in it). The field of the final coad can be set with the '--center' and '--width' options.</p> <h3>astscript-pointing-simulate options:</h3>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>HDU name or number of the positions catalog.</dd> 
<dt><b>-i</b>, <b>--img</b>=<i>STR</i></dt> 
<dd>Name of reference image.</dd> 
<dt><b>-H</b>, <b>--imghdu</b>=<i>STR</i>/INT</dt> 
<dd>HDU name or number of the input image.</dd> 
<dt><b>-r</b>, <b>--racol</b>=<i>STR</i>/INT</dt> 
<dd>Name/number of column containing RA.</dd> 
<dt><b>-d</b>, <b>--deccol</b>=<i>STR</i>/INT</dt> 
<dd>Name/number of column containing Declination.</dd> 
<dt><b>--mksrc</b>=<i>STR</i></dt> 
<dd>Makefile (for developers when debugging).</dd>
<dd>Hooks:</dd></dl>
<dl> 
<dt><b>--hook-warp-before=</b>'COMMAND' Before warping each exposure;</dt> 
<dd>Input: ''. Output: ''.</dd> 
<dt><b>--hook-warp-after=</b>'COMMAND' After warping each exposure;</dt> 
<dd>Input: ''. Output: ''.</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-o</b>, <b>--output</b>=<i>STR</i></dt> 
<dd>Name of finally coadded image.</dd> 
<dt><b>-C</b>, <b>--center</b>=<i>FLT</i>,FLT</dt> 
<dd>Center of output stack (in RA,Dec).</dd> 
<dt><b>-w</b>, <b>--width</b>=<i>FLT</i>,FLT</dt> 
<dd>Width of output coadd (in WCS).</dd> 
<dt><b>--ctype</b>=<i>STR</i>,STR</dt> 
<dd>Projection of output (CTYPEi in WCS).</dd> 
<dt><b>--widthinpix</b></dt> 
<dd>Interpret '--width' values in pixels.</dd>
</dl>
<p><b>--coadd-operator=</b>&quot;STR&quot; Arithmetic operator to use for coadding.</p>
<dl> 
<dt><b>-t</b>, <b>--tmpdir</b>=<i>STR</i></dt> 
<dd>Directory to keep temporary files.</dd> 
<dt><b>-k</b>, <b>--keeptmp</b></dt> 
<dd>Keep temporal/auxiliar files.</dd>
<dd>Operating mode:</dd></dl>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Print this help.</dd> 
<dt><b>-N</b>, <b>--numthreads</b>=<i>INT</i></dt> 
<dd>Number of threads; maximum if not given.</dd> 
<dt><b>--cite</b></dt> 
<dd>BibTeX citation for this program.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't print any extra information in stdout.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version.</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponfing short options.</p>
<p>GNU Astronomy Utilities home page: http://www.gnu.org/software/gnuastro/</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-gnuastro@gnu.org</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023-2025 Free Software Foundation, Inc. License GPLv3+: GNU General public license version 3 or later. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<p>Written/developed by Mohammad Akhlaghi, Raul Infante-Sainz and Sepideh Eskandarlou.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>astscript-pointing-simulate</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>astscript-pointing-simulate</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info astscript-pointing-simulate</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
