---
title: "astwarp(1)"
name: "astwarp"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astwarp/"
description: "Warp – warp (transform) input dataset"
---

<p>Warp – warp (transform) input dataset</p> <h2>SYNOPSIS</h2>
<pre><code>astwarp [OPTION...] ASTRdata</code></pre><h2>DESCRIPTION</h2>
<p>Warp is part of GNU Astronomy Utilities 0.24. Warp will resample the pixel grid of an input image. By default (if no special linear warping is requested), it will align the image to the WCS coordinates in anyand remove any possible distortion. Linear warping (like '--rotate' or '--scale') should be explicitly requested with the options under the &quot;Linear warps&quot; group below.</p>
<p>For more information, please run any of the following commands. In particular the second contains a very comprehensive explanation of Warp's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>All options and their values:</dt> 
<dd>$ astwarp <b>-P</b></dd> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astwarp</dd> 
<dt>Full section in manual/book:</dt> 
<dd>$ info Warp</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl>
<p>Warp options:</p>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>--hendwcs</b>=<i>INT</i></dt> 
<dd>Header keyword number to end reading WCS.</dd> 
<dt><b>--hstartwcs</b>=<i>INT</i></dt> 
<dd>Header keyword number to start reading WCS.</dd> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>Extension name or number of input data.</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-C</b>, <b>--coveredfrac</b>=<i>FLT</i></dt> 
<dd>Acceptable fraction of output pixel covered.</dd> 
<dt><b>-D</b>, <b>--dontdelete</b></dt> 
<dd>Don't delete output if it exists.</dd> 
<dt><b>-k</b>, <b>--keepwcs</b></dt> 
<dd>Do not apply warp to input's WCS</dd> 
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
<dt><b>-T</b>, <b>--type</b>=<i>STR</i></dt> 
<dd>Type of output: e.g., int16, float32, etc...</dd> 
<dt><b>--wcslinearmatrix</b>=<i>STR</i></dt> 
<dd>WCS linear matrix of output ('pc' or 'cd').</dd>
<dd>Align with WCS coordinates (correcting distortion, default mode)</dd></dl>
<dl> 
<dt><b>--checkmaxfrac</b></dt> 
<dd>Moire pattern: Max.frac. input pixels on output.</dd> 
<dt><b>--ctype</b>=<i>STR[</i>,STR]</dt> 
<dd>FITS standard CTYPE value (e.g., 'RA---TAN').</dd> 
<dt><b>-c</b>, <b>--center</b>=<i>FLT</i>,FLT</dt> 
<dd>Center coordinate of the output image in RA,DEC.</dd> 
<dt><b>--edgesampling</b>=<i>INT</i></dt> 
<dd>Number of extra samplings in pixel sides.</dd> 
<dt><b>-G</b>, <b>--gridfile</b>=<i>FITS</i></dt> 
<dd>File to use for output grid.</dd> 
<dt><b>-H</b>, <b>--gridhdu</b>=<i>STR</i></dt> 
<dd>HDU/extension to use for output grid.</dd>
</dl>
<p><b>--widthinpix</b> <b>--width</b> is in pixels, not in WCS coordinates.</p>
<dl> 
<dt><b>-w</b>, <b>--width</b>=<i>INT</i>,INT</dt> 
<dd>Output image size in both dimensions.</dd> 
<dt><b>-x</b>, <b>--cdelt</b>=<i>FLT[</i>,FLT]</dt> 
<dd>Pixel scale of output (usually degrees/pixel).</dd>
<dd>Linear warps (must be called explicitly on command-line)</dd></dl>
<dl> 
<dt><b>--centeroncorner</b></dt> 
<dd>Center of coordinates on first pixel corner.</dd> 
<dt><b>-e</b>, <b>--shear</b>=<i>FLT[</i>,FLT]</dt> 
<dd>Shear along the given axis(es).</dd> 
<dt><b>-f</b>, <b>--flip</b>=<i>INT[</i>,INT]</dt> 
<dd>Flip along the given axis(es).</dd> 
<dt><b>-m</b>, <b>--matrix</b>=<i>STR</i></dt> 
<dd>Raw transformation matrix, highest priority.</dd> 
<dt><b>-p</b>, <b>--project</b>=<i>FLT[</i>,FLT]</dt> 
<dd>Project along the given axis(es).</dd> 
<dt><b>-r</b>, <b>--rotate</b>=<i>FLT</i></dt> 
<dd>Rotate by the given angle in degrees.</dd> 
<dt><b>-s</b>, <b>--scale</b>=<i>FLT[</i>,FLT]</dt> 
<dd>Scale along the given axis(es).</dd> 
<dt><b>-t</b>, <b>--translate</b>=<i>FLT[</i>,FLT]</dt> 
<dd>Translate along the given axis(es).</dd>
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
<p>Written/developed by Mohammad Akhlaghi and Pedram Ashofteh-Ardakani</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>Warp</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Warp</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Warp</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
