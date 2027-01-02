---
title: "astscript-fits-view(1)"
name: "astscript-fits-view"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astscript-fits-view/"
description: "astscript-fits-view – View FITS images in DS9 and tables in TOPCAT"
---

<p>astscript-fits-view – View FITS images in DS9 and tables in TOPCAT</p> <h2>SYNOPSIS</h2>
<pre><code>astscript-fits-view [OPTION] FITS-file(s)</code></pre><h2>DESCRIPTION</h2>
<p>This script is part of GNU Astronomy Utilities 0.24.</p>
<p>This script will take any number of FITS inputs and will pass them to TOPCAT or SAO DS9 depending on the the first input FITS file: if it contains an image HDU, the files will be passed to SAO DS9, otherwise, to TOPCAT.</p>
<p>For more information, please run any of the following commands. In particular the first contains a very comprehensive explanation of this script's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astscript-fits-view</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl> <h3>astscript-fits-view options:</h3>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i></dt> 
<dd>Extension name or number of input data.</dd> 
<dt><b>-g</b>, <b>--globalhdu</b>=<i>STR</i></dt> 
<dd>Use this HDU for all inputs, ignore '--hdu'.</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-G</b>, <b>--ds9geometry</b>=<i>INTxINT</i> Size of DS9 window, e.g., for HD (800x1000) and</dt> 
<dd>for 4K (1800x3000). If not given, the script will attempt to find your screen resolution and find a good match, otherwise, use the default size.</dd> 
<dt><b>-e</b>, <b>--ds9extra</b>=<i>STR</i></dt> 
<dd>Extra options to pass to DS9 after default ones.</dd> 
<dt><b>-s</b>, <b>--ds9scale</b>=<i>STR</i></dt> 
<dd>Custom value to '-scale' option in DS9.</dd>
</dl>
<p><b>-c</b>, <b>--ds9center</b>=<i>FLT</i>,FLT Coordinates of center in shown DS9 window.</p>
<p><b>-r</b>, <b>--ds9region</b>=<i>STR[</i>,...] DS9 region(s) to load.</p>
<dl> 
<dt><b>-O</b>, <b>--ds9mode</b>=<i>img</i>/wcs</dt> 
<dd>Coord system to interpret '--ds9center' (img/wcs).</dd> 
<dt><b>-m</b>, <b>--ds9colorbarmulti</b></dt> 
<dd>Separate color bars for each loaded image.</dd> 
<dt><b>-k</b>, <b>--topcat4k</b></dt> 
<dd>TOPCAT UI is scaled by double (for 4K displays).</dd> 
<dt><b>-p</b>, <b>--prefix</b>=<i>STR</i></dt> 
<dd>Directory containing DS9 or TOPCAT executables.</dd>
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
<p>Written/developed by Mohammad Akhlaghi and Sepideh Eskandarlou</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>astscript-fits-view</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>astscript-fits-view</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info astscript-fits-view</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
