---
title: "astscript-radial-profile(1)"
name: "astscript-radial-profile"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astscript-radial-profile/"
description: "astscript-radial-profile – Create a radial profile of an object in an image"
---

<p>astscript-radial-profile – Create a radial profile of an object in an image</p> <h2>SYNOPSIS</h2>
<pre><code>astscript-radial-profile [OPTION] FITS-files</code></pre><h2>DESCRIPTION</h2>
<p>This script is part of GNU Astronomy Utilities 0.24.</p>
<p>This script will consider the input image for constructing the radial profile around a given center with elliptical apertures.</p>
<p>For more information, please run any of the following commands. In particular the first contains a very comprehensive explanation of this script's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astscript-radial-profile</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl> <h3>astscript-radial-profile options:</h3>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i></dt> 
<dd>HDU/extension of all input FITS files.</dd> 
<dt><b>-O</b>, <b>--mode</b>=<i>STR</i></dt> 
<dd>Coordinate mode: img or wcs.</dd> 
<dt><b>-c</b>, <b>--center</b>=<i>FLT</i>,FLT</dt> 
<dd>Coordinate of the center along 2 axes.</dd> 
<dt><b>-R</b>, <b>--rmax</b>=<i>FLT</i></dt> 
<dd>Maximum radius for the radial profile (in pixels).</dd> 
<dt><b>-Q</b>, <b>--axis-ratio</b>=<i>FLT</i></dt> 
<dd>Axis ratio for ellipse profiles (A/B).</dd> 
<dt><b>-a</b>, <b>--azimuth</b>=<i>FLT</i>,FLT</dt> 
<dd>Azimuthal range(s) (from the major axis).</dd>
</dl>
<p><b>-p</b>, <b>--position-angle</b>=<i>FLT</i> Position angle for ellipse profiles.</p>
<dl> 
<dt><b>-g</b>, <b>--polar</b></dt> 
<dd>Polar plot (azimuth angle vs. radius).</dd> 
<dt><b>-s</b>, <b>--sigmaclip</b>=<i>FLT</i>,FLT</dt> 
<dd>Sigma-clip multiple and tolerance.</dd> 
<dt><b>-z</b>, <b>--zeropoint</b>=<i>FLT</i></dt> 
<dd>Zeropoint magnitude of input dataset.</dd> 
<dt><b>-Z</b>, <b>--zeroisnotblank</b></dt> 
<dd>0.0 in float or double images are not blank.</dd> 
<dt><b>-i</b>, <b>--instd</b>=<i>FLT</i>/STR</dt> 
<dd>Sky standard deviation per pixel, as a single number or as the filename (given to MakeCatalog).</dd> 
<dt><b>-d</b>, <b>--stdhdu</b>=<i>STR</i></dt> 
<dd>HDU/extension of the sky standard deviation image.</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-o</b>, <b>--output</b></dt> 
<dd>Output table with the radial profile.</dd> 
<dt><b>-t</b>, <b>--tmpdir</b></dt> 
<dd>Directory to keep temporary files.</dd> 
<dt><b>-k</b>, <b>--keeptmp</b></dt> 
<dd>Keep temporal/auxiliar files.</dd> 
<dt><b>-m</b>, <b>--measure</b>=<i>STR</i></dt> 
<dd>Measurement operator (mean, sigclip-mean, etc.).</dd> 
<dt><b>-P</b>, <b>--precision</b>=<i>INT</i></dt> 
<dd>Number of digits after decimal point for radius.</dd> 
<dt><b>-v</b>, <b>--oversample</b>=<i>INT</i></dt> 
<dd>Oversample for higher resolution radial profile.</dd> 
<dt><b>-u</b>, <b>--undersample</b>=<i>INT</i></dt> 
<dd>Undersample for lower resolution radial profile.</dd>
<dd>Operating mode:</dd></dl>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Print this help list.</dd> 
<dt><b>--cite</b></dt> 
<dd>BibTeX citation for this program.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't print any extra information in stdout.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version.</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p>
<p>GNU Astronomy Utilities home page: http://www.gnu.org/software/gnuastro/</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-gnuastro@gnu.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2025 Free Software Foundation, Inc. License GPLv3+: GNU General public license version 3 or later. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<p>Written/developed by Raul Infante-Sainz</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>astscript-radial-profile</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>astscript-radial-profile</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info astscript-radial-profile</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
