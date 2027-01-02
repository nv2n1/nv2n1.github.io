---
title: "astmkprof(1)"
name: "astmkprof"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astmkprof/"
description: "MakeProfiles – make standard 2D profiles on an image"
---

<p>MakeProfiles – make standard 2D profiles on an image</p> <h2>SYNOPSIS</h2>
<pre><code>astmkprof [OPTION...] [Options] [Catalog]</code></pre><h2>DESCRIPTION</h2>
<p>MakeProfiles is part of GNU Astronomy Utilities 0.24. MakeProfiles will create a FITS image containing any number of mock astronomical profiles based on an input catalog. All the profiles will be built from the center outwards. First by Monte Carlo integration, then using the central pixel position. The tolerance level specifies when the switch will occur.</p>
<p>For more information, please run any of the following commands. In particular the second contains a very comprehensive explanation of MakeProfiles's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>All options and their values:</dt> 
<dd>$ astmkprof <b>-P</b></dd> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astmkprof</dd> 
<dt>Full section in manual/book:</dt> 
<dd>$ info MakeProfiles</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl>
<p>MakeProfiles options:</p>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-B</b>, <b>--backhdu</b>=<i>INT</i>/STR</dt> 
<dd>HDU of background image.</dd> 
<dt><b>--customimg</b>=<i>FITS</i></dt> 
<dd>Image file for 'custom-img' profile.</dd>
</dl>
<p><b>--customimghdu</b>=<i>INT</i>/STR HDU of image given to '--customimg'.</p>
<p><b>--customtable</b>=<i>FITS</i>/TXT File for 'custom-prof' profile.</p>
<dl> 
<dt><b>--customtablehdu</b>=<i>INT</i>/STR</dt> 
<dd>HDU of table given to '--customtable'.</dd> 
<dt><b>-C</b>, <b>--clearcanvas</b></dt> 
<dd>All pixels in background image read as zero.</dd> 
<dt><b>-E</b>, <b>--kernel</b>=<i>STR</i></dt> 
<dd>Parameters to only build one kernel.</dd> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>Input catalog HDU name or number (if FITS).</dd> 
<dt><b>-I</b>, <b>--ignorecase</b></dt> 
<dd>Ignore case in matching/searching columns.</dd> 
<dt><b>-k</b>, <b>--background</b>=<i>FITS</i></dt> 
<dd>A background image to make the profiles on.</dd> 
<dt><b>--searchin</b>=<i>STR</i></dt> 
<dd>Select column(s): 'name', 'unit', 'comment'.</dd> 
<dt><b>--stdintimeout</b>=<i>INT</i></dt> 
<dd>Micro-seconds to wait for standard input.</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-D</b>, <b>--dontdelete</b></dt> 
<dd>Don't delete output if it exists.</dd> 
<dt><b>-i</b>, <b>--individual</b></dt> 
<dd>Build all profiles separately.</dd> 
<dt><b>-K</b>, <b>--keepinputdir</b></dt> 
<dd>Keep input directory for automatic output.</dd> 
<dt><b>-m</b>, <b>--nomerged</b></dt> 
<dd>Do not create a merged image of all profiles.</dd> 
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
<dt><b>--psfinimg</b></dt> 
<dd>PSF profiles made with all in output image.</dd> 
<dt><b>-s</b>, <b>--oversample</b>=<i>INT</i></dt> 
<dd>Scale of oversampling (&gt;0 and odd).</dd> 
<dt><b>-T</b>, <b>--type</b>=<i>STR</i></dt> 
<dd>Type of output: e.g., int16, float32, etc...</dd> 
<dt><b>--wcslinearmatrix</b>=<i>STR</i></dt> 
<dd>WCS linear matrix of output ('pc' or 'cd').</dd> 
<dt><b>-x</b>, <b>--mergedsize</b>=<i>INT[</i>,INT,...]</dt> 
<dd>Merged image size along each dimension.</dd>
<dd>Profiles:</dd></dl>
<dl> 
<dt><b>-c</b>, <b>--prepforconv</b></dt> 
<dd>Shift and expand based on first catalog PSF.</dd> 
<dt><b>-e</b>, <b>--envseed</b></dt> 
<dd>Use GSL_RNG_SEED environment variable for seed.</dd> 
<dt><b>-f</b>, <b>--mforflatpix</b></dt> 
<dd>mcol is flat pixel value (when fcol is 5 or 6)</dd> 
<dt><b>--magatpeak</b></dt> 
<dd>Magnitude is for peak pixel, not full profile.</dd> 
<dt><b>--mcolissum</b></dt> 
<dd>mcol is total sum, not magnitude.</dd> 
<dt><b>--mcolnocustimg</b></dt> 
<dd>Ignore value of mcol in 'custom-img'.</dd> 
<dt><b>--mcolnocustprof</b></dt> 
<dd>Ignore value of mcol in 'custom-prof'.</dd> 
<dt><b>--mode</b>=<i>STR</i></dt> 
<dd>Mode of '--ccol': 'img' or 'wcs'.</dd> 
<dt><b>-p</b>, <b>--tunitinp</b></dt> 
<dd>Truncation is in units of pixels, not radius.</dd> 
<dt><b>-r</b>, <b>--numrandom</b>=<i>INT</i></dt> 
<dd>No. of random points in Monte Carlo integ.</dd> 
<dt><b>-R</b>, <b>--replace</b></dt> 
<dd>Replace overlapping profile pixels, don't add.</dd> 
<dt><b>-t</b>, <b>--tolerance</b>=<i>FLT</i></dt> 
<dd>Tolerance to switch to less accurate method.</dd> 
<dt><b>-w</b>, <b>--circumwidth</b>=<i>FLT</i></dt> 
<dd>Width of circumference (inward) profiles</dd> 
<dt><b>-X</b>, <b>--shift</b>=<i>INT[</i>, ...]</dt> 
<dd>Shift profile centers in output image.</dd> 
<dt><b>-z</b>, <b>--zeropoint</b>=<i>FLT</i></dt> 
<dd>Magnitude zero point.</dd>
<dd>Columns, by info (see '--searchin'), or number (starting from 1):</dd></dl>
<dl> 
<dt><b>--ccol</b>=<i>STR</i>/INT</dt> 
<dd>Coordinate columns (one call for each dim.).</dd> 
<dt><b>--fcol</b>=<i>STR</i>/INT</dt> 
<dd>sersic (1), moffat (2), gaussian (3), point (4), flat (5), circumference (6), distance (7), custom-prof (8), azimuth (9), custom-img (10).</dd> 
<dt><b>--mcol</b>=<i>STR</i>/INT</dt> 
<dd>Magnitude.</dd> 
<dt><b>--ncol</b>=<i>STR</i>/INT</dt> 
<dd>Sersic index or Moffat beta.</dd> 
<dt><b>--p2col</b>=<i>STR</i>/INT</dt> 
<dd>Second Euler angle (X-Z-X order).</dd> 
<dt><b>--p3col</b>=<i>STR</i>/INT</dt> 
<dd>Third Euler angle (X-Z-X order).</dd> 
<dt><b>--pcol</b>=<i>STR</i>/INT</dt> 
<dd>Position angle (3D: first X-Z-X Euler angle).</dd> 
<dt><b>--q2col</b>=<i>STR</i>/INT</dt> 
<dd>Axis ratio (major/dim3 in 3D).</dd> 
<dt><b>--qcol</b>=<i>STR</i>/INT</dt> 
<dd>Axis ratio (major/dim2 in 3D).</dd> 
<dt><b>--rcol</b>=<i>STR</i>/INT</dt> 
<dd>Effective radius or FWHM in pixels.</dd> 
<dt><b>--tcol</b>=<i>STR</i>/INT</dt> 
<dd>Truncation in units of <b>--rcol</b>.</dd>
<dd>WCS parameters:</dd></dl>
<dl> 
<dt><b>--cdelt</b>=<i>FLT[</i>, ...]</dt> 
<dd>Resolution in each dimension.</dd> 
<dt><b>--crpix</b>=<i>FLT[</i>, ...]</dt> 
<dd>Pixel coordinates of reference point.</dd> 
<dt><b>--crval</b>=<i>FLT[</i>, ...]</dt> 
<dd>WCS coordinates of reference point.</dd> 
<dt><b>--ctype</b>=<i>STR[</i>, ... ]</dt> 
<dd>One of FITS standard WCS types.</dd> 
<dt><b>--cunit</b>=<i>STR[</i>, ... ]</dt> 
<dd>Units of the WCS coordinates (e.g., 'deg').</dd> 
<dt><b>--pc</b>=<i>FLT[</i>, ...]</dt> 
<dd>WCS rotation matrix (all elements).</dd>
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
<p>The full documentation for <b>MakeProfiles</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>MakeProfiles</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info MakeProfiles</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
