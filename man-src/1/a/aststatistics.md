---
title: "aststatistics(1)"
name: "aststatistics"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aststatistics/"
description: "Statistics – calculate statistics of a dataset"
---

<p>Statistics – calculate statistics of a dataset</p> <h2>SYNOPSIS</h2>
<pre><code>aststatistics [OPTION...] ASTRdata</code></pre><h2>DESCRIPTION</h2>
<p>Statistics is part of GNU Astronomy Utilities 0.24. Statistics will do statistical analysis on the input dataset (table column or image). All blank pixels or pixels outside of the given range are ignored. You can either directly ask for certain statistics in one line/row as shown below with the same order as requested, or get tables of different statistical measures like the histogram, cumulative frequency style and etc. If no particular statistic is requested, some basic information about the dataset is printed on the command-line.</p>
<p>For more information, please run any of the following commands. In particular the second contains a very comprehensive explanation of Statistics's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>All options and their values:</dt> 
<dd>$ aststatistics <b>-P</b></dd> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info aststatistics</dd> 
<dt>Full section in manual/book:</dt> 
<dd>$ info Statistics</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl>
<p>Statistics options:</p>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-c</b>, <b>--column</b>=<i>STR</i></dt> 
<dd>Column number (counting from 1) or search string.</dd> 
<dt><b>--greaterequal2</b>=<i>FLT</i></dt> 
<dd>Upper range of 2nd dim in 2D histograms.</dd> 
<dt><b>-g</b>, <b>--greaterequal</b>=<i>FLT</i></dt> 
<dd>Only use values greater-equal than this.</dd> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>Extension name or number of input data.</dd> 
<dt><b>-I</b>, <b>--ignorecase</b></dt> 
<dd>Ignore case in matching/searching columns.</dd> 
<dt><b>--lessthan2</b>=<i>FLT</i></dt> 
<dd>Lower range of 2nd dim in 2D histograms.</dd> 
<dt><b>-l</b>, <b>--lessthan</b>=<i>FLT</i></dt> 
<dd>Only use values less than this.</dd> 
<dt><b>-Q</b>, <b>--qrange</b>=<i>FLT[</i>,FLT]</dt> 
<dd>Quantile range: one (from Q to 1-Q) or two.</dd> 
<dt><b>--searchin</b>=<i>STR</i></dt> 
<dd>Select column(s): 'name', 'unit', 'comment'.</dd> 
<dt><b>--stdintimeout</b>=<i>INT</i></dt> 
<dd>Micro-seconds to wait for standard input.</dd>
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
<dt><b>-i</b>, <b>--interpolate</b></dt> 
<dd>Interpolate over blank tiles to fill them.</dd>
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
<dd>Single value measurements</dd></dl>
<dl> 
<dt><b>--concentration</b>=<i>FLT[</i>,...]</dt> 
<dd>Uniform dist: 1.0; higher: concentrated.</dd> 
<dt><b>-d</b>, <b>--std</b></dt> 
<dd>Standad deviation.</dd> 
<dt><b>-E</b>, <b>--median</b></dt> 
<dd>Median.</dd> 
<dt><b>--mad</b></dt> 
<dd>Median absolute deviation.</dd> 
<dt><b>--madclip-mad</b></dt> 
<dd>MAD-clipped Median Absolute Deviation.</dd> 
<dt><b>--madclip-mean</b></dt> 
<dd>MAD-clipped mean.</dd> 
<dt><b>--madclip-median</b></dt> 
<dd>MAD-clipped median.</dd> 
<dt><b>--madclip-number</b></dt> 
<dd>Number of elements after MAD-clipping.</dd> 
<dt><b>--madclip-std</b></dt> 
<dd>MAD-clipped standard deviation.</dd> 
<dt><b>--maximum</b></dt> 
<dd>Maximum.</dd> 
<dt><b>--minimum</b></dt> 
<dd>Minimum.</dd> 
<dt><b>--modequant</b></dt> 
<dd>Mode quantile (see <b>--mode</b>)</dd> 
<dt><b>--modesym</b></dt> 
<dd>Mode symmetricity (see <b>--mode</b>).</dd> 
<dt><b>--modesymvalue</b></dt> 
<dd>Value at mode symmetricity (see <b>--mode</b>).</dd> 
<dt><b>-m</b>, <b>--mean</b></dt> 
<dd>Mean.</dd> 
<dt><b>--number</b></dt> 
<dd>Number (non-blank).</dd> 
<dt><b>-O</b>, <b>--mode</b></dt> 
<dd>Mode (Appendix C of arXiv:1505.01664).</dd> 
<dt><b>--quantfunc</b>=<i>FLT[</i>,...]</dt> 
<dd>Quantile function (multiple values acceptable).</dd> 
<dt><b>--quantofmean</b></dt> 
<dd>Quantile of the mean.</dd> 
<dt><b>--sigclip-mad</b></dt> 
<dd>Sigma-clipped Median Absolute Deviation.</dd> 
<dt><b>--sigclip-mean</b></dt> 
<dd>Sigma-clipped mean.</dd> 
<dt><b>--sigclip-median</b></dt> 
<dd>Sigma-clipped median.</dd> 
<dt><b>--sigclip-number</b></dt> 
<dd>Number of elements after sigma-clipping.</dd> 
<dt><b>--sigclip-std</b></dt> 
<dd>Sigma-clipped standard deviation.</dd> 
<dt><b>--sum</b></dt> 
<dd>Sum.</dd> 
<dt><b>-u</b>, <b>--quantile</b>=<i>FLT[</i>,...]</dt> 
<dd>Quantile (multiple values acceptable).</dd>
<dd>Particular calculation</dd></dl>
<dl> 
<dt><b>--asciicfp</b></dt> 
<dd>Print an ASCII cumulative frequency plot.</dd> 
<dt><b>-A</b>, <b>--asciihist</b></dt> 
<dd>Print an ASCII histogram.</dd> 
<dt><b>-C</b>, <b>--cumulative</b></dt> 
<dd>Save the cumulative frequency plot in output.</dd> 
<dt><b>--histogram2d</b>=<i>STR</i></dt> 
<dd>2D histogram (as 'table' or 'image').</dd> 
<dt><b>-H</b>, <b>--histogram</b></dt> 
<dd>Save the histogram in output.</dd> 
<dt><b>--madclip</b></dt> 
<dd>Overall MAD-clipping (see '--mclipparams')</dd> 
<dt><b>--mirror</b>=<i>FLT</i></dt> 
<dd>Save the histogram and CFP of the mirror dist.</dd> 
<dt><b>-R</b>, <b>--contour</b>=<i>STR</i></dt> 
<dd>Contour levels, save in PGFPlots format.</dd> 
<dt><b>-s</b>, <b>--sigmaclip</b></dt> 
<dd>Overall sigma-clipping (see '--sclipparams')</dd> 
<dt><b>-t</b>, <b>--ontile</b></dt> 
<dd>Single values on separate tiles, not full input.</dd> 
<dt><b>-y</b>, <b>--sky</b></dt> 
<dd>Find the Sky and its STD over the tessellation.</dd>
<dd>Sky and Sky STD settings</dd></dl>
<dl> 
<dt><b>-a</b>, <b>--outliernumngb</b>=<i>INT</i></dt> 
<dd>Num neighboring tiles to look for outlier.</dd> 
<dt><b>--checksky</b></dt> 
<dd>Store steps in '_sky_steps.fits' file.</dd> 
<dt><b>--checkskynointerp</b></dt> 
<dd>Similar to <b>--checksky</b>, stops at interpolation.</dd> 
<dt><b>--ignoreblankintiles</b></dt> 
<dd>Don't write input's blanks in the tiled output.</dd> 
<dt><b>--khdu</b>=<i>STR</i></dt> 
<dd>HDU/extension name or number of kernel.</dd> 
<dt><b>-k</b>, <b>--kernel</b>=<i>FITS</i></dt> 
<dd>File name of kernel to convolve input.</dd> 
<dt><b>--mclipparams</b>=<i>FLT</i>,FLT</dt> 
<dd>MAD clip: Multiple, and tolerance/number.</dd> 
<dt><b>--meanmedqdiff</b>=<i>FLT</i></dt> 
<dd>Max. mode and median quantile diff. per tile.</dd> 
<dt><b>--mirrordist</b>=<i>FLT</i></dt> 
<dd>Max. distance (error multip.) to find mode.</dd>
</dl>
<p><b>--outliersclip</b>=<i>FLT</i>,FLT Sigma-clip params for qthresh outliers.</p>
<dl> 
<dt><b>--outliersigma</b>=<i>FLT</i></dt> 
<dd>Multiple of sigma to define outliers.</dd> 
<dt><b>--sclipparams</b>=<i>FLT</i>,FLT</dt> 
<dd>Sigma clip: Multiple, and tolerance/number.</dd> 
<dt><b>--smoothwidth</b>=<i>INT</i></dt> 
<dd>Sky: flat kernel width to smooth interpolated.</dd>
<dd>Histogram and CFP settings</dd></dl>
<dl> 
<dt><b>--asciiheight</b>=<i>INT</i></dt> 
<dd>Height of ASCII histogram or CFP plots.</dd> 
<dt><b>--manualbinrange</b></dt> 
<dd>Set min/max of bins manually, not from data.</dd> 
<dt><b>--maxbinone</b></dt> 
<dd>Scale such that the maximum bin has value of one.</dd> 
<dt><b>--numasciibins</b>=<i>INT</i></dt> 
<dd>No. of bins in ASCII histogram or CFP plots.</dd> 
<dt><b>--numbins</b>=<i>INT</i></dt> 
<dd>No. of bins in histogram or CFP tables.</dd> 
<dt><b>--numbins2</b>=<i>INT</i></dt> 
<dd>No. of bins in second-dim of 2D histogram.</dd> 
<dt><b>-n</b>, <b>--normalize</b></dt> 
<dd>Set sum of all bins to 1.</dd> 
<dt><b>--onebinstart</b>=<i>FLT</i></dt> 
<dd>Shift bins so one bin starts on this value.</dd> 
<dt><b>--onebinstart2</b>=<i>FLT</i></dt> 
<dd>Similar to <b>--onebinstart</b>, for 2D histogram</dd>
<dd>Fitting (1 and 2 dimensional)</dd></dl>
<dl> 
<dt><b>--fitestimate</b>=<i>STR</i>/FLT</dt> 
<dd>Estimate fitted func. (number, file or 'self').</dd> 
<dt><b>--fitestimatecol</b>=<i>STR</i>/INT</dt> 
<dd>Column containing the <b>--fitestimate</b> values.</dd> 
<dt><b>--fitestimatehdu</b>=<i>STR</i>/INT</dt> 
<dd>HDU containing the <b>--fitestimate</b> values.</dd> 
<dt><b>--fitrobust</b>=<i>STR</i></dt> 
<dd>The robust function name to use.</dd> 
<dt><b>--fitweight</b>=<i>STR</i></dt> 
<dd>Input weight: 'std', 'var' or 'inv-variance'.</dd> 
<dt><b>-f</b>, <b>--fit</b>=<i>STR</i></dt> 
<dd>Type of fitting: 'linear', 'linear-weighted', 'linear-no-constant', 'linear-no-constant-weighted', 'polynomial', 'polynomial-weighted', 'polynomial-robust'.</dd> 
<dt><b>-p</b>, <b>--fitmaxpower</b>=<i>INT</i></dt> 
<dd>Maximum power in polynomial to fit.</dd>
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
<p>The full documentation for <b>Statistics</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Statistics</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Statistics</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
