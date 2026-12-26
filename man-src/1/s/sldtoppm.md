---

title: "sldtoppm(1)"
name: "sldtoppm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sldtoppm/"
description: "sldtoppm – convert an AutoCAD slide file to a PPM image"
---

<p>sldtoppm – convert an AutoCAD slide file to a PPM image</p>
 <h2>SYNOPSIS</h2>
<p>sldtoppm [-adjust] [-dir] [{-height|-ysize} s] [-info] [{-lib|-Lib} name] [-scale s] [-verbose] [{-width|-xsize} s] [slidefile]</p><p>All options can be abbreviated to their shortest unique prefix.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>sldtoppm</b> reads an AutoCAD® slide file and outputs a PPM image. If you don't specify <i>slidefile</i>, <b>sldtoppm</b> reads input from Standard Input. <b>sldtoppm</b> uses the <b>ppmdraw</b> library to convert the vector and polygon information in the slide file to a raster; see the file <b>ppmdraw.h</b> for details on this package.</p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>sldtoppm</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-adjust</b></dt> 
<dd>If the display on which the slide file was created had non-square pixels, when you process the slide with <b>sldtoppm</b> and don't specify <b>-adjust</b>, <b>sldtoppm</b> issues the following warning;  </dd>
</dl>
<p>Warning - pixels on source screen were non-square.</p>
<p>Specifying <b>-adjust</b> will correct the image width to compensate. Specifying the <b>-adjust</b> option causes <b>sldtoppm</b> to scale the width of the image so that pixels in the resulting PPM image are square (and hence circles appear as true circles, not ellipses). The scaling is performed in the vector domain, before scan converting the objects. The results are, therefore, superior in appearance to what you'd obtain were you to perform the equivalent scaling with <b>pamscale</b> after the bitmap had been created.</p>

<dl> 
<dt><b>-dir</b></dt> 
<dd>The input is assumed to be an AutoCAD slide library file. A directory listing each slide in the library is printed on standard error.  </dd> 
<dt><b>-height</b> <i>size</i></dt> 
<dd>Scales the image in the vector domain so it is <i>size</i> pixels in height. If you don't specify <b>-width</b> or <b>-xsize</b>, <b>sldtoppm</b> adjusts the width to preserve the pixel aspect ratio.  </dd> 
<dt><b>-info</b></dt> 
<dd>Dump the slide file header on standard error, displaying the original screen size and aspect ratio among other information.  </dd> 
<dt><b>-lib</b> <i>name</i></dt> 
<dd>Extracts the slide with the given <i>name</i> from the slide library given as input. <b>sldtoppm</b> converts the specified <i>name</i> to upper case.  </dd> 
<dt><b>-Lib</b><i> name</i></dt> 
<dd>Extracts the slide with the given <i>name</i> from the slide library given as input. <b>sldtoppm</b> uses <i>name</i> in the case specified; it does not convert it to upper case.  </dd> 
<dt><b>-scale</b> <i>s</i></dt> 
<dd>Scales the image by factor <i>s</i>, which may be any floating point value greater than zero. <b>sldtoppm</b> does the scaling after aspect ratio adjustment, if any. Since it does the scaling in the vector domain, before rasterisation, the results look much better than running the output of <b>sldtoppm</b> through <b>pamscale</b>.  </dd> 
<dt><b>-verbose</b></dt> 
<dd>Dumps the slide file header and lists every vector and polygon to Standard Error.  </dd> 
<dt><b>-width</b> <i>size</i></dt> 
<dd>Scales the image in the vector domain so it is <i>size</i> pixels wide. If you don't specify <b>-height</b> or <b>-ysize</b>, <b>sldtoppm</b> adjusts the height to preserve the pixel aspect ratio.  </dd> 
<dt><b>-xsize</b> <i>size</i></dt> 
<dd>Scales the image in the vector domain so it is <i>size</i> pixels wide. If you don't specify <b>-height</b> or <b>-ysize</b>, <b>sldtoppm</b> adjusts the height to preserve the pixel aspect ratio.  </dd> 
<dt><b>-ysize</b> <i>size</i></dt> 
<dd>Scales the image in the vector domain so it is <i>size</i> pixels in height. If you don't specify <b>-width</b> or <b>-xsize</b>, <b>sldtoppm</b> adjusts the width to preserve the pixel aspect ratio.    </dd>
</dl> <h2>LIMITATIONS</h2>
<p><b>sldtoppm</b> can convert only Level 2 slides. Level 1 format has been obsolete since the advent of AutoCAD Release 9 in 1987, and was not portable across machine architectures.</p>
<p>Slide library items with names containing 8 bit (such as ISO) or 16 bit (Kanji, for example) characters may not be found when chosen with the <b>-lib</b> option unless <b>sldtoppm</b> was built with character set conversion functions appropriate to the locale. You can always retrieve slides from libraries regardless of the character set by using the <b>-Lib</b> option and specifying the precise name of library member. Use the <b>-dir</b> option to list the slides in a library if you're unsure of the exact name.</p>
 <h2>SEE ALSO</h2>
<p>AutoCAD Reference Manual: <i>Slide File Format</i>, <b><a href="/docs/linux/man/1-pamscale/">pamscale</a></b>(1), <b>ppm</b>(1)</p>
 <h2>AUTHOR</h2>
<pre>John Walker
Autodesk SA
Avenue des Champs-Montants 14b
CH-2074 MARIN
Suisse/Schweiz/Svizzera/Svizra/Switzerland
    <b>Usenet:</b><i>kelvin@Autodesk.com</i>
    <b>Fax:</b>038/33 88 15
    <b>Voice:</b>038/33 76 33
</pre>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, without any conditions or restrictions. This software is provided &quot;as is&quot; without express or implied warranty.</p>
<p>AutoCAD and Autodesk are registered trademarks of Autodesk, Inc.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/sldtoppm.html</b></dd>
</dl>
