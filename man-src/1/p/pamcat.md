---
title: "pamcat(1)"
name: "pamcat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamcat/"
description: "pamcat – concatenate Netpbm images"
---

<p>pamcat – concatenate Netpbm images</p>
 <h2>SYNOPSIS</h2>
<p>pamcat</p><p>{-leftright | -lr | -topbottom | -tb}</p><p>[-white|-black]</p><p>[-jtop|-jbottom|-jcenter] [-jleft|-jright|-jcenter]</p><p>[netpbmfile ... | -listfile={filename|-}]</p><p>Minimum unique abbreviation of option is acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamcat</b> reads one or more Netpbm images as input, concatenates them either left to right or top to bottom, and produces a single Netpbm image as output.</p>
<p>Options <b>-leftright</b> and <b>-topbottom</b> determine the direction <br/> of the concatenation.</p>

<p>The images do not have to be the same shape: You can concatenate images <br/> of different widths top to bottom and of different heights left to right. <br/> You can concatenate images of different depths (numbers of planes). You <br/> can concatenate a PBM image with a PPM image. Et cetera.</p>
<p>The format of the output image is the highest of the formats of the <br/> input images, in the order PBM, PGM, PPM, PAM.</p>
<p>For PAM output, if all of the input images have the same tuple type <br/> (including implied tuple types of PNM images), that is the tuple type of the <br/> output. If the inputs differ, but are all visual tuple types, the <br/> output's tuple type is the most primitive that can represent all the <br/> input. E.g. if inputs are GRAYSCALE and RGB, the output is RGB, and if the <br/> inputs are GRAYSCALE_ALPHA and RGB, the output is RGB_ALPHA. If the inputs <br/> differ and are not all visual, the output tuple type is a null string.</p>
<p>When the output is PAM, its depth is the maximum of the depths of the <br/> inputs (including implied depths of PNM images), but at least enough to <br/> represent the tuple type specified above. In the case of nonvisual PAM <br/> output, input images are padded to this output depth with higher numbered <br/> planes of all zeroes.</p>
<p>Where the input images are of different widths and you concatenate top <br/> to bottom, <b>pamcat</b> generates output as wide as the widest of the <br/> inputs and pads the narrower ones. The images can be justified either <br/> left, right, or center within this padded field. Use options <br/> <b>-jleft</b>, <b>-jright</b>, and <b>-jcenter</b> to control this.</p>
<p>Similarly, where the input images are of different heights and you <br/> concatenate left to right, <b>pamcat</b> generates output as tall as the <br/> tallest of the inputs and pads the shorter ones. The images can be <br/> justified either top, bottom, or center within this padded field. Use <br/> options <br/> <b>-jtop</b>, <b>-jbottom</b>, and <b>-jcenter</b> to control this.</p>
<p>You can make the padding black or white or let <b>pamcat</b> determine a <br/> likely background color, with possibly different colored padding for each <br/> input image. Control this with the <b>-black</b> and <b>-white</b> options.</p>
<p>Where the output image contains transparency information (because at least <br/> one of the input images does), the padding is opaque. (That is consistent <br/> with the result for an output image without transparency information, because <br/> such an image is defined to be opaque).</p>

<p>The arguments are names of input files. Any one of these, but not more than one, may be &quot;-&quot; to indicate Standard Input. If you have no arguments (and do not specify <b>-listfile</b>), that means a single input image from Standard Input (and that is pointless - the output is the same as the input). You can supply the file names in a file instead of as arguments with a <b>-listfile</b> option.</p>
<p>Regardless of how you specify the input files, you may not concatenate <br/> more files than your system's limit on the number of concurrently <br/> open files by one process. 16 is a typical number for that.</p>
<p>To assemble a regular grid of images, you can use <b>pamundice</b>.</p>
<p>To do the reverse, you might use <b>pamdice</b> to split an image up into smaller ones of equal size or <b>pamcut</b> to chop off part of an image or extract part of an image.</p>
<p><b>pnmtile</b> concatenates a single input image to itself repeatedly.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see Common Options ), <b>pamcat</b> recognizes the following command line options:</p>
 <h3>Direction</h3>
<dl> 
<dt><b>-topbottom</b>, <b>-tb</b></dt> 
<dd>Combine images vertically, top to bottom.  </dd> 
<dt><b>-leftright</b>, <b>-lr</b></dt> 
<dd>Combine images horizontally, left to right. <p>You must specify the direction by specifying one of the above. You cannot <br/> specify both.</p>    </dd>
</dl> <h3>Justification</h3>
<dl> 
<dt><b>-jleft</b></dt> 
<dd> <p>Left-justify images in a top-bottom concatenation.</p> <p>You cannot specify this with <b>-jright</b>.</p> <p>This option is invalid in a left-right concatenation.</p>  </dd> 
<dt><b>-jright</b></dt> 
<dd> <p>Right-justify images in a top-bottom concatenation.</p> <p>You cannot specify this with <b>-jleft</b>.</p> <p>This option is invalid in a left-right concatenation.</p>  </dd> 
<dt><b>-jtop</b></dt> 
<dd> <p>Top-justify images in a left-right concatenation.</p> <p>You cannot specify this with <b>-jbottom</b>.</p> <p>This option is invalid in a top-bottom concatenation.</p>  </dd> 
<dt><b>-jbottom</b></dt> 
<dd> <p>Bottom-justify images in a left-right concatenation.</p> <p>You cannot specify this with <b>-jtop</b>.</p> <p>This option is invalid in a top-bottom concatenation.</p>  </dd> 
<dt><b>-jcenter</b></dt> 
<dd> <p>Center images (valid for both left-right and top-bottom concatenations). <br/> This is the default.</p>   </dd>
</dl>
<p>By default, <b>pamcat</b> centers the smaller images. Use <br/> <b>-jleft</b> and <b>-jbottom</b> to override this. <br/> <b>-topbottom -jleft</b> would stack the images on top of each other, flush <br/> with the left edge. <b>-leftright -jbottom</b> would line up the images <br/> left to right with their bottom edges aligned as if sitting on a table.</p>

 <h3>Padding Color</h3>
<p>These options specify what color to use to fill in the extra space when doing the justification. If neither is specified, <b>pamcat</b> chooses whichever color seems to be right for the images, and the color may be different for each image.</p>

<dl> 
<dt><b>-white</b></dt> 
<dd>Make all padding white. <p>You may not specify this with <b>-black</b></p> </dd> 
<dt><b>-black</b></dt> 
<dd>Make all padding black. <p>You may not specify this with <b>-white</b></p>    </dd>
</dl> <h3>Miscellaneous</h3>
<dl> 
<dt><b>-listfile=</b>{<i>filename</i>|<b>-</b>}</dt> 
<dd>This specifies the name of a file that contains the list of input files. <br/> Option value <b>-</b> means the list comes from Standard Input. <p>The file contains one file name per newline-delimited line in whatever <br/> code the system <b>fopen</b> service expects. You may omit the newline <br/> on the last line. Empty lines are ignored. There is no mechanism for <br/> including comments in the list (so if you want to have a commented list, <br/> preprocess it to remove comments before supplying it to <b>pamcat</b>).</p> <p>You may not specify file names as command line arguments together with <br/> <b>-listfile</b></p> <p>You may not list more files than than your system's limit on the <br/> number of concurrently open files by one process. 16 is a typical number <br/> for that.</p> <p>This option was new in Netpbm 11.01 (December 2022).</p>    </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pamundice/">pamundice</a></b>(1), <b><a href="/docs/linux/man/1-pamdice/">pamdice</a></b>(1), <b><a href="/docs/linux/man/1-pnmtile/">pnmtile</a></b>(1), <b><a href="/docs/linux/man/1-pamcut/">pamcut</a></b>(1), <b>pnm</b>(1), <b>pam</b>(1)</p>

 <h2>HISTORY</h2>
<p><b>pamcat</b> was new in Netpbm 11.00 (September 2022); in earlier versions, <br/> <b>pnmcat</b> does most of the same thing.</p>
<p>Primordial Netpbm/Pbmplus contained concatenation tools, but there were two <br/> of them: <b>pbmcatlr</b> for left-right concatenation of PBM images <br/> and <b>pbmcattb</b> for top-bottom concatenation. When the PGM and PPM <br/> formats were added, these programs were combined and extended to handle all <br/> three formats, as <b>pnmcat</b>. All of this work was done by Pbmplus <br/> author Jef Poskanzer.</p>
<p>In Netpbm 10.44 (September 2008), Akira F Urushibata added special fast <br/> processing for raw PBM images, exploiting bitstring processing CPU <br/> facilities.</p>
<p><b>pnmcat</b> was one of the most essential programs in Netpbm, but one <br/> thing it could not concatenate was PAM images with transparency. So in <br/> Netpbm 11.00 (September 2022), Bryan Henderson wrote <b>pamcat</b> to <br/> replace it. It reused the raw PBM fast path code from <b>pnmcat</b> almost <br/> verbatim.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamcat.html</b></dd>
</dl>
