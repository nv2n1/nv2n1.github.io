---
title: "astscript-psf-stamp(1)"
name: "astscript-psf-stamp"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astscript-psf-stamp/"
description: "astscript-psf-stamp – Make normalized stamp with other sources masked"
---

<p>astscript-psf-stamp – Make normalized stamp with other sources masked</p> <h2>SYNOPSIS</h2>
<pre><code>astscript-psf-stamp [OPTION] FITS-files</code></pre><h2>DESCRIPTION</h2>
<p>This script is part of GNU Astronomy Utilities 0.24.</p>
<p>This script will consider a center position to make a normalized stamp. It is intendeed to generate several stamps and combine them to obtain a PSF.</p>
<p>For more information, please run any of the following commands. In particular the first contains a very comprehensive explanation of this script's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astscript-psf-stamp</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl> <h3>astscript-psf-stamp options:</h3>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i></dt> 
<dd>HDU/extension of all input FITS files.</dd> 
<dt><b>-O</b>, <b>--mode</b>=<i>STR</i></dt> 
<dd>Coordinates mode ('wcs' or 'img').</dd> 
<dt><b>-c</b>, <b>--center</b>=<i>FLT</i>,FLT</dt> 
<dd>Center coordinates of the object.</dd>
</dl>
<p><b>-W</b>, <b>--widthinpix</b>=<i>INT</i>,INT Width of the stamp in pixels.</p>
<dl> 
<dt><b>-T</b>, <b>--snthresh</b>=<i>FLT</i></dt> 
<dd>Mask pixels below this S/N (only when '--segment' is given).</dd> 
<dt><b>-n</b>, <b>--normradii</b>=<i>INT</i>,INT Minimum and maximum radii (in pixels)</dt> 
<dd>for computing the normalization value.</dd> 
<dt><b>-S</b>, <b>--segment</b>=<i>STR</i></dt> 
<dd>Output of Segment (with OBJECTS and CLUMPS).</dd> 
<dt><b>-N</b>, <b>--normop</b>=<i>STR</i></dt> 
<dd>Operator for computing the normalization value (mean, sigclip-mean, etc.).</dd> 
<dt><b>-Q</b>, <b>--axis-ratio</b>=<i>FLT</i></dt> 
<dd>Axis ratio for ellipse maskprofile (A/B).</dd>
</dl>
<p><b>-p</b>, <b>--position-angle</b>=<i>FLT</i> Position angle for ellipse mask profile.</p>
<p><b>-s</b>, <b>--sigmaclip</b>=<i>FLT</i>,FLT Sigma-clip multiple and tolerance.</p>
<dl> 
<dt><b>-d</b>, <b>--nocentering</b></dt> 
<dd>Don't warp the center coord to central pixel.</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-o</b>, <b>--output</b></dt> 
<dd>Output table with the radial profile.</dd> 
<dt><b>-t</b>, <b>--tmpdir</b></dt> 
<dd>Directory to keep temporary files.</dd> 
<dt><b>-k</b>, <b>--keeptmp</b></dt> 
<dd>Keep temporal/auxiliar files.</dd>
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
<p>The full documentation for <b>astscript-psf-stamp</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>astscript-psf-stamp</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info astscript-psf-stamp</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
