---
title: "pambrighten(1)"
name: "pambrighten"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pambrighten/"
description: "pambrighten – change a PPM image's Saturation and Value"
---

<p>pambrighten – change a PPM image's Saturation and Value</p>
 <h2>SYNOPSIS</h2>
<p>pambrighten [-saturation=[+|-]saturation_percent] [-value=[+|-]value_percent] [netpbmfile]</p><p>Minimum unique abbreviation of option is acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pambrighten</b> increases or decreases the Saturation and Value (from the HSV color space) of each pixel of a Netpbm image. You specify the percentage change for each of those parameters.</p>
<p>You can also remap the colors of the pixels so their Values cover the full range of possible Values.</p>
<p>The input image is from the file named <i>netpbmfile</i>, or Standard Input if <i>netpbmfile</i> is not specified.</p>

<p>The output format is the same as the input format and any extra channels, such as transparency, are passed through.</p>

<p>Hue-Saturation-Value, or HSV, is one way to represent a color, like the more well-known RGB. Hue, Saturation, and Value are numbers in the range from 0 to 1. We always capitalize them in this document when we mean the number from the HSV color space, especially since &quot;value&quot; as a conventional English word has a much more abstract meaning.</p>
<p>Value is a measure of how bright the color is, relative to some specified maximum (the Netpbm formats are also defined in terms of a specified maximum brightness -- For the purposes of this program, they are the same). In particular, it is the brightness of the brightest primary color component of the color divided by the maximum brightness possible for a component. Zero Value means black. White has full Value.</p>
<p>Hue is an indication of the secondary color with the same brightness that most closely approximates the color. A secondary color is made of a combination of at most two of the primary colors.</p>
<p>Saturation is a measure of how close the color is to the color indicated by the Hue and Value. A lower number means more light of the third primary color must be added to get the exact color. Full Saturation means the color is a secondary color. Zero Saturation means the color is gray (or black or white). Decreasing the saturation of a color tends to make it washed out.</p>
<p>If it is impossible to increase the Value of a pixel by the amount you specify (e.g. the Value is .5 and you specify +200%), <b>pambrighten</b> increases it to full Value instead.</p>
<p>If it is impossible to increase the Saturation of a pixel by the amount you specify (e.g. it is already half saturated and you specify +200%), <b>pambrighten</b> increases it to full Saturation instead.</p>
<p>For a simpler kind of brightening, you can use <b>pamfunc -multiplier</b> simply to increase the brightness of each pixel by a specified percentage, clipping each RGB component where the calculated brightness would exceed full brightness. Thus, the brightest colors in the image would change chromaticity in addition to not getting the specified brightness boost. For <i>decreasing</i> brightness, <b>pamfunc</b> should do the same thing as <b>pambrighten</b>.</p>
<p><b>ppmflash</b> does another kind of brightening. It changes the color of each pixel to bring it a specified percentage closer to white. This increases the value and saturation.</p>
<p><b>pambrighten</b> is meant to replace <b>ppmbrighten</b>. It is the same as <b>ppmbrighten</b>, except that it recognizes the various Netpbm image formats rather than treating them all as PPM. The output format is the same as the input format and extra channels in a PAM image (such as a transparency channel) get passed through.</p>
<p>If you want to modify the hues in the image, use <b>pamhue</b>.</p>

 <h2>EXAMPLES</h2>
<p>To double the Value of each pixel:</p>
<pre>pambrighten -value=100
</pre>
<p>To double the Saturation and halve the Value of each pixel:</p>
<pre>pambrighten -saturation=+100 -value=-50
</pre>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see Common Options ), <b>pambrighten</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-value=</b><i>value_percent</i></dt> 
<dd>This option specifies the amount, as a percentage, by which you want to increase the Value of each pixel. It may be negative. <p>The default is zero.</p>  </dd> 
<dt><b>-saturation=</b><i>value_percent</i></dt> 
<dd>This option specifies the amount, as a percentage, by which you want to increase the Saturation of each pixel. It may be negative. <p>The default is zero.</p>    </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pnmnorm/">pnmnorm</a></b>(1), <b><a href="/docs/linux/man/1-ppmdim/">ppmdim</a></b>(1), <b><a href="/docs/linux/man/1-pamfunc/">pamfunc</a></b>(1), <b><a href="/docs/linux/man/1-ppmflash/">ppmflash</a></b>(1), <b>pamaltsat</b>(1), <b><a href="/docs/linux/man/1-pamdepth/">pamdepth</a></b>(1), <b><a href="/docs/linux/man/1-pnmgamma/">pnmgamma</a></b>(1), <b>pamhue</b>(1), <b><a href="/docs/linux/man/1-ppmhist/">ppmhist</a></b>(1), <b>ppm</b>(1)</p>
 <h2>HISTORY</h2>
<p><b>pambrighten</b> was new in Netphm 10.86 (March 2019). It was a PAM conversion of the much older <b>ppmbrighten</b>.</p>

 <h2>AUTHOR</h2>
<p>Copyright (C) 1990 by Brian Moffet. Copyright (C) 1989 by Jef Poskanzer.</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. This software is provided &quot;as is&quot; without express or implied warranty.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pambrighten.html</b></dd>
</dl>
