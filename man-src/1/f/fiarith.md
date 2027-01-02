---
title: "fiarith(1)"
name: "fiarith"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fiarith/"
description: "fiarith – evaluating arithmetic expressions on images as operands"
---

<p>fiarith – evaluating arithmetic expressions on images as operands</p> <h2>SYNOPSIS</h2>
<pre><code>fiarith [options] "&lt;expression&gt;" [-o|--output &lt;output.fits&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of this program is to evaluate &lt;expression&gt; which is intented to contain arithmetic operations and functions on FITS images (of the same size). See the section &quot;Examples&quot; below for examples on the syntax of &lt;expression&gt;</p> <h2>OPTIONS</h2> <h3>General options:</h3>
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
<dt><b>-s</b>, <b>--size</b> &lt;sx&gt;,&lt;sy&gt;</dt> 
<dd>Horizontal and vertical size of the output image (meaningless if &lt;expression&gt; contains any existing FITS image).</dd> 
<dt><b>-M</b>, <b>--input-mask</b> &lt;fits&gt;</dt> 
<dd>Input mask file to co-add to output image.</dd> 
<dt><b>--output-mask</b> &lt;fits&gt;</dt> 
<dd>Name of output mask file to create.</dd> 
<dt><b>-D</b>, <b>--data</b> &lt;spec&gt;</dt> 
<dd>Output pixel data format specification.</dd> 
<dt><b>-b</b>, <b>--bitpix</b> &lt;bitpix&gt;</dt> 
<dd>Standard FITS output bitpix value.</dd> 
<dt><b>-a</b>, <b>--apply-mask</b></dt> 
<dd>Resets pixel values to zero if masked.</dd> 
<dt><b>-e</b>, <b>--header</b> &lt;fits&gt;</dt> 
<dd>Inherit output header from the specified FITS file.</dd>
</dl> <h3>Available arithmetic operators:</h3>
<dl> 
<dt>+</dt> 
<dd>Addition.</dd> 
<dt>-</dt> 
<dd>Subtraction.</dd> 
<dt>*</dt> 
<dd>Multiplication.</dd> 
<dt>/</dt> 
<dd>Division. Dividing by zero yields zero automatically.</dd>
</dl> <h3>Available arithmetic functions:</h3>
<dl> 
<dt>sin(.), cos(.), tan(.)</dt> 
<dd>Trigonometric functions.</dd> 
<dt>asin(.), acos(.), atan(.), atan2(.,.), arg(.,.)</dt> 
<dd>Inverse trigonometric functions.</dd> 
<dt>abs(.), sq(.), sqrt(.), exp(.), log(.)</dt> 
<dd>Absolute value, square, Square root, exponential and natural logarithm functions.</dd>
</dl> <h3>Available image functions:</h3>
<dl> 
<dt>min(....)</dt> 
<dd>The per pixel minimal value of pixel intensities of the images listed (separated by comma) in the argument of the function.</dd> 
<dt>max(....)</dt> 
<dd>The per pixel maximal value of pixel intensities of the images listed (separated by comma) in the argument of the function.</dd> 
<dt>mean(...)</dt> 
<dd>The per pixel mean value of pixel intensities of the images listed (separated by comma) in the argument of the function.</dd> 
<dt>norm(.)</dt> 
<dd>The mean of the pixel values on the image.</dd> 
<dt>sign(.)</dt> 
<dd>The per pixel sign function.</dd> 
<dt>theta(.)</dt> 
<dd>The per pixel Heaviside step function.</dd> 
<dt>laplace(.)</dt> 
<dd>The Laplace transform of the image.</dd> 
<dt>scatter(.)</dt> 
<dd>Noise level estimation for the image.</dd> 
<dt>corr(.,.)</dt> 
<dd>Correlation between two images.</dd> 
<dt>smooth(&lt;image&gt;,&lt;sigma&gt;,&lt;size&gt;)</dt> 
<dd>The smoothed variant of the first argument (threated as an image), which is yielded by the convolution with a Gaussian profile with a standard deviation of &lt;sigma&gt;, evaluated on a kernel stamp with the size of &lt;size&gt;.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>fiarith &quot;'img1.fits'-'orig.fits'&quot; -o diff.fits</dt> 
<dd>Calculates the per pixel difference between images &quot;img1.fits&quot; and &quot;orig.fits&quot; and stores the result in &quot;diff.fits&quot;.</dd> 
<dt>fiarith -s 512,512 &quot;137.42&quot; -o constant.fits</dt> 
<dd>Creates a new image with the size of 512 by 512 pixels with the constant value of 137.42.</dd> 
<dt>fiarith &quot;'-'*26&quot; -o -</dt> 
<dd>Multiplies the pixel intensities of the image read from the standard input by 26 and writes the result to the standard output. The &quot;-o -&quot; can either be omitted, since by default the output is written to stdout.</dd> 
<dt>fiarith -s 512,512 &quot;['input.fits'](a/(1-0.3*(X^2-Y^2)))&quot; -o flattened.fits</dt> 
<dd>This invocation evaluates the &quot;a/(1-0.3*(X^2+Y^2))&quot; expression on each pixel of the image &quot;input.fits&quot;, where &quot;a&quot; referes to the pixel value itself and X and Y are the normalized spatial coordinates. The normalization is always done as X=(2*x-SX)/(SX) and Y=(2*y-SY)/SX, i.e. the X and Y coordinates are zero at the center of the images, X has a unity absolute value at the left and right edges and Y is scaled properly to X.</dd> 
<dt>fiarith &quot;('R.fits'-'B.fits'-0.5*'D.fits')*(norm('F.fits')/'F.fits')&quot; -o C.fits</dt> 
<dd>This operation performs a simple bias, dark and flat calibration on the input raw image &quot;R.fits&quot;, expecting &quot;B.fits&quot;, &quot;D.fits&quot; and &quot;F.fits&quot; to be the master bias, dark and flat calibration frames, respectively; and assuming an exposure time for the raw image which is the half of the exposure time of the master dark frame. Due to the &quot;norm(...)&quot; function, the mean intensity level of the image is kept to be the same as it is in the raw image.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;apal@szofi.net&gt;, see also https://fitsh.net/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996, 2002, 2004-2008, 2010-2016, 2018-2020; Pal, Andras &lt;apal@szofi.net&gt;</p>
