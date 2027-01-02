---
title: "astfits(1)"
name: "astfits"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astfits/"
description: "Fits – view and manipulate FITS headers"
---

<p>Fits – view and manipulate FITS headers</p> <h2>SYNOPSIS</h2>
<pre><code>astfits [OPTION...] ASTRdata</code></pre><h2>DESCRIPTION</h2>
<p>Fits is part of GNU Astronomy Utilities 0.24. Fits allows you to view and manipulate (add, delete, or modify) FITS extensions (or HDUs) and FITS header keywords within one extension.</p>
<p>For more information, please run any of the following commands. In particular the second contains a very comprehensive explanation of Fits's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>All options and their values:</dt> 
<dd>$ astfits <b>-P</b></dd> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astfits</dd> 
<dt>Full section in manual/book:</dt> 
<dd>$ info Fits</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl>
<p>Fits options:</p>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>--arguments</b>=<i>STR</i></dt> 
<dd>Plain-text file with command-line arguments.</dd> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>Extension name or number of input data.</dd>
<dd>Output:</dd></dl>
<dl> 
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
<dt><b>--outhdu</b>=<i>STR</i></dt> 
<dd>HDU/extension in output for <b>--copykeys</b>.</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>STR</i></dt> 
<dd>Output file name (not for keywords).</dd> 
<dt><b>-O</b>, <b>--colinfoinstdout</b></dt> 
<dd>Column info/metadata when printing to stdout.</dd> 
<dt><b>--tableformat</b>=<i>STR</i></dt> 
<dd>Table fmt: 'fits-ascii', 'fits-binary', 'txt'.</dd> 
<dt><b>-T</b>, <b>--type</b>=<i>STR</i></dt> 
<dd>Type of output: e.g., int16, float32, etc...</dd>
<dd>HDU (extension) information:</dd></dl>
<dl> 
<dt><b>--datasum</b></dt> 
<dd>Calculate HDU's datasum and print in stdout.</dd> 
<dt><b>--datasum-encoded</b></dt> 
<dd>16 character string encoding of '--datasum'.</dd> 
<dt><b>--hasimagehdu</b></dt> 
<dd>File has at least one image HDU.</dd> 
<dt><b>--hastablehdu</b></dt> 
<dd>File has at least one table HDU.</dd> 
<dt><b>--listallhdus</b></dt> 
<dd>List all HDUs within the file.</dd> 
<dt><b>--listimagehdus</b></dt> 
<dd>List all image HDUs within the file.</dd> 
<dt><b>--listtablehdus</b></dt> 
<dd>List all table HDUs within the file.</dd> 
<dt><b>-n</b>, <b>--numhdus</b></dt> 
<dd>Print number of HDUs in the given FITS file.</dd> 
<dt><b>--pixelareaarcsec2</b></dt> 
<dd>Pixel area in arc-seconds squared.</dd> 
<dt><b>--pixelscale</b></dt> 
<dd>Return the pixel-scale of the HDU's WCS.</dd> 
<dt><b>--skycoverage</b></dt> 
<dd>Image coverage in the WCS coordinates.</dd>
<dd>HDU (extension) manipulation:</dd></dl>
<dl> 
<dt><b>-C</b>, <b>--copy</b>=<i>STR</i>/INT</dt> 
<dd>Copy extension to output file.</dd> 
<dt><b>-k</b>, <b>--cut</b>=<i>STR</i>/INT</dt> 
<dd>Copy extension to output and remove from input.</dd> 
<dt><b>--primaryimghdu</b></dt> 
<dd>Copy/cut image HDUs to primary/zero-th HDU.</dd> 
<dt><b>-R</b>, <b>--remove</b>=<i>STR</i>/INT</dt> 
<dd>Remove extension from input file.</dd>
<dd>Keywords (in one HDU):</dd></dl>
<dl> 
<dt><b>-a</b>, <b>--asis</b>=<i>STR</i></dt> 
<dd>Write value as-is (may corrupt FITS file).</dd> 
<dt><b>--copykeys</b>=<i>INT</i>:INT/STR,STR</dt> 
<dd>Range/Names of keywords to copy in output.</dd> 
<dt><b>-c</b>, <b>--comment</b>=<i>STR</i></dt> 
<dd>Add COMMENT keyword, any length is ok.</dd> 
<dt><b>-d</b>, <b>--delete</b>=<i>STR</i></dt> 
<dd>Delete a keyword from the header.</dd> 
<dt><b>-H</b>, <b>--history</b>=<i>STR</i></dt> 
<dd>Add HISTORY keyword, any length is ok.</dd> 
<dt><b>-l</b>, <b>--keyvalue</b>=<i>STR[</i>,STR,...]</dt> 
<dd>Only print the value of requested keyword(s).</dd> 
<dt><b>--printkeynames</b></dt> 
<dd>Print all keyword names.</dd> 
<dt><b>-p</b>, <b>--printallkeys</b></dt> 
<dd>Print all keywords in the selected HDU.</dd> 
<dt><b>-r</b>, <b>--rename</b>=<i>STR</i>,STR</dt> 
<dd>Rename keyword, keeping value and comments.</dd> 
<dt><b>-s</b>, <b>--datetosec</b>=<i>STR</i></dt> 
<dd>FITS date to sec from 1970/01/01T00:00:00</dd> 
<dt><b>-t</b>, <b>--date</b></dt> 
<dd>Set the DATE keyword to the current time.</dd> 
<dt><b>-u</b>, <b>--update</b>=<i>STR</i>,STR</dt> 
<dd>Update a keyword value or comments.</dd> 
<dt><b>-v</b>, <b>--verify</b></dt> 
<dd>Verify the CHECKSUM and DATASUM keywords.</dd> 
<dt><b>--wcscoordsys</b>=<i>STR</i></dt> 
<dd>Convert WCS coordinate system.</dd> 
<dt><b>--wcsdistortion</b>=<i>STR</i></dt> 
<dd>Convert WCS distortion to another type.</dd> 
<dt><b>-w</b>, <b>--write</b>=<i>STR</i></dt> 
<dd>Write a keyword (with value, comments and units).</dd>
<dd>Meta-image creation:</dd></dl>
<dl> 
<dt><b>--edgesampling</b>=<i>INT</i></dt> 
<dd>Number of extra samplings in pixel sides.</dd> 
<dt><b>--pixelareaonwcs</b></dt> 
<dd>Image where pixels show their area in sky (WCS).</dd>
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
<dt><b>--minmapsize</b>=<i>INT</i></dt> 
<dd>Min. bytes to avoid RAM automatically.</dd> 
<dt><b>--onlyversion</b>=<i>STR</i></dt> 
<dd>Only run if the program version is STR.</dd> 
<dt><b>-P</b>, <b>--printparams</b></dt> 
<dd>Print parameter values to be used and abort.</dd> 
<dt><b>--quietmmap</b></dt> 
<dd>Don't print mmap'd file's name and size.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only report errors, remain quiet about steps.</dd> 
<dt><b>-Q</b>, <b>--quitonerror</b></dt> 
<dd>Quit if there is an error on any action.</dd> 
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
<p>The full documentation for <b>Fits</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Fits</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Fits</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
