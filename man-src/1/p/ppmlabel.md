---

title: "ppmlabel(1)"
name: "ppmlabel"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppmlabel/"
description: "ppmlabel – add text to a PPM image"
---

<p>ppmlabel – add text to a PPM image</p>
 <h2>SYNOPSIS</h2>
<p>ppmlabel</p><p>[-angle angle]</p><p>[-background { transparent | color } ]</p><p>[-color color]</p><p>[-file filename]</p><p>[-size</p><p>textsize]</p><p>[-text text_string]</p><p>[-x column]</p><p>[-y row]</p><p>...</p><p>[ppmfile]</p><h2>EXAMPLE</h2>
<pre>    ppmlabel -x 50 -y 50 -text hello \
             -angle -30 -text there \
             testimg.ppm 

</pre>
 <h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>ppmlabel</b> uses the text drawing facilities of <b>libnetpbm</b>'s &quot;ppmd&quot; component to add text to a PBM image. You control the location, size, baseline angle, color of the text, and background color (if any) with command line arguments. You can specify the text on the command line or supply it in files.</p>
<p>You can add any number of separate labels in a single invocation of <b>ppmlabel</b>, limited only by any restrictions your environment has on the number and size of program arguments (e.g. a shell's command size limit).</p>
<p>If you don't specify <i>ppmfile</i>, <b>ppmlabel</b> reads its input PPM image from Standard Input.</p>
<p>The output image goes to Standard Output.</p>
<p>A more sophisticated way to add a label to an image is to use <b>pbmtext</b> or <b>pbmtextps</b> to create an image of the text, then <b>pamcomp</b> to overlay it onto the base image.</p>
<p>Another more general program is <b>ppmdraw</b>. It is slightly harder to use for simple labelling.</p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see Common Options ), <b>ppmlabel</b> recognizes the following command line options:</p>
<p>The arguments on the <b>ppmlabel</b> command line are not options in the strict sense; they are commands which control the placement and appearance of the text being added to the input image. They are executed left to right, and any number of arguments may appear.</p>
<p>You can abbreviate any option to its shortest unique prefix.</p>

<dl> 
<dt><b>-angle</b><i> angle</i></dt> 
<dd>This option sets the angle of the baseline of subsequent text. <i>angle</i> is an integral number of degrees, measured counterclockwise from the row axis of the image.  </dd> 
<dt><b>-background</b> { <b>transparent</b> | <i>color</i> }</dt> 
<dd>If the argument is <b>transparent</b>, <b>ppmlabel</b> draws the text over the existing pixels in the image. If you specify a <i>color</i> (see the <b>-color</b> option below for information on how to specify colors), <b>ppmlabel</b> generates background rectangles enclosing subsequent text, and those rectangles are filled with that color.  </dd> 
<dt><b>-color</b> <i>color</i></dt> 
<dd>This option sets the color for subsequent text. <p>Specify the color (<i>color</i>) as described for the argument of the <b>pnm_parsecolor()</b> library routine .</p> <p><b>-colour</b> is an acceptable alternate spelling.</p>  </dd> 
<dt><b>-file</b> <i>filename</i></dt> 
<dd>This option causes <b>ppmlabel</b> to read lines of text from the file named <i>filename</i> and draw it on successive lines.  </dd> 
<dt><b>-size</b> <i>textsize</i></dt> 
<dd>This option sets the height of the tallest characters above the baseline to <i>textsize</i> pixels.  </dd> 
<dt><b>-text</b> <i>text_string</i></dt> 
<dd>This option causes <b>ppmlabel</b> to draw the specified text string. It advances the location for subsequent text down 1.75 times the current <i>textsize</i>. That lets you draw multiple lines of text in a reasonable manner without specifying the position of each line. <p>Note that if you invoke <b>ppmlabel</b> via a shell command and your text string contains spaces, you'll have to quote it so the shell treats the whole string as a single token. E.g.</p> <pre>  $ ppmlabel -text &quot;this is my text&quot; baseimage.ppm &gt;annotatedimage.ppm
    </pre>   </dd> 
<dt><b>-x</b> <i>column</i></dt> 
<dd>This option sets the pixel column at which subsequent text will be left justified. Depending on the shape of the first character, the actual text may begin a few pixels to the right of this point.  </dd> 
<dt><b>-y</b> <i>row</i></dt> 
<dd>This option sets the pixel row which will form the baseline of subsequent text. Characters with descenders, such as &quot;y,&quot; will extend below this line.    </dd>
</dl> <h2>LIMITATIONS</h2>
<p>Text strings are restricted to 7 bit ASCII. The text font used by <b>ppmlabel</b> doesn't include definitions for 8 bit ISO 8859/1 characters.</p>
<p>When drawing multiple lines of text with a non-transparent background, it should probably fill the space between the lines with the background color. This is tricky to get right when the text is rotated to a non-orthogonal angle.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ppmmake/">ppmmake</a></b>(1), <b><a href="/docs/linux/man/1-ppmdraw/">ppmdraw</a></b>(1), <b><a href="/docs/linux/man/1-pbmtext/">pbmtext</a></b>(1), <b><a href="/docs/linux/man/1-pbmtextps/">pbmtextps</a></b>(1), <b><a href="/docs/linux/man/1-pamcomp/">pamcomp</a></b>(1), <b>ppm</b>(1)</p>

 <h2>AUTHOR</h2>
<p>Copyright (C) 1995 by John Walker (<i>kelvin@fourmilab.ch</i>) WWW home page: <a href="http://www.fourmilab.ch/">http://www.fourmilab.ch/</a> </p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, without any conditions or restrictions. This software is provided ``as is'' without express or implied warranty.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/ppmlabel.html</b></dd>
</dl>
