---
title: "asttable(1)"
name: "asttable"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asttable/"
description: "Table – read and write ASCII and FITS tables"
---

<p>Table – read and write ASCII and FITS tables</p> <h2>SYNOPSIS</h2>
<pre><code>asttable [OPTION...] ASTRdata</code></pre><h2>DESCRIPTION</h2>
<p>Table is part of GNU Astronomy Utilities 0.24. Table can be used to view the information, select columns, or convert tables. The inputs and outputs can be plain text (with white-space or comma as delimiters), FITS ascii, or FITS binary tables. The output columns can either be selected by number (counting from 1), name or using regular expressions. For regular expressions, enclose the value to the '--column' ('-c') option in slashes ('\', as in '-c\^mag\'). To print the selected columns on the command-line, don't specify an output file.</p>
<p>For more information, please run any of the following commands. In particular the second contains a very comprehensive explanation of Table's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>All options and their values:</dt> 
<dd>$ asttable <b>-P</b></dd> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info asttable</dd> 
<dt>Full section in manual/book:</dt> 
<dd>$ info Table</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl>
<p>Table options:</p>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-b</b>, <b>--noblank</b>=<i>STR[</i>,STR]</dt> 
<dd>Remove rows with blank in given columns.</dd> 
<dt><b>-c</b>, <b>--column</b>=<i>STR</i></dt> 
<dd>Column number (counting from 1) or search string.</dd> 
<dt><b>-C</b>, <b>--catcolumns</b>=<i>STR</i></dt> 
<dd>Columns to use in <b>--catcolumnfile</b>.</dd>
</dl>
<p><b>-E</b>, <b>--noblankend</b>=<i>STR[</i>,STR] Sim. to <b>--noblank</b>, at end (e.g., after arith.).</p>
<dl> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>Extension name or number of input data.</dd> 
<dt><b>--inpolygon</b>=<i>STR</i>,STR</dt> 
<dd>Coord. columns that are inside '--polygon'.</dd> 
<dt><b>-I</b>, <b>--ignorecase</b></dt> 
<dd>Ignore case in matching/searching columns.</dd> 
<dt><b>-L</b>, <b>--catcolumnfile</b>=<i>FITS</i>/TXT</dt> 
<dd>File(s) to be concatenated by column.</dd> 
<dt><b>--outpolygon</b>=<i>STR</i>,STR</dt> 
<dd>Coord. columns that are outside '--polygon'.</dd> 
<dt><b>-R</b>, <b>--catrowfile</b>=<i>FITS</i>/TXT</dt> 
<dd>File(s) to be concatenated by row.</dd> 
<dt><b>--searchin</b>=<i>STR</i></dt> 
<dd>Select column(s): 'name', 'unit', 'comment'.</dd> 
<dt><b>--stdintimeout</b>=<i>INT</i></dt> 
<dd>Micro-seconds to wait for standard input.</dd>
</dl>
<p><b>-u</b>, <b>--catcolumnhdu</b>=<i>STR</i>/INT HDU/Extension(s) in catcolumnfile.</p>
<dl> 
<dt><b>-w</b>, <b>--wcsfile</b>=<i>FITS</i></dt> 
<dd>File with WCS if conversion is requested.</dd> 
<dt><b>-W</b>, <b>--wcshdu</b>=<i>STR</i></dt> 
<dd>HDU in file with WCS for conversion.</dd> 
<dt><b>-X</b>, <b>--catrowhdu</b>=<i>STR</i>/INT</dt> 
<dd>HDU/Extension(s) in <b>--catrowfile</b>.</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-A</b>, <b>--txtf64format</b>=<i>STR</i></dt> 
<dd>Text output float64 format: 'fixed' or 'exp'.</dd> 
<dt><b>-B</b>, <b>--txtf64precision</b>=<i>INT</i></dt> 
<dd>Text output float64 precision.</dd> 
<dt><b>-D</b>, <b>--dontdelete</b></dt> 
<dd>Don't delete output if it exists.</dd> 
<dt><b>-f</b>, <b>--txtf32format</b>=<i>STR</i></dt> 
<dd>Text output float32 format: 'fixed' or 'exp'.</dd> 
<dt><b>--info-num-cols</b></dt> 
<dd>Only print input table's number of columns.</dd> 
<dt><b>--info-num-rows</b></dt> 
<dd>Only print input table's number of rows.</dd> 
<dt><b>-i</b>, <b>--information</b></dt> 
<dd>Only print input table's information.</dd> 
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
<dt><b>-O</b>, <b>--colinfoinstdout</b></dt> 
<dd>Column info/metadata when printing to stdout.</dd> 
<dt><b>-p</b>, <b>--txtf32precision</b>=<i>INT</i></dt> 
<dd>Text output float32 precision.</dd> 
<dt><b>--tableformat</b>=<i>STR</i></dt> 
<dd>Table fmt: 'fits-ascii', 'fits-binary', 'txt'.</dd> 
<dt><b>--wcslinearmatrix</b>=<i>STR</i></dt> 
<dd>WCS linear matrix of output ('pc' or 'cd').</dd> 
<dt><b>-Y</b>, <b>--txteasy</b></dt> 
<dd>Short for '-Afixed <b>-B6</b> <b>-ffixed</b> <b>-p3</b>'.</dd>
<dd>Precedence (default: column operations first)</dd></dl>
<dl> 
<dt><b>--rowfirst</b></dt> 
<dd>Apply row-based operations first.</dd>
<dd>Columns in output:</dd></dl>
<dl> 
<dt><b>--catcolumnrawname</b></dt> 
<dd>Don't touch column names of <b>--catcolumnfile</b>.</dd> 
<dt><b>--fromvector</b>=<i>STR</i>,INT[,INT]</dt> 
<dd>Extract column(s) from a vector column.</dd> 
<dt><b>-k</b>, <b>--keepvectfin</b></dt> 
<dd>Keep inputs of '--tovector' &amp; '--fromvector'.</dd>
</dl>
<p><b>-m</b>, <b>--colmetadata</b>=<i>ID</i>,S,S,S Column metadata (S=STR: Name, Unit, Comments).</p>
<dl> 
<dt><b>--tovector</b>=<i>STR</i>,STR[,STR]</dt> 
<dd>Merge column(s) into a vector column.</dd> 
<dt><b>--transpose</b></dt> 
<dd>Transpose table (must only contain vector cols).</dd>
<dd>Rows in output:</dd></dl>
<dl> 
<dt><b>-d</b>, <b>--descending</b></dt> 
<dd>Sort in descending order: largets first.</dd> 
<dt><b>--envseed</b></dt> 
<dd>Use GSL_RNG_SEED env. for '--rowrandom'.</dd> 
<dt><b>-e</b>, <b>--equal</b>=<i>STR</i>,FLT[,...]</dt> 
<dd>Column, values to keep in output.</dd> 
<dt><b>-H</b>, <b>--head</b>=<i>INT</i></dt> 
<dd>Only return given number of top rows.</dd> 
<dt><b>-n</b>, <b>--notequal</b>=<i>STR</i>,FLT[,...]</dt> 
<dd>Column, values to remove from output.</dd> 
<dt><b>--polygon</b>=<i>FLT</i>,FLT[:...]</dt> 
<dd>Polygon vertices, also a DS9 region file.</dd> 
<dt><b>--rowrandom</b>=<i>INT</i></dt> 
<dd>Number of rows to select randomly.</dd> 
<dt><b>--rowrange</b>=<i>INT</i>,INT</dt> 
<dd>Only rows in this row-counter range.</dd> 
<dt><b>-r</b>, <b>--range</b>=<i>STR</i>,FLT:FLT</dt> 
<dd>Column, and range to limit output.</dd> 
<dt><b>-s</b>, <b>--sort</b>=<i>STR</i>/INT</dt> 
<dd>Column name or number for sorting.</dd> 
<dt><b>-t</b>, <b>--tail</b>=<i>INT</i></dt> 
<dd>Only return given number of bottom rows.</dd>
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
<p>The full documentation for <b>Table</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Table</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Table</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
