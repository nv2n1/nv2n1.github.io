---
title: "astconvolve(1)"
name: "astconvolve"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astconvolve/"
description: "Convolve – convolve an image with a given kernel"
---

<p>Convolve – convolve an image with a given kernel</p> <h2>SYNOPSIS</h2>
<pre><code>astconvolve [OPTION...] ASTRdata</code></pre><h2>DESCRIPTION</h2>
<p>Convolve is part of GNU Astronomy Utilities 0.24. Convolve will convolve an input image with a given spatial kernel (image) in the spatial domain (no edge effects) or frequency domain. The latter suffers from edge effects, but can be much faster.</p>
<p>For more information, please run any of the following commands. In particular the second contains a very comprehensive explanation of Convolve's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>All options and their values:</dt> 
<dd>$ astconvolve <b>-P</b></dd> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astconvolve</dd> 
<dt>Full section in manual/book:</dt> 
<dd>$ info Convolve</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl>
<p>Convolve options:</p>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-c</b>, <b>--column</b>=<i>STR</i></dt> 
<dd>Column name or number if input is a table.</dd> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>Extension name or number of input data.</dd> 
<dt><b>-H</b>, <b>--minsharpspec</b>=<i>FLT</i></dt> 
<dd>Deconvolution: min spectrum of sharp img.</dd> 
<dt><b>--kernelcolumn</b>=<i>STR</i></dt> 
<dd>Column name or number if kernel is a table.</dd> 
<dt><b>-k</b>, <b>--kernel</b>=<i>FITS</i></dt> 
<dd>File name of kernel for convolution.</dd> 
<dt><b>--nokernelflip</b></dt> 
<dd>Do not flip the kernel image.</dd> 
<dt><b>--nokernelnorm</b></dt> 
<dd>Do not normalize the kernel image.</dd> 
<dt><b>--searchin</b>=<i>STR</i></dt> 
<dd>Select column(s): 'name', 'unit', 'comment'.</dd> 
<dt><b>--stdintimeout</b>=<i>INT</i></dt> 
<dd>Micro-seconds to wait for standard input.</dd> 
<dt><b>-u</b>, <b>--khdu</b>=<i>STR</i></dt> 
<dd>HDU containing the kernel.</dd>
<dd>Tessellation (tile grid):</dd></dl>
<dl> 
<dt><b>--checktiles</b></dt> 
<dd>Tile IDs in an image, the size of input.</dd> 
<dt><b>-F</b>, <b>--remainderfrac</b>=<i>FLT</i></dt> 
<dd>Fraction of remainder to split last tile.</dd> 
<dt><b>--interpmetric</b>=<i>STR</i></dt> 
<dd>Interpolation metric (radial, manhattan).</dd>
</dl>
<p><b>-M</b>, <b>--numchannels</b>=<i>INT[</i>,..] No. of channels in dim.s (FITS order).</p>
<dl> 
<dt><b>--oneelempertile</b></dt> 
<dd>Display 1 element/tile, not full input res.</dd> 
<dt><b>--workoverch</b></dt> 
<dd>Work (not tile) over channel edges.</dd> 
<dt><b>-Z</b>, <b>--tilesize</b>=<i>INT[</i>,INT]</dt> 
<dd>Regular tile size on dim.s (FITS order).</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>--conv-on-blank</b></dt> 
<dd>Do convolution on blank pixels also.</dd> 
<dt><b>-C</b>, <b>--checkfreqsteps</b></dt> 
<dd>View the steps in the frequency domain.</dd> 
<dt><b>-D</b>, <b>--dontdelete</b></dt> 
<dd>Don't delete output if it exists.</dd> 
<dt><b>-K</b>, <b>--keepinputdir</b></dt> 
<dd>Keep input directory for automatic output.</dd> 
<dt><b>--noedgecorrection</b></dt> 
<dd>Do not correct the edges in the spatial domain</dd> 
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
<dt><b>-T</b>, <b>--type</b>=<i>STR</i></dt> 
<dd>Type of output: e.g., int16, float32, etc...</dd> 
<dt><b>--wcslinearmatrix</b>=<i>STR</i></dt> 
<dd>WCS linear matrix of output ('pc' or 'cd').</dd>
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
<dt><b>-d</b>, <b>--domain</b>=<i>STR</i></dt> 
<dd>Convolution domain: 'spatial', 'frequency'.</dd> 
<dt><b>--lastconfig</b></dt> 
<dd>Do not parse any more configuration files.</dd> 
<dt><b>--minmapsize</b>=<i>INT</i></dt> 
<dd>Min. bytes to avoid RAM automatically.</dd> 
<dt><b>-m</b>, <b>--makekernel</b>=<i>INT</i></dt> 
<dd>Make 2*INT kernel to create input image.</dd> 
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
<p>The full documentation for <b>Convolve</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Convolve</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Convolve</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
