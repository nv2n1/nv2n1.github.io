---
title: "fiinfo(1)"
name: "fiinfo"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fiinfo/"
description: "fiinfo – providing information or image stamps for images"
---

<p>fiinfo – providing information or image stamps for images</p> <h2>SYNOPSIS</h2>
<pre><code>fiinfo [options] [-i &lt;input&gt;] &lt;outputs&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The main purpose of the `fiinfo` program is to give some information about the FITS files (primarily FITS images, but output dump is supported for tables and binary tables also).</p> <h2>OPTIONS</h2> <h3>General options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Gives general summary about the command line options.</dd> 
<dt><b>--long-help</b>, <b>--help-long</b></dt> 
<dd>Gives a detailed list of command line options.</dd> 
<dt><b>--wiki-help</b>, <b>--help-wiki</b>, <b>--mediawiki-help</b>, <b>--help-mediawiki</b></dt> 
<dd>Gives a detailed list of command line options in Mediawiki format.</dd> 
<dt><b>--version</b>, <b>--version-short</b>, <b>--short-version</b></dt> 
<dd>Gives some version information about the program.</dd> 
<dt><b>-i</b>, <b>--input</b> &lt;image file&gt;</dt> 
<dd>Name of the input FITS image file.</dd> 
<dt><b>--summary</b>, <b>--long-summary</b></dt> 
<dd>Give a summary about the content structure of the FITS file. Namely, the main characteristics and dimensions of the primary image, followed by the list of optional extensions and their main properties.</dd> 
<dt><b>-s</b>, <b>--statistics</b> &lt;list of statistics&gt;</dt> 
<dd>Calculate basic statistics for the image. See &quot;Statistics options&quot; below for available statistics methods. The statistics itself contains four numbers: the total number of pixels involved in the calculations, the final number of pixels used for the statistics (which might be smaller than the previous one if the outliers are rejected), an average value and a scatter.</dd> 
<dt><b>-d</b>, <b>--data</b> &lt;list of derived image data&gt;</dt> 
<dd>Calculate some other more quantities related to astronomical images. This option should be followed by a comma-separated list of quantities. See &quot;Image characteristics&quot; below for more details about these.</dd> 
<dt><b>-b</b>, <b>--box</b> &lt;number of blocks&gt;</dt> 
<dd>This option specifies the number of blocks, which is used to divide the input image. Some quantities (see &quot;Image characteristics&quot;) can be derived on a per block basis either.</dd> 
<dt><b>-a</b>, <b>--order</b> &lt;order&gt;</dt> 
<dd>Order of polynomial spatial variations in some derived image characterization quantities (see also &quot;Image characteristics&quot;).</dd> 
<dt><b>-n</b>, <b>--newline</b></dt> 
<dd>In the output, each quantity should be written in separate lines. By default, the output is a single line, containing the desired quantities or statistics.</dd> 
<dt><b>--ignore-mask</b></dt> 
<dd>Completely ignore the mask associated to the input image.</dd> 
<dt><b>--output-dump</b> &lt;file&gt;</dt> 
<dd>Name of an output file in which a raw image dump is written. Each line of this file contains 3 or 4 columns: X, Y coordinates and flux, optionally followed by the associated mask flag (see also &quot;-m|--dump-mask&quot;).</dd> 
<dt><b>-m</b>, <b>--dump-mask</b></dt> 
<dd>The raw image dump specified by &quot;--output-dump&quot; should contain the masking information beyond the coordinates and intensities.</dd> 
<dt><b>--output-pnm</b>, <b>--output-ppm</b>, <b>--output-pgm</b></dt> 
<dd>Name of an output file in which the image is stored in a variant of PNM format. These images are intended to be a kind of &quot;human visible&quot; images, appropriately scaled for normal displays. These images are stored in PNM format, which is an easily parseable (thus raw, uncompressed) format, supported by many graphic programs (and by the NETPBM package). Such an image conversation always results data loss. See also options &quot;--pgm&quot; or &quot;--ppm&quot; for further details.</dd> 
<dt><b>--pgm</b> &lt;PGM specific conversion options&gt;</dt> 
<dd>This command line argument is followed by a comma-separated list of options, which specifies the scaling and other properties of the output image. The resulted image will be a grey-scale (PGM) image, even if a color palette is requested. See &quot;PNM specifications&quot; below.</dd> 
<dt><b>--ppm</b> &lt;PPM specific conversion options&gt;</dt> 
<dd>This command line argument is followed by a comma-separated list of options, which specifies the scaling and other properties of the output image. The resulted image will be a true-color (PPM) image, even if a greyscale colormap is requested. See also &quot;PNM specifications&quot; below for more details.</dd>
</dl> <h3>Statistics options:</h3>
<dl> 
<dt>mean</dt> 
<dd>The mean value of the pixel intensities.</dd> 
<dt>median</dt> 
<dd>The median value of the pixel intensities.</dd> 
<dt>iterations</dt> 
<dd>Reject the outlier pixels before doing any statistics.</dd> 
<dt>lower=&lt;sigma&gt;, upper=&lt;sigma&gt;, sigma=&lt;sigma&gt;</dt> 
<dd>Lower, upper or common rejection level, in the units of standard deviation (which is derived around the mean or median value, depending on the request of the user).</dd>
</dl> <h3>Image characteristics:</h3>
<dl> 
<dt>min, max</dt> 
<dd>Minimal and maximal pixel intensities on the image.</dd> 
<dt>mean</dt> 
<dd>Mean intensity level.</dd> 
<dt>stddev</dt> 
<dd>Standard deviation.</dd> 
<dt>sky</dt> 
<dd>Sky background level.</dd> 
<dt>skysigma</dt> 
<dd>Sky background scatter.</dd>
</dl> <h3>PNM specifications:</h3>
<dl> 
<dt>linear</dt> 
<dd>Use a linear intensity scaling.</dd> 
<dt>log</dt> 
<dd>Use a logarithmic intensity scaling.</dd> 
<dt>squared</dt> 
<dd>Use a squared intensity scaling.</dd> 
<dt>sqrt</dt> 
<dd>Use a square root intensity scaling.</dd> 
<dt>histequ</dt> 
<dd>Use a histogram equalized intensity scaling.</dd> 
<dt>minmax</dt> 
<dd>Use the minimal and maximal pixel intensities for scaling boundaries.</dd> 
<dt>percentage=&lt;%&gt;</dt> 
<dd>Use the minimal and maximal values of the innermost specified percent of the pixel intensities.</dd> 
<dt>min=&lt;min&gt;, max=&lt;max&gt;</dt> 
<dd>Use the specified minimal and maximal values for scaling boundaries.</dd> 
<dt>zscale</dt> 
<dd>Use the &quot;zscale&quot; algorithm to determine scaling boundaries.</dd> 
<dt>zmax, zmin</dt> 
<dd>Use the &quot;zmax&quot; or &quot;zmin&quot; algorithm to determine scaling boundaries.</dd> 
<dt>zcontrast=&lt;zcontrast&gt;</dt> 
<dd>Use the specified contrast value to determine the scaling boundaries in the case of &quot;zscale&quot;, &quot;zmax&quot; or &quot;zmin&quot; methods. The default value is 0.25.</dd> 
<dt>reverse</dt> 
<dd>Use an inverted color map.</dd> 
<dt>contrast=&lt;C&gt;, brightness=&lt;B&gt;</dt> 
<dd>Use the specified values for adjusting the final contrast and brightness. The default values are 1 and 0.5, respectively, according to the standard image contrast and brightness level definitions.</dd> 
<dt>8, 8bit</dt> 
<dd>Create an 8-bit PGM or PPM output. This is the default.</dd> 
<dt>16, 16bit</dt> 
<dd>Create a 16-bit PGM or PPM output instead of the default 8-bit.</dd> 
<dt>palette=&lt;color1&gt;:&lt;color2&gt;:&lt;color3&gt;:...</dt> 
<dd>Specify an alternate color map. Each color should be a hexadecimal representation of a given color, i.e. it should be in one of the forms of G, GG, GGGG, RGB, RRGGBB or RRRRGGGGBBBB, denoting 4 bit grey, 8 bit grey, 16 bit grey, 3x4 bit truecolor, 3x8 bit truecolor or 3x16 bit truecolor representation, respectively. The color map gradient will be continuous if the colors are separated by colons. Jumps in the gradient can be defined by separating the successive colors by a slash, &quot;/&quot; instead of colons.</dd>
</dl>
<p>Note that the syntax followed by the &quot;--pgm&quot; or &quot;--ppm&quot; command line arguments is exactly the same for both options. However, color images will be converted to greyscale if &quot;--pgm&quot; is specified, and vice versa, &quot;--ppm&quot; always yields a PPM format, even if the color gradient is merely a grayscale one. The default palette is 0:F for both PGM and PPM formats, i.e. a pure black - white gradient.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;apal@szofi.net&gt;, see also https://fitsh.net/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996, 2002, 2004-2008, 2010-2016, 2018-2020; Pal, Andras &lt;apal@szofi.net&gt;</p>
