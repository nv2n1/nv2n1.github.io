---
title: "astscript-ds9-region(1)"
name: "astscript-ds9-region"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astscript-ds9-region/"
description: "astscript-ds9-region – Create an SAO DS9 region file from a table"
---

<p>astscript-ds9-region – Create an SAO DS9 region file from a table</p> <h2>SYNOPSIS</h2>
<pre><code>astscript-ds9-region [OPTION] FITS-files</code></pre><h2>DESCRIPTION</h2>
<p>This script is part of GNU Astronomy Utilities 0.24.</p>
<p>This script will take two column names (or numbers) and return a &quot;region file&quot; (with one region over each entry) for easy inspection of catalog entries in this SAO DS9.</p>
<p>For more information, please run any of the following commands. In particular the first contains a very comprehensive explanation of this script's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astscript-ds9-region</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl> <h3>astscript-ds9-region options:</h3>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i></dt> 
<dd>HDU/extension of all input FITS files.</dd> 
<dt><b>-c</b>, <b>--column</b>=<i>STR</i>,STR</dt> 
<dd>Columns to use as coordinates (name or number).</dd> 
<dt><b>-m</b>, <b>--mode</b>=<i>wcs</i>|img</dt> 
<dd>Coordinates in WCS or image (default: wcs)</dd> 
<dt><b>-n</b>, <b>--namecol</b>=<i>STR</i></dt> 
<dd>ID of each region (name or number of a column)</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-C</b>, <b>--color</b>=<i>STR</i></dt> 
<dd>Color for the regions (read by DS9).</dd> 
<dt><b>-w</b>, <b>--width</b>=<i>INT</i></dt> 
<dd>Line thickness of the regions (in DS9).</dd> 
<dt><b>-r</b>, <b>--radius</b>=<i>FLT</i></dt> 
<dd>Radius of each region (arcseconds if in WCS mode).</dd> 
<dt><b>-s</b>, <b>--fontsize</b>=<i>INT</i></dt> 
<dd>Font size for name.</dd> 
<dt><b>-D</b>, <b>--dontdelete</b></dt> 
<dd>Don't delete output if it exists.</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>STR</i></dt> 
<dd>Name of output file.</dd> 
<dt><b>--command=</b>&quot;STR&quot;</dt> 
<dd>DS9 command to run after making region.</dd>
<dd>Operating mode:</dd></dl>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Print this help list.</dd> 
<dt><b>--cite</b></dt> 
<dd>BibTeX citation for this program.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version.</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p>
<p>GNU Astronomy Utilities home page: http://www.gnu.org/software/gnuastro/</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-gnuastro@gnu.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2015-2025 Free Software Foundation, Inc. License GPLv3+: GNU General public license version 3 or later. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<p>Written/developed by Mohammad Akhlaghi</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>astscript-ds9-region</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>astscript-ds9-region</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info astscript-ds9-region</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
