---
title: "astsegment(1)"
name: "astsegment"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astsegment/"
description: "Segment – segmentation based on signal structure"
---

<p>Segment – segmentation based on signal structure</p> <h2>SYNOPSIS</h2>
<pre><code>astsegment [OPTION...] ASTRdata</code></pre><h2>DESCRIPTION</h2>
<p>Segment is part of GNU Astronomy Utilities 0.24. Segment will segment an initially labeled region based on structure with the signal. It will first find true clumps (local maxima), estimate which ones have strong connections, and then grow them to cover the full area of each detection.</p>
<p>For more information, please run any of the following commands. In particular the second contains a very comprehensive explanation of Segment's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>All options and their values:</dt> 
<dd>$ astsegment <b>-P</b></dd> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astsegment</dd> 
<dt>Full section in manual/book:</dt> 
<dd>$ info Segment</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl>
<p>Segment options:</p>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>--chdu</b>=<i>STR</i></dt> 
<dd>HDU/extension of convolved image in file.</dd> 
<dt><b>--convolved</b>=<i>FITS</i></dt> 
<dd>Convolved image file to avoid convolution.</dd> 
<dt><b>--dhdu</b>=<i>STR</i></dt> 
<dd>HDU containing detection image.</dd> 
<dt><b>-d</b>, <b>--detection</b>=<i>FITS</i></dt> 
<dd>Filename of detection image (to segment).</dd> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>HDU containing values (science image).</dd> 
<dt><b>--khdu</b>=<i>STR</i></dt> 
<dd>HDU containing kernel image.</dd> 
<dt><b>-k</b>, <b>--kernel</b>=<i>FITS</i></dt> 
<dd>Filename of kernel to convolve with input.</dd> 
<dt><b>--sky</b>=<i>STR</i>/FLT</dt> 
<dd>Filename of Sky values image to subtract.</dd> 
<dt><b>--skyhdu</b>=<i>STR</i></dt> 
<dd>HDU containing Sky value to subtract.</dd> 
<dt><b>--std</b>=<i>STR</i>/FLT</dt> 
<dd>Filename of Sky standard deviation.</dd> 
<dt><b>--stdhdu</b>=<i>STR</i></dt> 
<dd>HDU containing Sky standard deviation.</dd> 
<dt><b>--variance</b></dt> 
<dd>STD input is actually variance.</dd>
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
<dt><b>-K</b>, <b>--keepinputdir</b></dt> 
<dd>Keep input directory for automatic output.</dd> 
<dt><b>--noobjects</b></dt> 
<dd>Finish with true clumps, don't create objects.</dd> 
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
<dd>Output contains only CLUMPS and/or OBJECTS HDUs.</dd> 
<dt><b>--tableformat</b>=<i>STR</i></dt> 
<dd>'txt', 'fits-ascii', 'fits-binary'.</dd> 
<dt><b>--wcslinearmatrix</b>=<i>STR</i></dt> 
<dd>WCS linear matrix of output ('pc' or 'cd').</dd>
<dd>Segmentation:</dd></dl>
<dl> 
<dt><b>-B</b>, <b>--minskyfrac</b>=<i>FLT</i></dt> 
<dd>Min. fraction of undetected area in tile.</dd> 
<dt><b>--checksegmentation</b></dt> 
<dd>Store segmentation steps in a file.</dd> 
<dt><b>--checksn</b></dt> 
<dd>Save clump S/N values into a file.</dd> 
<dt><b>-c</b>, <b>--snquant</b>=<i>FLT</i></dt> 
<dd>S/N Quantile of true sky clumps.</dd> 
<dt><b>--grownclumps</b></dt> 
<dd>Save grown clumps instead of original.</dd> 
<dt><b>-G</b>, <b>--gthresh</b>=<i>FLT</i></dt> 
<dd>Multiple of STD to stop growing clumps.</dd> 
<dt><b>--minima</b></dt> 
<dd>Built internal clumps from minima.</dd> 
<dt><b>--minnumfalse</b>=<i>INT</i></dt> 
<dd>Minimum number for S/N estimation.</dd> 
<dt><b>-m</b>, <b>--snminarea</b>=<i>INT</i></dt> 
<dd>Minimum area of clumps for S/N estimation.</dd> 
<dt><b>-O</b>, <b>--objbordersn</b>=<i>FLT</i></dt> 
<dd>Min. S/N for grown clumps as one object.</dd> 
<dt><b>-s</b>, <b>--clumpsnthresh</b>=<i>FLT</i></dt> 
<dd>S/N threshold of true clumps.</dd> 
<dt><b>-v</b>, <b>--keepmaxnearriver</b></dt> 
<dd>Keep clumps with peak touching a river.</dd> 
<dt><b>-y</b>, <b>--minriverlength</b>=<i>INT</i></dt> 
<dd>Minimum len of useful grown clump rivers.</dd>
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
<p>The full documentation for <b>Segment</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Segment</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Segment</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
