---
title: "astconvertt(1)"
name: "astconvertt"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astconvertt/"
description: "ConvertType – convert known data types to each other"
---

<p>ConvertType – convert known data types to each other</p> <h2>SYNOPSIS</h2>
<pre><code>astconvertt [OPTION...] InputFile1 [InputFile2] ... [InputFile4]</code></pre><h2>DESCRIPTION</h2>
<p>ConvertType is part of GNU Astronomy Utilities 0.24. ConvertType will convert any of the known input formats to any other of the known formats. The output file will have the same number of pixels.</p>
<p>For more information, please run any of the following commands. In particular the second contains a very comprehensive explanation of ConvertType's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>All options and their values:</dt> 
<dd>$ astconvertt <b>-P</b></dd> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astconvertt</dd> 
<dt>Full section in manual/book:</dt> 
<dd>$ info ConvertType</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl>
<p>ConvertType options:</p>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-g</b>, <b>--globalhdu</b>=<i>STR</i>/INT</dt> 
<dd>Use this HDU for all inputs, ignore '--hdu'.</dd> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>FITS input HDU, multiple calls possible.</dd> 
<dt><b>-I</b>, <b>--ignorecase</b></dt> 
<dd>Ignore case in matching/searching columns.</dd> 
<dt><b>--searchin</b>=<i>STR</i></dt> 
<dd>Select column(s): 'name', 'unit', 'comment'.</dd> 
<dt><b>--stdintimeout</b>=<i>INT</i></dt> 
<dd>Micro-seconds to wait for standard input.</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>--bordercolor</b>=<i>STR</i></dt> 
<dd>Name of color to use for the border.</dd> 
<dt><b>--cmappgfplots</b></dt> 
<dd>Color map to include in PGFPlots (in LaTeX).</dd> 
<dt><b>--colormap</b>=<i>STR[</i>,FLT]</dt> 
<dd>Color map when only a single channel is given.</dd> 
<dt><b>-D</b>, <b>--dontdelete</b></dt> 
<dd>Don't delete output if it exists.</dd> 
<dt><b>-K</b>, <b>--keepinputdir</b></dt> 
<dd>Keep input directory for automatic output.</dd> 
<dt><b>-l</b>, <b>--cmapblankcolor</b>=<i>STR</i></dt> 
<dd>Blank color name in color maps.</dd> 
<dt><b>--outfitsnocommit</b></dt> 
<dd>No Git commit in 0-th HDU of output FITS.</dd> 
<dt><b>--outfitsnoconfig</b></dt> 
<dd>No metadata in 0-th HDU of output FITS.</dd> 
<dt><b>--outfitsnodate</b></dt> 
<dd>No 'DATE' in 0-th HDU of output FITS.</dd> 
<dt><b>--outfitsnoversions</b></dt> 
<dd>No versions in 0-th HDU of output FITS.</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>STR</i></dt> 
<dd>Output filename or suffix.</dd> 
<dt><b>--rgbtohsv</b></dt> 
<dd>Convert RGB input into HSV (in FITS output)</dd> 
<dt><b>-u</b>, <b>--quality</b>=<i>INT</i></dt> 
<dd>Quality of output JPEG image (1 to 100).</dd> 
<dt><b>--wcslinearmatrix</b>=<i>STR</i></dt> 
<dd>WCS linear matrix of output ('pc' or 'cd').</dd> 
<dt><b>-w</b>, <b>--widthincm</b>=<i>FLT</i></dt> 
<dd>Width in units of centimeters.</dd> 
<dt><b>-x</b>, <b>--hex</b></dt> 
<dd>Hexadecimal encoding in EPS. Default: ASCII85.</dd>
<dd>Flux:</dd></dl>
<dl> 
<dt><b>-A</b>, <b>--forcemin</b></dt> 
<dd>Force <b>--fluxmin</b>, even when smaller than min.</dd> 
<dt><b>-B</b>, <b>--forcemax</b></dt> 
<dd>Force <b>--fluxmax</b>, even when larger than max.</dd> 
<dt><b>-c</b>, <b>--change</b>=<i>STR</i></dt> 
<dd>Change pixel values 'from_1:to_1,from_2:to_2'.</dd> 
<dt><b>-C</b>, <b>--changeaftertrunc</b></dt> 
<dd>First truncate then change pixel values.</dd> 
<dt><b>-H</b>, <b>--fluxhigh</b>=<i>FLT</i></dt> 
<dd>Higher flux truncation value.</dd> 
<dt><b>-i</b>, <b>--invert</b></dt> 
<dd>Invert the values in JPEG and EPS/PDF.</dd> 
<dt><b>-L</b>, <b>--fluxlow</b>=<i>FLT</i></dt> 
<dd>Lower flux truncation value.</dd> 
<dt><b>-m</b>, <b>--maxbyte</b>=<i>INT</i></dt> 
<dd>Maximum byte value for all color channels.</dd>
<dd>Vector graphics (only for EPS or PDF outputs)</dd></dl>
<dl> 
<dt><b>-b</b>, <b>--borderwidth</b>=<i>INT</i></dt> 
<dd>Border width in units of points (1/72 inch).</dd> 
<dt><b>--listcolors</b></dt> 
<dd>List names and RGB info of all colors.</dd> 
<dt><b>--listfonts</b></dt> 
<dd>List names of available fonts.</dd> 
<dt><b>--markcolor</b>=<i>STR</i></dt> 
<dd>Name or Number of col. with mark color.</dd> 
<dt><b>--markfont</b>=<i>STR</i></dt> 
<dd>Name or Num. of col. with mark font name.</dd> 
<dt><b>--markfontsize</b>=<i>STR</i></dt> 
<dd>Name or Num. of col. with mark font size.</dd> 
<dt><b>--marklinewidth</b>=<i>STR</i></dt> 
<dd>Name or Number of col. with line width.</dd> 
<dt><b>--markrotate</b>=<i>STR</i></dt> 
<dd>Name or Num. of col. with mark rotation.</dd> 
<dt><b>--marks</b>=<i>STR</i></dt> 
<dd>Name of mark information table.</dd> 
<dt><b>--markshape</b>=<i>STR</i></dt> 
<dd>Name or Number of col. with mark shapes: circle (1), plus (2), cross (3), ellipse (4), point(5), square (6) rectangle (7) and line (8).</dd> 
<dt><b>--markshdu</b>=<i>STR</i></dt> 
<dd>HDU in '--marks' (if its a FITS file).</dd> 
<dt><b>--marksize</b>=<i>STR[</i>,STR]</dt> 
<dd>Name or Number of cols. with mark size(s).</dd> 
<dt><b>--marktext</b>=<i>STR</i></dt> 
<dd>Name or Num. of col. with mark text.</dd> 
<dt><b>--marktextprecision</b>=<i>INT</i></dt> 
<dd>Number decimals when text is float column.</dd> 
<dt><b>-O</b>, <b>--mode</b>=<i>STR</i></dt> 
<dd>Coordinate mode for marks ('wcs' or 'img').</dd> 
<dt><b>-r</b>, <b>--markcoords</b>=<i>STR</i>,STR</dt> 
<dd>Name or Number of columns with coordinates.</dd> 
<dt><b>--showfonts</b></dt> 
<dd>Show all fonts in a PDF.</dd> 
<dt><b>--sizeinarcmin</b></dt> 
<dd>Size col. values are in arcmin (in WCS-mode).</dd> 
<dt><b>--sizeinarcsec</b></dt> 
<dd>Size col. values are in arcsec (in WCS-mode).</dd> 
<dt><b>--sizeinpix</b></dt> 
<dd>Size col. values are in pixels (in WCS-mode).</dd>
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
<p>The full documentation for <b>ConvertType</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ConvertType</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ConvertType</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
