---
title: "astnoisechisel(1)"
name: "astnoisechisel"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astnoisechisel/"
description: "NoiseChisel – detect signal in a noisy image"
---

<p>NoiseChisel – detect signal in a noisy image</p> <h2>SYNOPSIS</h2>
<pre><code>astnoisechisel [OPTION...] ASTRdata</code></pre><h2>DESCRIPTION</h2>
<p>NoiseChisel is part of GNU Astronomy Utilities 0.24. NoiseChisel Detects and segments signal that is deeply burried in noise. It employs a noise-based detection and segmentation method enabling it to be very resilient to the rich diversity of shapes in astronomical targets.</p>
<p>For more information, please run any of the following commands. In particular the second contains a very comprehensive explanation of NoiseChisel's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>All options and their values:</dt> 
<dd>$ astnoisechisel <b>-P</b></dd> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astnoisechisel</dd> 
<dt>Full section in manual/book:</dt> 
<dd>$ info NoiseChisel</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl>
<p>NoiseChisel options:</p>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>--chdu</b>=<i>STR</i></dt> 
<dd>HDU/extension of convolved image in file.</dd> 
<dt><b>--convolved</b>=<i>FITS</i></dt> 
<dd>Convolved image file to avoid convolution.</dd> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>Extension name or number of input data.</dd> 
<dt><b>--khdu</b>=<i>STR</i></dt> 
<dd>HDU containing kernel image.</dd> 
<dt><b>-k</b>, <b>--kernel</b>=<i>FITS</i></dt> 
<dd>Filename of kernel to convolve with input</dd> 
<dt><b>--whdu</b>=<i>STR</i></dt> 
<dd>HDU containing wide kernel image.</dd> 
<dt><b>-w</b>, <b>--widekernel</b>=<i>FITS</i></dt> 
<dd>Filename of wider kernel for better qthresh</dd>
<dd>Tessellation (tile grid):</dd></dl>
<dl> 
<dt><b>--checktiles</b></dt> 
<dd>Tile IDs in an image, the size of input.</dd> 
<dt><b>-F</b>, <b>--remainderfrac</b>=<i>FLT</i></dt> 
<dd>Fraction of remainder to split last tile.</dd> 
<dt><b>--interpmetric</b>=<i>STR</i></dt> 
<dd>Interpolation metric (radial, manhattan).</dd> 
<dt><b>--interpnumngb</b>=<i>INT</i></dt> 
<dd>No. of neighbors to use for interpolation.</dd> 
<dt><b>--interponlyblank</b></dt> 
<dd>Only interpolate over the blank tiles.</dd> 
<dt><b>-L</b>, <b>--largetilesize</b>=<i>INT[</i>,INT]</dt> 
<dd>Sim. to <b>--tilesize</b>, but for larger tiles.</dd>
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
<dt><b>-D</b>, <b>--dontdelete</b></dt> 
<dd>Don't delete output if it exists.</dd> 
<dt><b>--ignoreblankintiles</b></dt> 
<dd>Don't write input's blanks in tiled output.</dd> 
<dt><b>-K</b>, <b>--keepinputdir</b></dt> 
<dd>Keep input directory for automatic output.</dd> 
<dt><b>-l</b>, <b>--label</b></dt> 
<dd>Label/count detected pixels that are connected.</dd> 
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
<dt><b>--rawoutput</b></dt> 
<dd>Output only detection labels &amp; 1-elem/tile grid.</dd> 
<dt><b>--tableformat</b>=<i>STR</i></dt> 
<dd>'txt', 'fits-ascii', 'fits-binary'.</dd> 
<dt><b>--wcslinearmatrix</b>=<i>STR</i></dt> 
<dd>WCS linear matrix of output ('pc' or 'cd').</dd>
<dd>Detection:</dd></dl>
<dl> 
<dt><b>-a</b>, <b>--outliernumngb</b>=<i>INT</i></dt> 
<dd>Num neighboring tiles to look for outlier.</dd> 
<dt><b>--blankasforeground</b></dt> 
<dd>Blanks are foreground in erosion and opening.</dd> 
<dt><b>-B</b>, <b>--minskyfrac</b>=<i>FLT</i></dt> 
<dd>Min. fraction of undetected area in tile.</dd> 
<dt><b>--checkdetection</b></dt> 
<dd>Save all the detection steps to a file.</dd> 
<dt><b>--checkdetsky</b></dt> 
<dd>Save Sky value estimation for pseudo-dets.</dd> 
<dt><b>--checkqthresh</b></dt> 
<dd>Save quantile threshold estimation in file.</dd> 
<dt><b>--checksky</b></dt> 
<dd>Final sky and its STD steps in a file.</dd> 
<dt><b>--checksn</b></dt> 
<dd>Save pseudo-detection S/N values to a file.</dd> 
<dt><b>--cleangrowndet</b></dt> 
<dd>Remove small S/N grown detections.</dd> 
<dt><b>-c</b>, <b>--snquant</b>=<i>FLT</i></dt> 
<dd>Quantile in pseudo-det. to define true.</dd> 
<dt><b>--detgrowmaxholesize</b>=<i>INT</i></dt> 
<dd>Max. area of holes after growth to fill.</dd> 
<dt><b>--dopening</b>=<i>INT</i></dt> 
<dd>Depth of opening after dthresh.</dd> 
<dt><b>--dopeningngb</b>=<i>INT</i></dt> 
<dd>4 or 8 connectivity for dthresh opening.</dd> 
<dt><b>-d</b>, <b>--detgrowquant</b>=<i>FLT</i></dt> 
<dd>Minimum quant. to expand true detections.</dd> 
<dt><b>--erodengb</b>=<i>INT</i></dt> 
<dd>Connectivity in erosion (number of ngbs).</dd> 
<dt><b>-e</b>, <b>--erode</b>=<i>INT</i></dt> 
<dd>Number of erosions after thresholding.</dd> 
<dt><b>--holengb</b>=<i>INT</i></dt> 
<dd>4 or 8 connectivity for filling holes.</dd> 
<dt><b>--minnumfalse</b>=<i>INT</i></dt> 
<dd>Minimum number for S/N estimation.</dd> 
<dt><b>-m</b>, <b>--snminarea</b>=<i>INT</i></dt> 
<dd>Min. pseudo-detection area for S/N dist.</dd> 
<dt><b>--noerodequant</b>=<i>FLT</i></dt> 
<dd>Quantile for no erosion.</dd> 
<dt><b>--openingngb</b>=<i>INT</i></dt> 
<dd>Connectivity in opening (number of ngbs).</dd>
</dl>
<p><b>--outliersclip</b>=<i>FLT</i>,FLT Sigma-clip params for qthresh outliers.</p>
<dl> 
<dt><b>--outliersigma</b>=<i>FLT</i></dt> 
<dd>Multiple of sigma to define outliers.</dd> 
<dt><b>--pseudoconcomp</b>=<i>INT</i></dt> 
<dd>4 or 8 neighbors for labeling pseudo-dets.</dd> 
<dt><b>-p</b>, <b>--opening</b>=<i>INT</i></dt> 
<dd>Depth of opening after erosion.</dd> 
<dt><b>-Q</b>, <b>--meanmedqdiff</b>=<i>FLT</i></dt> 
<dd>Max. mean and median quant diff. per tile.</dd> 
<dt><b>-R</b>, <b>--dthresh</b>=<i>FLT</i></dt> 
<dd>Sigma threshold for Pseudo-detections.</dd> 
<dt><b>--skyfracnoblank</b></dt> 
<dd>No blanks in tile undetected frac. (minskyfrac).</dd> 
<dt><b>--smoothwidth</b>=<i>INT</i></dt> 
<dd>Flat kernel width to smooth interpolated.</dd> 
<dt><b>--snthresh</b>=<i>FLT</i></dt> 
<dd>Manually input pseudo-det S/N threshold.</dd> 
<dt><b>-s</b>, <b>--sigmaclip</b>=<i>FLT</i>,FLT</dt> 
<dd>Sigma multiple and, tolerance or number.</dd> 
<dt><b>-t</b>, <b>--qthresh</b>=<i>FLT</i></dt> 
<dd>Quantile threshold on convolved image.</dd>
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
<dt><b>-C</b>, <b>--continueaftercheck</b></dt> 
<dd>Continue processing after checks.</dd> 
<dt><b>--lastconfig</b></dt> 
<dd>Do not parse any more configuration files.</dd> 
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
<p>The full documentation for <b>NoiseChisel</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>NoiseChisel</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info NoiseChisel</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
