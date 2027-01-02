---
title: "astmatch(1)"
name: "astmatch"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astmatch/"
description: "Match – match catalogs by 1D or 2D positions"
---

<p>Match – match catalogs by 1D or 2D positions</p> <h2>SYNOPSIS</h2>
<pre><code>astmatch [OPTION...] ASTRdata</code></pre><h2>DESCRIPTION</h2>
<p>Match is part of GNU Astronomy Utilities 0.24. Match matches catalogs of objects and (by default) will return the re-arranged matching inputs. The optional log file will return low-level information about the match (indexs and distances).</p>
<p>For more information, please run any of the following commands. In particular the second contains a very comprehensive explanation of Match's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>All options and their values:</dt> 
<dd>$ astmatch <b>-P</b></dd> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astmatch</dd> 
<dt>Full section in manual/book:</dt> 
<dd>$ info Match</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl>
<p>Match options:</p>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>Extension name or number of first input.</dd> 
<dt><b>-H</b>, <b>--hdu2</b>=<i>STR</i>/INT</dt> 
<dd>Extension name or number of second input.</dd> 
<dt><b>-I</b>, <b>--ignorecase</b></dt> 
<dd>Ignore case in matching/searching columns.</dd> 
<dt><b>--searchin</b>=<i>STR</i></dt> 
<dd>Select column(s): 'name', 'unit', 'comment'.</dd> 
<dt><b>--stdintimeout</b>=<i>INT</i></dt> 
<dd>Micro-seconds to wait for standard input.</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-A</b>, <b>--arrange</b>=<i>STR</i></dt> 
<dd>inner, outer, outer-within-aperture or full.</dd> 
<dt><b>-D</b>, <b>--dontdelete</b></dt> 
<dd>Don't delete output if it exists.</dd> 
<dt><b>-K</b>, <b>--keepinputdir</b></dt> 
<dd>Keep input directory for automatic output.</dd> 
<dt><b>-l</b>, <b>--logasoutput</b></dt> 
<dd>No rearranging of inputs, output is log file</dd> 
<dt><b>--notmatched</b></dt> 
<dd>Output is rows that don't match.</dd> 
<dt><b>--outcols</b>=<i>STR</i></dt> 
<dd>Out cols in CSV, 'a': 1st, 'b': 2nd input.</dd> 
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
<dd>Catalog matching</dd></dl>
<dl> 
<dt><b>-a</b>, <b>--aperture</b>=<i>FLT[</i>,...]</dt> 
<dd>Acceptable aperture for matching.</dd> 
<dt><b>-c</b>, <b>--ccol1</b>=<i>STR[</i>,STR]</dt> 
<dd>Column name/number of first catalog.</dd> 
<dt><b>-C</b>, <b>--ccol2</b>=<i>STR[</i>,STR]</dt> 
<dd>Column name/number of second catalog.</dd> 
<dt><b>-d</b>, <b>--coord</b>=<i>FLT[</i>,FLT]</dt> 
<dd>Manually input coordiantes.</dd> 
<dt><b>--kdtreehdu</b>=<i>STR</i></dt> 
<dd>HDU of k-d tree when <b>--kdtree</b>=<i>FILE</i>.fits.</dd> 
<dt><b>-k</b>, <b>--kdtree</b>=<i>STR</i></dt> 
<dd>build, internal, disable, CUSTOM-FITS-FILE.</dd>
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
<p>The full documentation for <b>Match</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Match</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Match</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
