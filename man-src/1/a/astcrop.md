---
title: "astcrop(1)"
name: "astcrop"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astcrop/"
description: "Crop – crop regions of a dataset"
---

<p>Crop – crop regions of a dataset</p> <h2>SYNOPSIS</h2>
<pre><code>astcrop [OPTION...] [Crop-Identifier] ASTRdata ...</code></pre><h2>DESCRIPTION</h2>
<p>Crop is part of GNU Astronomy Utilities 0.24. Crop will create cutouts, thumbnails, postage stamps or crops of region(s) from input image(s) using image or celestial coordinates. If muliple crops are desired, a catalog must be provided. When in WCS mode, if the cut out covers more than one input image, all overlapping input images will be stitched in the output.</p>
<p>For more information, please run any of the following commands. In particular the second contains a very comprehensive explanation of Crop's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>All options and their values:</dt> 
<dd>$ astcrop <b>-P</b></dd> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astcrop</dd> 
<dt>Full section in manual/book:</dt> 
<dd>$ info Crop</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl>
<p>Crop options:</p>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>--hendwcs</b>=<i>INT</i></dt> 
<dd>Header keyword number to stop reading WCS.</dd> 
<dt><b>--hstartwcs</b>=<i>INT</i></dt> 
<dd>Header keyword number to start reading WCS.</dd> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>Extension name or number of (all) input(s).</dd> 
<dt><b>-O</b>, <b>--mode</b>=<i>STR</i></dt> 
<dd>Coordinate mode 'img' or 'wcs'.</dd> 
<dt><b>-z</b>, <b>--zeroisnotblank</b></dt> 
<dd>0.0 in float or double images are not blank.</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-a</b>, <b>--metaname</b>=<i>STR</i></dt> 
<dd>Name of output HDU (EXTNAME keyword in FITS).</dd> 
<dt><b>-A</b>, <b>--append</b></dt> 
<dd>If output exists, append crop to existing HDUs.</dd> 
<dt><b>-b</b>, <b>--noblank</b></dt> 
<dd>Remove parts of the crop box out of input image.</dd> 
<dt><b>-D</b>, <b>--dontdelete</b></dt> 
<dd>Don't delete output if it exists.</dd> 
<dt><b>-K</b>, <b>--keepinputdir</b></dt> 
<dd>Keep input directory for automatic output.</dd> 
<dt><b>--outfitsnocommit</b></dt> 
<dd>No Git commit in 0-th HDU of output FITS.</dd> 
<dt><b>--outfitsnoconfig</b></dt> 
<dd>No metadata in 0-th HDU of output FITS.</dd> 
<dt><b>--outfitsnodate</b></dt> 
<dd>No 'DATE' in 0-th HDU of output FITS.</dd> 
<dt><b>--outfitsnoversions</b></dt> 
<dd>No versions in 0-th HDU of output FITS.</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>STR</i></dt> 
<dd>Output file name.</dd> 
<dt><b>--primaryimghdu</b></dt> 
<dd>Write crop in primary/zero-th HDU of output.</dd> 
<dt><b>-p</b>, <b>--suffix</b>=<i>STR</i></dt> 
<dd>Suffix (postfix) of cropped images.</dd> 
<dt><b>--tableformat</b>=<i>STR</i></dt> 
<dd>Table fmt: 'fits-ascii', 'fits-binary', 'txt'.</dd> 
<dt><b>-t</b>, <b>--oneelemstdout</b></dt> 
<dd>Print one element's value on stdout.</dd> 
<dt><b>-T</b>, <b>--type</b>=<i>STR</i></dt> 
<dd>Type of output: e.g., int16, float32, etc...</dd> 
<dt><b>--wcslinearmatrix</b>=<i>STR</i></dt> 
<dd>WCS linear matrix of output ('pc' or 'cd').</dd>
</dl>
<p><b>-X</b>, <b>--widthinpix</b> <b>--width</b> is in pixels (even in WCS mode).</p>
<dl> 
 
<dd>Crop by center</dd>
</dl>
<dl> 
<dt><b>--checkcenter</b>=<i>FLT</i>/INT</dt> 
<dd>Width (in pixels) of box at center to check.</dd> 
<dt><b>-c</b>, <b>--center</b>=<i>FLT[</i>,...]</dt> 
<dd>Central coordinates of a single crop.</dd> 
<dt><b>-w</b>, <b>--width</b>=<i>FLT[</i>,...]</dt> 
<dd>Width when crop is defined by its center.</dd>
<dd>Crop by center (when a catalog is given)</dd></dl>
<dl> 
<dt><b>--cathdu</b>=<i>STR</i>/INT</dt> 
<dd>HDU of catalog, if it is a FITS table.</dd> 
<dt><b>-C</b>, <b>--catalog</b>=<i>FITS</i>/TXT</dt> 
<dd>Input catalog filename.</dd> 
<dt><b>-I</b>, <b>--ignorecase</b></dt> 
<dd>Ignore case in matching/searching columns.</dd> 
<dt><b>-n</b>, <b>--namecol</b>=<i>STR</i>/INT</dt> 
<dd>Column no./info of crop filename (no suffix).</dd> 
<dt><b>--searchin</b>=<i>STR</i></dt> 
<dd>Select column(s): 'name', 'unit', 'comment'.</dd> 
<dt><b>-x</b>, <b>--coordcol</b>=<i>STR</i>/INT</dt> 
<dd>Column no./info containing coordinates.</dd>
<dd>Crop by region</dd></dl>
<dl> 
<dt><b>-l</b>, <b>--polygon</b>=<i>FLT</i>,FLT[:...]</dt> 
<dd>Polygon vertices, also a DS9 region file.</dd> 
<dt><b>--polygonout</b></dt> 
<dd>Keep the polygon's outside, mask the inside.</dd> 
<dt><b>--polygonsort</b></dt> 
<dd>Sort polygon vertices as counter-clockwise.</dd> 
<dt><b>-s</b>, <b>--section</b>=<i>STR</i></dt> 
<dd>Image section string specifying crop range.</dd>
<dd>Operating modes:</dd></dl>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>give this help list</dd> 
<dt><b>--checkconfig</b></dt> 
<dd>List all config files and variables read.</dd> 
<dt><b>--cite</b></dt> 
<dd>BibTeX citation for this program.</dd> 
<dt><b>--config</b>=<i>STR</i></dt> 
<dd>Read configuration file STR immediately.</dd> 
<dt><b>--config-prefix</b>=<i>STR</i></dt> 
<dd>Custom prefix of option names config files.</dd> 
<dt><b>--lastconfig</b></dt> 
<dd>Do not parse any more configuration files.</dd> 
<dt><b>--log</b></dt> 
<dd>Information about output(s) in a log file.</dd> 
<dt><b>--minmapsize</b>=<i>INT</i></dt> 
<dd>Min. bytes to avoid RAM automatically.</dd> 
<dt><b>-N</b>, <b>--numthreads</b>=<i>INT</i></dt> 
<dd>Number of CPU threads to use.</dd> 
<dt><b>--onlyversion</b>=<i>STR</i></dt> 
<dd>Only run if the program version is STR.</dd> 
<dt><b>-P</b>, <b>--printparams</b></dt> 
<dd>Print parameter values to be used and abort.</dd> 
<dt><b>--quietmmap</b></dt> 
<dd>Don't print mmap'd file's name and size.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only report errors, remain quiet about steps.</dd> 
<dt><b>-S</b>, <b>--setdirconf</b></dt> 
<dd>Set default values for this directory and abort.</dd> 
<dt><b>--usage</b></dt> 
<dd>give a short usage message</dd> 
<dt><b>-U</b>, <b>--setusrconf</b></dt> 
<dd>Set default values for this user and abort.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p>
<p>GNU Astronomy Utilities home page: http://www.gnu.org/software/gnuastro/</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-gnuastro@gnu.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2015-2025 Free Software Foundation, Inc. License GPLv3+: GNU General public license version 3 or later. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<p>Written/developed by Mohammad Akhlaghi</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>Crop</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Crop</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Crop</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
