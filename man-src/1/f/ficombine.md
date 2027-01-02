---
title: "ficombine(1)"
name: "ficombine"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ficombine/"
description: "ficombine – combining (most frequently, averaging) a set of images"
---

<p>ficombine – combining (most frequently, averaging) a set of images</p> <h2>SYNOPSIS</h2>
<pre><code>ficombine [options] &lt;input images&gt; [-o|--output &lt;output&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of this program is to combine the input images (with the same sizes) to a single image. This combination refers to a kind of &quot;averaging&quot; for the images, however, other modes are also available.</p> <h2>OPTIONS</h2> <h3>General options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Gives general summary about the command line options.</dd> 
<dt><b>--long-help</b>, <b>--help-long</b></dt> 
<dd>Gives a detailed list of command line options.</dd> 
<dt><b>--wiki-help</b>, <b>--help-wiki</b>, <b>--mediawiki-help</b>, <b>--help-mediawiki</b></dt> 
<dd>Gives a detailed list of command line options in Mediawiki format.</dd> 
<dt><b>--version</b>, <b>--version-short</b>, <b>--short-version</b></dt> 
<dd>Gives some version information about the program.</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;fits&gt;</dt> 
<dd>The name of the output file (omitting or specifing '-' yields the output to be written to stdout).</dd> 
<dt><b>--history</b>, <b>--no-history</b></dt> 
<dd>Incude or exclude the command line of the invoking `ficombine` call. By default, the command line is added into the FITS headers (FI_HSTRY) but if there are enormous amount of input files, one can use <b>--no-history</b> to omit the respective lengthy keywords.</dd> 
<dt><b>--data</b> &lt;spec&gt;</dt> 
<dd>Output pixel data format specification.</dd> 
<dt><b>-b</b>, <b>--bitpix</b> &lt;bitpix&gt;</dt> 
<dd>Standard FITS output bitpix value.</dd> 
<dt><b>-M</b>, <b>--input-mask</b> &lt;fits&gt;</dt> 
<dd>Input mask file to co-add to output image.</dd>
</dl> <h3>Generic combination specification:</h3>
<dl> 
<dt><b>-m</b>, <b>--mode</b> &lt;mode&gt;</dt> 
<dd>Use the specified mode to combine images.</dd> 
<dt><b>-n</b>, <b>--ignore-negative</b></dt> 
<dd>Ignore (i.e. mask) pixels with negative values.</dd> 
<dt><b>--logical-or</b></dt> 
<dd>Use logical &quot;or&quot; combination between masks.</dd> 
<dt><b>--logical-and</b></dt> 
<dd>Use logical &quot;and&quot; combination between masks.</dd>
</dl> <h3>Combination modes (a comma-separated list of these should follow -m|--mode):</h3>
<dl> 
<dt>mean</dt> 
<dd>The mean value of the pixels.</dd> 
<dt>median</dt> 
<dd>The median value of the pixels.</dd> 
<dt>min, minimum</dt> 
<dd>The minimum value of the pixels.</dd> 
<dt>max, maximum</dt> 
<dd>The maximum value of the pixels.</dd> 
<dt>rejmed, rejection</dt> 
<dd>Median value after rejecting outliers.</dd> 
<dt>rejmean</dt> 
<dd>Mean value after rejecting outliers.</dd> 
<dt>iterations=&lt;n&gt;</dt> 
<dd>Number of iterations to reject outliers.</dd> 
<dt>lower=&lt;l&gt;, upper=&lt;u&gt;, sigma=&lt;s&gt;</dt> 
<dd>Outlier limit (lower, upper, both) in standard deviation. Note that setting sigma to some value is equivalent to setting 'lower' and 'upper' to the same value simultaneously.</dd> 
<dt>truncated</dt> 
<dd>Truncated mean.</dd> 
<dt>winsorized</dt> 
<dd>Winsorized mean.</dd> 
<dt>lowest=&lt;cnt&gt;, highest=&lt;cnt&gt;, discard=&lt;cnt&gt;</dt> 
<dd>Reject the 'lowest' and 'highest' count of points when computing truncated or winsorized mean. Setting 'discard' to some value is equivalent to setting 'lowest' and 'highest' to this value simultaneously.</dd> 
<dt>sum</dt> 
<dd>Sum of the pixel values.</dd> 
<dt>squaresum</dt> 
<dd>Sum for the squarers of the pixel values.</dd> 
<dt>scatter, stddev</dt> 
<dd>Pixel scatter (standard deviation).</dd> 
<dt>or</dt> 
<dd>Use logical &quot;or&quot; combination between masks.</dd> 
<dt>and</dt> 
<dd>Use logical &quot;and&quot; combination between masks.</dd> 
<dt>ignorenegative</dt> 
<dd>Ignore (i.e. mask) pixels with negative values.</dd> 
<dt>ignorezero</dt> 
<dd>Ignore (i.e. mask) pixels with a zero value.</dd> 
<dt>ignorenegative</dt> 
<dd>Ignore (i.e. mask) pixels with positive values.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;apal@szofi.net&gt;, see also https://fitsh.net/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996, 2002, 2004-2008, 2010-2016, 2018-2020; Pal, Andras &lt;apal@szofi.net&gt;</p>
