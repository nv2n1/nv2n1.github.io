---

title: "ppmhist(1)"
name: "ppmhist"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppmhist/"
description: "ppmhist – print a histogram of the colors in a PPM image"
---

<p>ppmhist – print a histogram of the colors in a PPM image</p>
 <h2>SYNOPSIS</h2>
<pre><code>ppmhist [-map | -nomap] [-hexcolor |
    -float | -colorname] [-noheader]
    [-sort={frequency,rgb}] [-forensic]
    [ppmfile]</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>ppmhist</b> reads a PPM image as input and generates a histogram of the colors in the image, i.e. a list of all the colors and how many pixels of each color are in the image.</p>
 <h3>Output Format</h3>
<p>The output is in one of two basic formats: a report for humans and a PPM image for use by programs. The PPM image is actually quite readable by humans too.</p>
<p><b>Human Report</b></p>
<p>You get this format by specifying (or defaulting to) the <b>-nomap</b> option.</p>
<p>The format is one line for each color in the input image.</p>
<p>By default, there are two lines of column header and a summary at the top. Use the <b>-noheader</b> option to suppress those lines.</p>
<p>The summary tells you whether black or white are present and how many shades of gray and color are present. The summary was new in Netpbm 10.82 (March 2018).</p>

<p>In each line, <b>ppmhist</b> identifies the color by red, green, and blue components. By default, it lists each of these in decimal, using the exact values that are in the PPM input. So if the image has a maxval of 255, the numbers in the listing range from 0 to 255. With the <b>-hexcolor</b> option, you can change these numbers to hexadecimal. With the <b>-float</b> option, the numbers are fractional, adjusted to a maxval of 1.</p>
<p>Each line lists the luminosity of the color. It is in decimal on the same scale as the rgb values (see above).</p>
<p>Each line lists the number of pixels in the image that have the color. This is in decimal.</p>

<p><b>PPM Output</b></p>
<p>You get this format with the <b>-map</b> option.</p>
<p>The output file is a genuine PPM image, but it is PPM Plain format and contains comments so that it is not a lot different from the human report described above.</p>
<p>As a PPM image, it can be useful as input to other programs that need some kind of palette. The image is a single row with one column for each distinct color in the image.</p>
<p>The function of PPM output is essentially the same as the output of <b>pnmcolormap all</b>. <b>ppmhist</b> is much older than <b>pnmcolormap</b>.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see Common Options ), <b>ppmhist</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-sort=</b>{<b>frequency</b>,<b>rgb</b>}</dt> 
<dd>The <b>-sort</b> option determines the order in which the colors are listed in the output. <b>rgb</b> means to sort them first by the intensity of the red component of the color, then of the green, then of the blue, with the least intense first. <b>frequency</b> means to list them in order of how many pixels in the input image have the color, with the most represented colors first. Among colors with the same frequency, the order is the same as with <b>rgb</b>. <p>The default is <b>frequency</b>.</p> <p>Before Netpbm 10.88 (September 2019), with <b>-sort=frequency</b>, the order of colors that have the same frequency is arbitrary.</p>  </dd> 
<dt><b>-hexcolor</b></dt> 
<dd>Print the color components in hexadecimal. See output format . <p>You may not specify this option along with <b>-float</b> or <b>map</b>.</p>  </dd> 
<dt><b>-float</b></dt> 
<dd>Print the color components and the luminosity as floating point numbers in the range [0,1]. See output format . <p>You may not specify this option along with <b>-hexcolor</b> or <b>map</b>.</p> <p>This option was added in Netpbm 10.19 (November 2003).</p>  </dd> 
<dt><b>-map</b></dt> 
<dd>Generates a PPM file of the colormap for the image, with the color histogram as comments. See output format . <p>You may not specify this option along with <b>-float</b> or <b>hexcolor</b>.</p>  </dd> 
<dt><b>-nomap</b></dt> 
<dd>Generates the histogram for human reading. This is the default.  </dd> 
<dt><b>-colorname</b></dt> 
<dd>Add the color name to the output. This is the name from the system color dictionary . If the exact color is not in the color dictionary, it is an asterisk followed by the name of the closest color that is in the dictionary. If you don't have a system color dictionary, the program fails. <p>This option was added in Netpbm 10.10 (October 2002).</p>  </dd> 
<dt><b>-noheader</b></dt> 
<dd>Do not print the column headings.  </dd> 
<dt><b>-forensic</b></dt> 
<dd> <p>With this option, <b>ppmhist</b> works on images that contain invalid sample values. Normally, like most Netpbm programs, <b>ppmhist</b> fails if it encounters a sample value greater than the maxval that the image declares. The presence of such a value means the image is invalid, so the pixels have no meaning. But with <b>-forensic</b>, <b>ppmhist</b> produces a histogram of the actual sample values without regard to maxval. It issues messages summarizing the invalid pixels if there are any.</p> <p>One use for this is to diagnose the problem that caused the invalid Netpbm image to exist.</p> <p>There is a small exception to the ability of <b>ppmhist</b> to process invalid pixels even with <b>-forensic</b>: it can never process a sample value greater than 65535. Note that in the rarely used Plain PPM format, it is possible for a number greater than that to appear where a sample value belongs.</p> <p>This option was new in Netpbm 10.66 (March 2014). But Netpbm older than 10.66 does not properly reject invalid sample values, so the effect is very similar to <b>-forensic</b>.</p>    </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ppm</b>(1), <b><a href="/docs/linux/man/1-pgmhist/">pgmhist</a></b>(1), <b><a href="/docs/linux/man/1-pnmcolormap/">pnmcolormap</a></b>(1), <b><a href="/docs/linux/man/1-pnmhistmap/">pnmhistmap</a></b>(1), <b><a href="/docs/linux/man/1-ppmchange/">ppmchange</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 1989 by Jef Poskanzer.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/ppmhist.html</b></dd>
</dl>
