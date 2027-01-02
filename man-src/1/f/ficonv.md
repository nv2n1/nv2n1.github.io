---
title: "ficonv(1)"
name: "ficonv"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ficonv/"
description: "ficonv – obtaining and evaluating convolution transformations"
---

<p>ficonv – obtaining and evaluating convolution transformations</p> <h2>SYNOPSIS</h2>
<pre><code>ficonv [options] [-r &lt;reference&gt;] [-i &lt;input&gt;] [-o &lt;output&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of this program is twofold. First, using a reference and input FITS image, the program tries to figure out the best-fit convolution kernel which transforms the reference image to the input image. The convolution kernel solution is saved as a separate, human-readable file. Second, using an existing such kernel solution file, `ficonv` convolves the reference image and optionally co-adds an additional image to the result. The program figures out the desired mode (i.e. whether to fit a convolution kernel or use an existing kernel solution to convolve an image) from the presence or lack of the command line options.</p> <h2>OPTIONS</h2> <h3>General options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Gives general summary about the command line options.</dd> 
<dt><b>--long-help</b>, <b>--help-long</b></dt> 
<dd>Gives a detailed list of command line options.</dd> 
<dt><b>--wiki-help</b>, <b>--help-wiki</b>, <b>--mediawiki-help</b>, <b>--help-mediawiki</b></dt> 
<dd>Gives a detailed list of command line options in Mediawiki format.</dd> 
<dt><b>--version</b>, <b>--version-short</b>, <b>--short-version</b></dt> 
<dd>Gives some version information about the program.</dd> 
<dt><b>-r</b>, <b>--reference</b>, <b>--input-reference</b> &lt;image file&gt;</dt> 
<dd>Name of the reference FITS image file.</dd> 
<dt><b>-i</b>, <b>--input</b> &lt;image file&gt;</dt> 
<dd>Name of the input FITS image file (required only for kernel fitting).</dd> 
<dt><b>-k</b>, <b>--kernel</b>, <b>--kernels</b> &lt;kernel set&gt;</dt> 
<dd>List of kernel bases used for fitting convolution kernel.See also &quot;Kernel specifications&quot; below for the format of this &lt;kernel set&gt; argument.</dd> 
<dt><b>--input-kernel-list</b> &lt;file&gt;</dt> 
<dd>Name of the file containing kernel bases. The kernel bases in this file should have no associated coefficients if convolution fitting is done, otherwise the kernel basis file must contain the convolution coefficients</dd> 
<dt><b>--output-kernel-list</b> &lt;file&gt;</dt> 
<dd>Name of the file where the coefficients for the kernel bases are stored after convolution kernel fitting</dd> 
<dt><b>-o</b>, <b>--output</b>, <b>--output-convolved</b> &lt;image file&gt;</dt> 
<dd>Name of the output file which is the reference image convolved with the kernel solution (which can either be a previously fitted and now read from a file or the result of the current fit)</dd> 
<dt><b>--output-subtracted</b> &lt;image file&gt;</dt> 
<dd>The difference between the input image and the convolved reference image.</dd> 
<dt><b>-a</b>, <b>--add-to</b> &lt;image file&gt;</dt> 
<dd>This optionally specified file is added to the convolved image</dd> 
<dt><b>-M</b>, <b>--input-mask</b> &lt;fits&gt;</dt> 
<dd>Input mask file to co-add to output image mask.</dd> 
<dt><b>-n</b>, <b>--iterations</b> &lt;iterations&gt;</dt> 
<dd>Use an iterative fit with the rejection of the outlier pixels.The maximum number of iterations should be specified with this command line argument</dd> 
<dt><b>-s</b>, <b>--rejection-level</b> &lt;sigma&gt;</dt> 
<dd>Rejection level in standard deviation units.</dd>
</dl> <h3>Kernel specifications (each separated with a semi-colon, ;&quot;):&quot;</h3>
<dl> 
<dt>i/&lt;spatial order&gt;</dt> 
<dd>identity kernel (a.k.a. &quot;flux term&quot;) with the specified order of polynomial spatial variations</dd> 
<dt>b/&lt;spatial order&gt;</dt> 
<dd>constant offset kernel (a.k.a. &quot;background term&quot;) with the specified order of polynomial spatial variations</dd> 
<dt>d=&lt;size&gt;/&lt;spatial order&gt;</dt> 
<dd>discrete kernel with the half-size of &lt;size&gt; and the specified order of polynomial spatial variations</dd> 
<dt>g=&lt;size&gt;,&lt;sigma&gt;,&lt;order&gt;/&lt;spatial order&gt;</dt> 
<dd>Gaussian kernel with the half-size of &lt;size&gt;, standard deviation of &lt;sigma&gt; and Hermite basis order of &lt;order&gt;, with the specified order of polynomial spatial variations</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;apal@szofi.net&gt;, see also https://fitsh.net/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996, 2002, 2004-2008, 2010-2016, 2018-2020; Pal, Andras &lt;apal@szofi.net&gt;</p>
