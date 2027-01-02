---
title: "astmkcatalog(1)"
name: "astmkcatalog"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astmkcatalog/"
description: "MakeCatalog – Make a catalog from labeled input images"
---

<p>MakeCatalog – Make a catalog from labeled input images</p> <h2>SYNOPSIS</h2>
<pre><code>astmkcatalog [OPTION...] ASTRdata</code></pre><h2>DESCRIPTION</h2>
<p>MakeCatalog is part of GNU Astronomy Utilities 0.24. MakeCatalog will create a catalog from an input, labeled, and noise images.</p>
<p>For more information, please run any of the following commands. In particular the second contains a very comprehensive explanation of MakeCatalog's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>All options and their values:</dt> 
<dd>$ astmkcatalog <b>-P</b></dd> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astmkcatalog</dd> 
<dt>Full section in manual/book:</dt> 
<dd>$ info MakeCatalog</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl>
<p>MakeCatalog options:</p>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>--clumpshdu</b>=<i>STR</i></dt> 
<dd>Clump labels extension name or number.</dd> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>Extension name or number of input data.</dd> 
<dt><b>-l</b>, <b>--clumpsfile</b>=<i>FITS</i></dt> 
<dd>Dataset containing clump labels.</dd> 
<dt><b>--novalinerror</b></dt> 
<dd>Ignore pixel values when estimating errors.</dd> 
<dt><b>--sigmaclip</b>=<i>FLT</i>,FLT</dt> 
<dd>Sigma-clip column multiple and tolerance.</dd> 
<dt><b>--skyhdu</b>=<i>STR</i></dt> 
<dd>Sky image extension name or number.</dd> 
<dt><b>--stdhdu</b>=<i>STR</i></dt> 
<dd>Sky STD extension name or number.</dd> 
<dt><b>--subtractsky</b></dt> 
<dd>Subtract the Sky dataset from the values.</dd> 
<dt><b>-s</b>, <b>--insky</b>=<i>FITS</i>/FLT</dt> 
<dd>Input Sky value or file.</dd> 
<dt><b>-t</b>, <b>--instd</b>=<i>STR</i>/FLT</dt> 
<dd>Sky standard deviation value or dataset.</dd> 
<dt><b>--valueshdu</b>=<i>STR</i></dt> 
<dd>Name or number of extension containing values.</dd> 
<dt><b>--variance</b></dt> 
<dd>STD input dataset is actually variance.</dd> 
<dt><b>-v</b>, <b>--valuesfile</b>=<i>FITS</i></dt> 
<dd>Values/brightness dataset.</dd> 
<dt><b>--zeropoint</b>=<i>FLT</i></dt> 
<dd>Zeropoint magnitude of input dataset.</dd>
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
<dt><b>-Z</b>, <b>--tilesize</b>=<i>INT[</i>,INT]</dt> 
<dd>Regular tile size on dim.s (FITS order).</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-C</b>, <b>--clumpscat</b></dt> 
<dd>Make a clumps catalog also.</dd> 
<dt><b>-D</b>, <b>--dontdelete</b></dt> 
<dd>Don't delete output if it exists.</dd> 
<dt><b>--inbetweenints</b></dt> 
<dd>Keep rows (integer ids) with no labels.</dd> 
<dt><b>-K</b>, <b>--keepinputdir</b></dt> 
<dd>Keep input directory for automatic output.</dd> 
<dt><b>--meta-measures</b></dt> 
<dd>Measures on/about indiv. measures (e.g., limits).</dd> 
<dt><b>--noclumpsort</b></dt> 
<dd>Don't sort the clumps catalog by ID.</dd> 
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
<dd>Upper limit magnitude settings:</dd></dl>
<p><b>--checkuplim</b>=<i>INT[</i>,INT] Check random distribution for one label.</p>
<dl> 
<dt><b>-e</b>, <b>--envseed</b></dt> 
<dd>Use GSL_RNG_SEED environment variable for seed.</dd> 
<dt><b>--upmaskfile</b>=<i>FITS</i></dt> 
<dd>Mask image file name only for upper limit.</dd> 
<dt><b>--upmaskhdu</b>=<i>STR</i></dt> 
<dd>Mask image HDU only for upper limit.</dd> 
<dt><b>--upnsigma</b>=<i>FLT</i></dt> 
<dd>Multiple of sigma to define upperlimit.</dd> 
<dt><b>--upnum</b>=<i>INT</i></dt> 
<dd>Number of randomly positioned samples</dd> 
<dt><b>--uprange</b>=<i>INT</i>,INT</dt> 
<dd>Range of random positions (pix) around target.</dd> 
<dt><b>--upsigmaclip</b>=<i>FLT</i>,FLT</dt> 
<dd>Sigma multiple and, tolerance or number.</dd>
<dd>Settings for other columns:</dd></dl>
<dl> 
<dt><b>--frac-max</b>=<i>FLT[</i>,FLT]</dt> 
<dd>Fraction(s) in <b>--frac-max</b>* options.</dd> 
<dt><b>--spatialresolution</b>=<i>FLT</i></dt> 
<dd>Spatial resolution (for surf. brightness err).</dd>
<dd>Identifier columns</dd></dl>
<dl> 
<dt><b>--id-in-host-obj</b></dt> 
<dd>ID of clump in host object.</dd> 
<dt><b>-i</b>, <b>--ids</b></dt> 
<dd>All IDs of objects and clumps.</dd> 
<dt><b>-j</b>, <b>--host-obj-id</b></dt> 
<dd>ID of object hosting this clump.</dd> 
<dt><b>--obj-id</b></dt> 
<dd>Object label/ID.</dd>
<dd>Positional (pixel/image) measurements</dd></dl>
<dl> 
<dt><b>--area-max-val</b></dt> 
<dd>Number of pixels used in '--max-val-*'.</dd> 
<dt><b>--area-min-val</b></dt> 
<dd>Number of pixels used in '--min-val-*'.</dd> 
<dt><b>--clumps-geo-x</b></dt> 
<dd>Geometric center of all clumps in obj. (X).</dd> 
<dt><b>--clumps-geo-y</b></dt> 
<dd>Geometric center of all clumps in obj. (Y).</dd> 
<dt><b>--clumps-geo-z</b></dt> 
<dd>Geometric center of all clumps in obj. (Z).</dd> 
<dt><b>--clumps-x</b></dt> 
<dd>Flux.wht center of all clumps in obj. (X).</dd> 
<dt><b>--clumps-y</b></dt> 
<dd>Flux.wht center of all clumps in obj. (Y).</dd> 
<dt><b>--clumps-z</b></dt> 
<dd>Flux.wht center of all clumps in obj. (Z).</dd> 
<dt><b>--geo-x</b></dt> 
<dd>Geometric center in first FITS axis.</dd> 
<dt><b>--geo-y</b></dt> 
<dd>Geometric center in second FITS axis.</dd> 
<dt><b>--geo-z</b></dt> 
<dd>Geometric center in third FITS axis.</dd> 
<dt><b>--max-val-x</b></dt> 
<dd>Maximum value's X axis position.</dd> 
<dt><b>--max-val-y</b></dt> 
<dd>Maximum value's Y axis position.</dd> 
<dt><b>--max-val-z</b></dt> 
<dd>Maximum value's Z axis position</dd> 
<dt><b>--max-x</b></dt> 
<dd>Maximum X axis position.</dd> 
<dt><b>--max-y</b></dt> 
<dd>Maximum Y axis position.</dd> 
<dt><b>--max-z</b></dt> 
<dd>Maximum Z axis position.</dd> 
<dt><b>--min-val-x</b></dt> 
<dd>Minimum value's X axis position.</dd> 
<dt><b>--min-val-y</b></dt> 
<dd>Minimum value's Y axis position.</dd> 
<dt><b>--min-val-z</b></dt> 
<dd>Minimum value's Z axis position.</dd> 
<dt><b>--min-x</b></dt> 
<dd>Minimum X axis position.</dd> 
<dt><b>--min-y</b></dt> 
<dd>Minimum Y axis position.</dd> 
<dt><b>--min-z</b></dt> 
<dd>Minimum Z axis position</dd> 
<dt><b>-x</b>, <b>--x</b></dt> 
<dd>Flux weighted center in first FITS axis.</dd> 
<dt><b>-y</b>, <b>--y</b></dt> 
<dd>Flux weighted center in second FITS axis.</dd> 
<dt><b>-z</b>, <b>--z</b></dt> 
<dd>Flux weighted center in third FITS axis.</dd>
<dd>Positional (WCS) measurements</dd></dl>
<dl> 
<dt><b>--clumps-geo-w1</b></dt> 
<dd>Geometric center of all clumps in 1st WCS.</dd> 
<dt><b>--clumps-geo-w2</b></dt> 
<dd>Geometric center of all clumps in 2nd WCS.</dd> 
<dt><b>--clumps-geo-w3</b></dt> 
<dd>Geometric center of all clumps in 3rd WCS.</dd> 
<dt><b>--clumps-w1</b></dt> 
<dd>Flux.wht center of all clumps in 1st WCS.</dd> 
<dt><b>--clumps-w2</b></dt> 
<dd>Flux.wht center of all clumps in 2nd WCS.</dd> 
<dt><b>--clumps-w3</b></dt> 
<dd>Flux.wht center of all clumps in 3rd WCS.</dd> 
<dt><b>-d</b>, <b>--dec</b></dt> 
<dd>Flux weighted center declination.</dd> 
<dt><b>--geo-w1</b></dt> 
<dd>Geometric center in first WCS axis.</dd> 
<dt><b>--geo-w2</b></dt> 
<dd>Geometric center in second WCS axis.</dd> 
<dt><b>--geo-w3</b></dt> 
<dd>Geometric center in third WCS axis.</dd> 
<dt><b>-r</b>, <b>--ra</b></dt> 
<dd>Flux weighted center right ascension.</dd> 
<dt><b>--w1</b></dt> 
<dd>Flux weighted center in first WCS axis.</dd> 
<dt><b>--w2</b></dt> 
<dd>Flux weighted center in second WCS axis.</dd> 
<dt><b>--w3</b></dt> 
<dd>Flux weighted center in third WCS axis.</dd>
<dd>Brightness/magnitude (only using pixel value/error) measurements</dd></dl>
<dl> 
<dt><b>--clumps-magnitude</b></dt> 
<dd>Magnitude of all clumps in object.</dd> 
<dt><b>--clumps-sum</b></dt> 
<dd>Brightness of clumps in an object.</dd> 
<dt><b>--magnitude-error</b></dt> 
<dd>Magnitude error of objects or clumps.</dd> 
<dt><b>--maximum</b></dt> 
<dd>Maximum value (mean of top three pixels)</dd> 
<dt><b>--mean</b></dt> 
<dd>Mean of values in object/clump.</dd> 
<dt><b>--mean-error</b></dt> 
<dd>Error of the mean in object/clump.</dd> 
<dt><b>--median</b></dt> 
<dd>Median of values in object/clump.</dd> 
<dt><b>-m</b>, <b>--magnitude</b></dt> 
<dd>Total magnitude of objects or clumps.</dd> 
<dt><b>--river-max</b></dt> 
<dd>Maximum river value around clump.</dd> 
<dt><b>--river-mean</b></dt> 
<dd>Mean river value surrounding a clump.</dd> 
<dt><b>--river-min</b></dt> 
<dd>Minimum river value around clump.</dd> 
<dt><b>--river-num</b></dt> 
<dd>Number of river pixels around a clump.</dd> 
<dt><b>--sigclip-mean</b></dt> 
<dd>Mean after Sigma-clipping</dd> 
<dt><b>--sigclip-median</b></dt> 
<dd>Median after Sigma-clipping</dd> 
<dt><b>--sigclip-number</b></dt> 
<dd>Number of pixels in Sigma-clipped measurement.</dd> 
<dt><b>--sigclip-std</b></dt> 
<dd>Standard deviation after Sigma-clipping</dd> 
<dt><b>--sky</b></dt> 
<dd>Sky value (per pixel).</dd> 
<dt><b>--sky-std</b></dt> 
<dd>Sky standard deviation (per pixel).</dd> 
<dt><b>--sn</b></dt> 
<dd>Signal to noise ratio of objects or clumps.</dd> 
<dt><b>--std</b></dt> 
<dd>Standard dev. of values in object/clump.</dd> 
<dt><b>--sum</b></dt> 
<dd>Sum of pixel values in each label.</dd> 
<dt><b>--sum-error</b></dt> 
<dd>Standard deviation (error) in measuring sum.</dd> 
<dt><b>--sum-no-river</b></dt> 
<dd>Sky (not river) subtracted clump sum.</dd> 
<dt><b>--upperlimit</b></dt> 
<dd>Upper-limit value, use other options to config.</dd> 
<dt><b>--upperlimit-mag</b></dt> 
<dd>Upper-limit mag. use other options to config.</dd> 
<dt><b>--upperlimit-onesigma</b></dt> 
<dd>Upper-limit one sigma value.</dd> 
<dt><b>--upperlimit-quantile</b></dt> 
<dd>Quantile in random distribution (max 1).</dd> 
<dt><b>--upperlimit-sigma</b></dt> 
<dd>Place in random distribution (sigma multiple).</dd> 
<dt><b>--upperlimit-skew</b></dt> 
<dd>(Mean-Median)/STD of random distribution.</dd>
<dd>Surface brightness measurements (all: mag/arcsec^2)</dd></dl>
<dl> 
<dt><b>--half-max-sb</b></dt> 
<dd>Surface brightness within half the maximum.</dd> 
<dt><b>--half-sum-sb</b></dt> 
<dd>Surface brightness within <b>--halfsumarea</b>.</dd> 
<dt><b>--sb</b></dt> 
<dd>Surface brightness.</dd> 
<dt><b>--sb-error</b></dt> 
<dd>Surface brightness error from STD/VAR image.</dd> 
<dt><b>--sigclip-mean-sb</b></dt> 
<dd>Surface brightness of sigclip-mean (1 pix area).</dd> 
<dt><b>--sigclip-mean-sb-delta</b></dt> 
<dd>sigclip-mean-sb delta from sigclip'd STD.</dd> 
<dt><b>--sigclip-std-sb</b></dt> 
<dd>Surface brightness of sigclip-std (1 pix area).</dd> 
<dt><b>--upperlimit-sb</b></dt> 
<dd>Upper-limit surface brightness.</dd>
<dd>Morphology/shape (non-parametric) measurements</dd></dl>
<dl> 
<dt><b>--area</b></dt> 
<dd>Number of non-blank valued pixels.</dd> 
<dt><b>--area-arcsec2</b></dt> 
<dd>Area of labeled region in arcsec^2.</dd> 
<dt><b>--area-xy</b></dt> 
<dd>Projected area in first two dimensions.</dd> 
<dt><b>--clumps-area</b></dt> 
<dd>Non-blank area covered by clumps.</dd> 
<dt><b>--frac-max1-area</b></dt> 
<dd>Area containing 1st fraction of maximum.</dd> 
<dt><b>--frac-max1-radius</b></dt> 
<dd>Radius calculated from <b>--fracmaxarea1</b>.</dd> 
<dt><b>--frac-max1-sum</b></dt> 
<dd>Sum of pixels brighter than 1st frac. of max.</dd> 
<dt><b>--frac-max2-area</b></dt> 
<dd>Area containing 2nd fraction of maximum.</dd> 
<dt><b>--frac-max2-radius</b></dt> 
<dd>Radius calculated from <b>--fracmaxarea2</b>.</dd> 
<dt><b>--frac-max2-sum</b></dt> 
<dd>Sum of pixels brighter than 2nd frac. of max.</dd> 
<dt><b>--fwhm</b></dt> 
<dd>Full width at half max (non-parametric).</dd> 
<dt><b>--geo-area</b></dt> 
<dd>Area labled region (irrespective of value).</dd> 
<dt><b>--geo-area-xy</b></dt> 
<dd>Projected geo-area in first two dimensions.</dd> 
<dt><b>--half-max-area</b></dt> 
<dd>No. pixels valued above half the max.</dd> 
<dt><b>--half-max-radius</b></dt> 
<dd>Radius at half the maximum (non-parametric).</dd> 
<dt><b>--half-max-sum</b></dt> 
<dd>Sum of pixels above half the maximum.</dd> 
<dt><b>--half-sum-area</b></dt> 
<dd>Area containing half of <b>--brightness</b>.</dd> 
<dt><b>--half-sum-radius</b></dt> 
<dd>Radius calculated from <b>--halfsumarea</b>.</dd> 
<dt><b>--num-clumps</b></dt> 
<dd>Number of clumps in this object.</dd> 
<dt><b>--weight-area</b></dt> 
<dd>Area used for value weighted positions.</dd>
<dd>Morphology/shape (elliptical) measurements</dd></dl>
<dl> 
<dt><b>--axis-ratio</b></dt> 
<dd>Flux weighted axis ratio.</dd> 
<dt><b>--geo-axis-ratio</b></dt> 
<dd>Geometric (ignoring values, only lab) axis ratio.</dd> 
<dt><b>--geo-position-angle</b></dt> 
<dd>Geometric (ignoring values, only lab) pos. angle.</dd> 
<dt><b>--geo-semi-major</b></dt> 
<dd>Geometric RMS along major axis (ignoring value).</dd> 
<dt><b>--geo-semi-minor</b></dt> 
<dd>Geometric RMS along minor axis (ignoring value).</dd> 
<dt><b>--position-angle</b></dt> 
<dd>Flux weighted position angle.</dd> 
<dt><b>--semi-major</b></dt> 
<dd>RMS along major axis (in pixels).</dd> 
<dt><b>--semi-minor</b></dt> 
<dd>RMS along minor axis (in pixels).</dd>
<dd>Vector (multi-valued) measurements</dd></dl>
<dl> 
<dt><b>--area-in-slice</b></dt> 
<dd>[3D input] Number of labeled in each slice.</dd> 
<dt><b>--area-other-in-slice</b></dt> 
<dd>[3D input] Area of other lab. in projected area.</dd> 
<dt><b>--area-proj-in-slice</b></dt> 
<dd>[3D input] Num. voxels in '--sum-proj-in-slice'.</dd> 
<dt><b>--sum-err-in-slice</b></dt> 
<dd>[3D input] Error in '--sum-in-slice'.</dd> 
<dt><b>--sum-in-slice</b></dt> 
<dd>[3D input] Sum of values in each slice.</dd> 
<dt><b>--sum-other-err-in-slice</b></dt> 
<dd>[3D input] Area in '--sum-other-in-slice'.</dd> 
<dt><b>--sum-other-in-slice</b></dt> 
<dd>[3D input] Sum of other lab. in projected area.</dd> 
<dt><b>--sum-proj-err-in-slice</b></dt> 
<dd>[3D input] Error of '--sum-proj-in-slice'.</dd> 
<dt><b>--sum-proj-in-slice</b></dt> 
<dd>[3D input] Sum of projected area in each slice.</dd>
<dd>Metameasurements (e.g., limits):</dd></dl>
<dl> 
<dt><b>--cnl-check</b></dt> 
<dd>Table as extra HDU in output with all matches.</dd> 
<dt><b>--cnl-with-objects</b></dt> 
<dd>Use objects for confusion limit, not clumps.</dd> 
<dt><b>--nml-area</b>=<i>FLT</i></dt> 
<dd>Noise-based mag. lim area (in arcsec^2).</dd> 
<dt><b>--nml-sigma</b>=<i>FLT</i></dt> 
<dd>Noise-based mag. lim multip. of Sky STD.</dd> 
<dt><b>--sbl-area</b>=<i>FLT</i></dt> 
<dd>Surf. bright. limit area (in arcseconds^2).</dd> 
<dt><b>--sbl-sigma</b>=<i>FLT</i></dt> 
<dd>Surf. bright. limit multiple of Sky STD.</dd>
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
<p>The full documentation for <b>MakeCatalog</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>MakeCatalog</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info MakeCatalog</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
