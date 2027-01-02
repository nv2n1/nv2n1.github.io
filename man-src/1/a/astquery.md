---
title: "astquery(1)"
name: "astquery"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astquery/"
description: "query – query remote data servers and download"
---

<p>query – query remote data servers and download</p> <h2>SYNOPSIS</h2>
<pre><code>astquery [OPTION...] DATABASE</code></pre><h2>DESCRIPTION</h2>
<p>query is part of GNU Astronomy Utilities 0.24. query is just a place holder used as a minimal set of files and functions necessary for a program in Gnuastro. It can be used for learning or as a template to build new programs.</p>
<p>For more information, please run any of the following commands. In particular the second contains a very comprehensive explanation of query's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>All options and their values:</dt> 
<dd>$ astquery <b>-P</b></dd> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astquery</dd> 
<dt>Full section in manual/book:</dt> 
<dd>$ info query</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl>
<p>query options:</p>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>--ccol</b>=<i>STR</i>,STR</dt> 
<dd>Coordinate (RA, Dec) column names in dataset.</dd> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>Extension name or number of input data.</dd> 
<dt><b>-L</b>, <b>--limitinfo</b>=<i>STR</i></dt> 
<dd>Only retrieve dataset info. with this string.</dd> 
<dt><b>-Q</b>, <b>--query</b>=<i>STR</i></dt> 
<dd>The raw query as a simple string.</dd> 
<dt><b>-v</b>, <b>--overlapwith</b>=<i>FITS</i></dt> 
<dd>Set query region to overlap with this image.</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>--dry-run</b></dt> 
<dd>Only print the download command, don't run it.</dd> 
<dt><b>-D</b>, <b>--dontdelete</b></dt> 
<dd>Don't delete output if it exists.</dd> 
<dt><b>-i</b>, <b>--information</b></dt> 
<dd>Print database or dataset information.</dd> 
<dt><b>-k</b>, <b>--keeprawdownload</b></dt> 
<dd>Don't delete raw downloaded file.</dd> 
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
<dt><b>--tableformat</b>=<i>STR</i></dt> 
<dd>Table fmt: 'fits-ascii', 'fits-binary', 'txt'.</dd> 
<dt><b>--wcslinearmatrix</b>=<i>STR</i></dt> 
<dd>WCS linear matrix of output ('pc' or 'cd').</dd>
<dd>Generate query internally (not compatible with '--query'):</dd></dl>
<dl> 
<dt><b>-b</b>, <b>--noblank</b>=<i>STR[</i>,STR]</dt> 
<dd>No rows with blank value in given column(s).</dd> 
<dt><b>-c</b>, <b>--column</b>=<i>STR</i></dt> 
<dd>Column names to download from catalog.</dd> 
<dt><b>-C</b>, <b>--center</b>=<i>FLT</i>,FLT</dt> 
<dd>Center coords. to select by region in sky.</dd> 
<dt><b>-g</b>, <b>--range</b>=<i>STR</i>,FLT:FLT</dt> 
<dd>Range of selected targets in given column.</dd> 
<dt><b>-H</b>, <b>--head</b>=<i>INT</i></dt> 
<dd>Only download given number of top rows.</dd> 
<dt><b>-r</b>, <b>--radius</b>=<i>FLT</i></dt> 
<dd>Radius around <b>--center</b> to select targets.</dd> 
<dt><b>--sort</b>=<i>STR[</i>,STR]</dt> 
<dd>Sort based on values of given columns.</dd> 
<dt><b>-s</b>, <b>--dataset</b>=<i>STR</i></dt> 
<dd>Name of dataset in database.</dd> 
<dt><b>-w</b>, <b>--width</b>=<i>FLT[</i>,FLT]</dt> 
<dd>Width of box around <b>--center</b> to select targets.</dd>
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
<dt><b>--onlyversion</b>=<i>STR</i></dt> 
<dd>Only run if the program version is STR.</dd> 
<dt><b>-P</b>, <b>--printparams</b></dt> 
<dd>Print parameter values to be used and abort.</dd> 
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
<p>The full documentation for <b>query</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>query</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info query</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
