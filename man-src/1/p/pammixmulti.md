---
title: "pammixmulti(1)"
name: "pammixmulti"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pammixmulti/"
description: "pammixmulti – blend together multiple PAM images"
---

<p>pammixmulti – blend together multiple PAM images</p>

 <h2>SYNOPSIS</h2>
<p>pammixmulti [-blend=average|alpha-weighted|random|mask] [-maskfile=filename] [-stdev=number] [-randomseed integer] filename ...</p><p>Minimum unique abbreviation of an option is acceptable. You can use double hyphen instead of a single hyphen to denote options. You can use white space in place of the equals sign to separate an option name from its value.</p><h2>DESCRIPTION</h2>
<p>This file is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pammixmulti</b> mixes two or more images to produce a new image. The program provides multiple ways to interpret &quot;mix.&quot;</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see Common Options ), <b>pammixmulti</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-blend</b>=average|alpha-weighted|random|mask</dt> 
<dd> <p>This option specifies how the input images should be mixed to produce the output image. With <b>-blend</b>=average (the default), each pixel in the output is produced by averaging the corresponding pixels from all the input images. With <b>-blend</b>=alpha-weighted, each pixel in the output is produced by taking a weighted average of the corresponding pixels from all the input images, using each pixel's alpha (opaqueness) level as its weight. With <b>-blend</b>=random, each pixel in the output is produced by selecting the corresponding pixel from one of the input images, chosen at random on a per-pixel basis. With <b>-blend</b>=mask, each pixel in the output is produced by a weighted average of the corresponding pixels from all the input images based on the grayscale level of an additional mask image.</p> <p><b>-alpha-weighted</b> was new in Netpbm 11.09 (December 2024).</p>   </dd> 
<dt><b>-maskfile</b>=<i>filename</i></dt> 
<dd> <p>In conjunction with <b>-blend</b>=mask, this option names a grayscale mask file to control the blending of each pixel. (If the file is not grayscale, the first channel is treated as gray). Where the mask file is black, the first image is selected. Where the mask file is white, the last image is selected. Intermediate levels of gray select intermediate images.</p>   </dd> 
<dt><b>-stdev</b>=<i>number</i></dt> 
<dd> <p>When used with <b>-blend</b>=mask, this option controls how smoothly the various input images are mixed to produce each output pixel. For example, consider running <b>pammixmulti</b> with three input images and a mask image that uses gray levels from 0 to 255. Given <b>-stdev</b>=0.0, gray levels 0-84 produce exclusively image 1; gray levels 85-170 produce exclusively image 2; and gray levels 171-255 produce exclusively image 3. If the argument to <b>-stdev</b> is positive, images are blended according to a normal distribution. Hence, gray levels around 85 produce an output pixel that includes roughly equal amounts of the corresponding pixel from images 1 and 2 but less of the corresponding pixel from image 3. As <i>number</i> tends towards the number of input images (going beyond that has diminishing impact), the output tends to look more like <b>-blend</b>=average. <i>number</i> defaults to 0.25.</p>   </dd> 
<dt><b>-randomseed</b> <i>integer</i></dt> 
<dd>This is the seed for the random number generator used with <b>-blend=random</b> <p>Use this to ensure you get the same image on separate invocations.</p>    </dd>
</dl> <h2>ARGUMENTS</h2>
<p>You supply the names of the files to mix as non-option arguments.</p>

 <h2>EXAMPLES</h2>
<p>Average a bunch of PPM images to produce a new PAM image:</p>
<pre>    pammixmulti input*.ppm &gt;output.ppm
<b></b></pre>
<p>Mix these same images by taking each pixel from a randomly selected input image:</p>

<pre>    pammixmulti -blend=random input*.ppm &gt;output.ppm
<b></b></pre>
<p>Use a mask image to control the fading among input images on a pixel-by-pixel basis:</p>

<pre>    pammixmulti -blend=mask -maskfile=mask.pgm &gt;output.pam \
       one.pam two.pam three.pam four.pam
<b></b></pre>
<p>Do the same but with more abrupt transitions:</p>

<pre>    pammixmulti -blend=mask -maskfile=mask.pgm -stdev=0.0 &gt;output.pam \
       one.pam two.pam three.pam four.pam
<b></b></pre>
<p>and now with more gradual transitions:</p>

<pre>    pammixmulti -blend=mask -maskfile=mask.pgm -stdev=1.0 &gt;output.pam \
       one.pam two.pam three.pam four.pam
<b></b></pre>

 <h2>HISTORY</h2>
<p><b>pammixmulti</b> was new in Netpbm 10.85 (December 2018).</p>

 <h2>AUTHOR</h2>
<p>Copyright 2018&amp;ndash;2024 Scott Pakin, scott+pbm@pakin.org.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pamcomp/">pamcomp</a></b>(1), <b><a href="/docs/linux/man/1-ppmmix/">ppmmix</a></b>(1), <b><a href="/docs/linux/man/1-pamarith/">pamarith</a></b>(1), <b>pnm</b>(1), <b>pam</b>(1)</p>

 <h2>Table Of Contents</h2>
<ul> <li>SYNOPSIS </li> <li>DESCRIPTION </li> <li>OPTIONS </li> <li>ARGUMENTS </li> <li>EXAMPLES </li> <li>HISTORY </li> <li>AUTHOR </li> <li>SEE ALSO </li>
</ul> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pammixmulti.html</b></dd>
</dl>
