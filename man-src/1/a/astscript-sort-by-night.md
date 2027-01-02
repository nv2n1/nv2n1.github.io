---
title: "astscript-sort-by-night(1)"
name: "astscript-sort-by-night"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astscript-sort-by-night/"
description: "astscript-sort-by-night – Sort input FITS files by night"
---

<p>astscript-sort-by-night – Sort input FITS files by night</p> <h2>SYNOPSIS</h2>
<pre><code>astscript-sort-by-night [OPTION] FITS-files</code></pre><h2>DESCRIPTION</h2>
<p>This script is part of GNU Astronomy Utilities 0.24.</p>
<p>This script will look into a HDU/extension for a header keyword in the given FITS files and interpret the value as a date. The inputs will be separated by &quot;night&quot;s. The definition a &quot;nights&quot; is set with the '--hour' option (just note that the FITS time may be recorded in UTC, not local time)! It will then print a list of all the input files along with the following two columns: night number and file number in that night (sorted by time). With '--link' a symbolic link (one for each input) will be made with names including the night classifier. With '--copy' instead of a link, a copy of the inputs will be made.</p>
<p>For more information, please run any of the following commands. In particular the first contains a very comprehensive explanation of this script's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astscript-sort-by-night</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl> <h3>astscript-sort-by-night options:</h3>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i></dt> 
<dd>HDU/extension of all input FITS files.</dd> 
<dt><b>-k</b>, <b>--key</b>=<i>STR</i></dt> 
<dd>Header keyword specifying date to use.</dd> 
<dt><b>-H</b>, <b>--hour</b>=<i>FLT</i></dt> 
<dd>Hour in next day to be included in night. Be aware of time zones with this argument!</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-l</b>, <b>--link</b></dt> 
<dd>list of inputs with night and file number.</dd> 
<dt><b>-c</b>, <b>--copy</b></dt> 
<dd>Copy the files, don't make symbolic links.</dd> 
<dt><b>-p</b>, <b>--prefix</b>=<i>STR</i></dt> 
<dd>Prefix for outputs of '--copy' and '--link'.</dd>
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
<dt><b>--stdintimeout</b></dt> 
<dd>Micro-seconds to wait for standard input (used for operations within this script).</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p>
<p>GNU Astronomy Utilities home page: http://www.gnu.org/software/gnuastro/</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-gnuastro@gnu.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2015-2025 Free Software Foundation, Inc. License GPLv3+: GNU General public license version 3 or later. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<p>Written/developed by Mohammad Akhlaghi</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>astscript-sort-by-night</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>astscript-sort-by-night</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info astscript-sort-by-night</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
