---
title: "astscript-psf-unite(1)"
name: "astscript-psf-unite"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astscript-psf-unite/"
description: "astscript-psf-unite – Unite the outer and inner regions of the PSF"
---

<p>astscript-psf-unite – Unite the outer and inner regions of the PSF</p> <h2>SYNOPSIS</h2>
<pre><code>astscript-psf-unite [OPTION] FITS-files</code></pre><h2>DESCRIPTION</h2>
<p>This script is part of GNU Astronomy Utilities 0.24.</p>
<p>This script will consider two different PSF images to join them into a single one. It is intendeed to generate a single PSF by combining different PSF regions (inner and outer).</p>
<p>For more information, please run any of the following commands. In particular the first contains a very comprehensive explanation of this script's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astscript-psf-unite</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl> <h3>astscript-psf-unite options:</h3>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i></dt> 
<dd>HDU/extension of all input FITS files.</dd> 
<dt><b>-i</b>, <b>--inner</b>=<i>STR</i></dt> 
<dd>Inner PSF FITS image.</dd> 
<dt><b>-I</b>, <b>--innerhdu</b>=<i>STR</i></dt> 
<dd>HDU/extension of the inner PSF image.</dd> 
<dt><b>-r</b>, <b>--radius</b>=<i>FLT</i></dt> 
<dd>Radius at which the junction is done (in pixels).</dd> 
<dt><b>-s</b>, <b>--scale</b>=<i>FLT</i></dt> 
<dd>Factor by which the inner PSF is multiplied.</dd> 
<dt><b>-Q</b>, <b>--axis-ratio</b>=<i>FLT</i></dt> 
<dd>Axis ratio for ellipse maskprofile (A/B).</dd>
</dl>
<p><b>-p</b>, <b>--position-angle</b>=<i>FLT</i> Position angle for ellipse mask profile.</p>
<dl> 
 
<dd>Output:</dd>
</dl>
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
<p>The full documentation for <b>astscript-psf-unite</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>astscript-psf-unite</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info astscript-psf-unite</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
