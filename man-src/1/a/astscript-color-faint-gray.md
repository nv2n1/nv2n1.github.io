---
title: "astscript-color-faint-gray(1)"
name: "astscript-color-faint-gray"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astscript-color-faint-gray/"
description: "astscript-color-faint-gray – RGB image from FITS images showing bright and faint features"
---

<p>astscript-color-faint-gray – RGB image from FITS images showing bright and faint features</p> <h2>SYNOPSIS</h2>
<pre><code>astscript-color-faint-gray [OPTION] R.fits G.fits B.fits K.fits</code></pre><h2>DESCRIPTION</h2>
<p>This script is part of GNU Astronomy Utilities 0.24.</p>
<p>This script generates a color image from three different images (RGB). In order to show the entire range of pixel values, an asinh transformation is used. For more on the definiton of this algorithm see Lupton et al. 2004:</p>
<dl> 
 
<dd>https://doi.org/10.1086/382245</dd>
</dl>
<p>For more information, please run any of the following commands. In particular the first contains a very comprehensive explanation of this script's invocation: expected input(s), output(s), and a full description of all the options.</p>
<dl> 
<dt>Inputs/Outputs and options:</dt> 
<dd>$ info astscript-color-faint-gray</dd> 
<dt>Full Gnuastro manual/book:</dt> 
<dd>$ info gnuastro</dd>
</dl>
<p>If you couldn't find your answer in the manual, you can get direct help from experienced Gnuastro users and developers. For more information, please run:</p>
<dl> 
 
<dd>$ info help-gnuastro</dd>
</dl> <h3>astscript-color-faint-gray options:</h3>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i></dt> 
<dd>HDU/extension for the input channels.</dd> 
<dt><b>-r</b>, <b>--reghdu</b>=<i>STR</i></dt> 
<dd>HDU/extension for the regions image.</dd>
</dl>
<p><b>-g</b>, <b>--globalhdu</b>=<i>STR</i>/INT Use this HDU for all inputs, ignore '--hdu'.</p>
<dl> 
<dt><b>-w</b>, <b>--weight</b>=<i>FLT</i></dt> 
<dd>Relative weight for each input channel.</dd> 
<dt><b>-m</b>, <b>--minimum</b>=<i>FLT</i></dt> 
<dd>Minimum value for each input channel.</dd> 
<dt><b>-z</b>, <b>--zeropoint</b>=<i>FLT</i></dt> 
<dd>Zero point magnitude of each input channel.</dd>
<dd>Asinh scaling parameters</dd></dl>
<dl> 
<dt><b>-Q</b>, <b>--qbright</b>=<i>FLT</i></dt> 
<dd>Parameter for bringing out brighter features.</dd> 
<dt><b>-s</b>, <b>--stretch</b>=<i>FLT</i></dt> 
<dd>Linear stretching parameter for faint features.</dd>
<dd>Contrast, bias, and marks</dd></dl>
<dl> 
<dt><b>-b</b>, <b>--bias</b></dt> 
<dd>Constant (bias) to add to all the pixels (linear).</dd> 
<dt><b>-c</b>, <b>--contrast</b></dt> 
<dd>Change the contrast of the final image (linear).</dd> 
<dt><b>-G</b>, <b>--gamma</b></dt> 
<dd>Gamma (nonlinear, overrides bias/contrast).</dd> 
<dt><b>--markoptions</b>=<i>STR</i></dt> 
<dd>Options to add marks (passed to ConvertType).</dd>
<dd>Color and gray parameters</dd></dl>
<dl> 
<dt><b>--coloronly</b></dt> 
<dd>No grayscale regions, background in color (black).</dd> 
<dt><b>--regions</b>=<i>STR</i></dt> 
<dd>Regions labeled image (color=2, black=1, gray=0).</dd> 
<dt><b>--grayval</b>=<i>FLT</i></dt> 
<dd>Gray threshold (highest value to use grayscale).</dd> 
<dt><b>--colorval</b>=<i>FLT</i></dt> 
<dd>Color threshold (lowest value to have color).</dd> 
<dt><b>--graykernelfwhm</b>=<i>FLT</i></dt> 
<dd>Kernel FWHM for convolving the background image.</dd>
</dl>
<p><b>--colorkernelfwhm</b>=<i>FLT</i> Kernel FWHM for color separation ref. image.</p>
<dl> 
 
<dd>Output:</dd>
</dl>
<dl> 
<dt><b>-k</b>, <b>--keeptmp</b></dt> 
<dd>Keep temporary/auxiliar files.</dd> 
<dt><b>-o</b>, <b>--output</b></dt> 
<dd>Output color image name.</dd> 
<dt><b>--checkparams</b></dt> 
<dd>Print distribution of values used to find params.</dd>
<dd>Operating mode:</dd></dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this help list.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't print the list.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version.</dd> 
<dt><b>--cite</b></dt> 
<dd>BibTeX citation for this program.</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p>
<p>GNU Astronomy Utilities home page: http://www.gnu.org/software/gnuastro/</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-gnuastro@gnu.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2021-2025, Free Software Foundation, Inc. License GPLv3+: GNU General public license version 3 or later. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<p>Written/developed by Raul Infante-Sainz and Mohammad Akhlaghi.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>astscript-color-faint-gray</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>astscript-color-faint-gray</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info astscript-color-faint-gray</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
