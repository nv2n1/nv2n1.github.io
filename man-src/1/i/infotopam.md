---

title: "infotopam(1)"
name: "infotopam"
section: "1"
letter: "i"
url: "/docs/linux/man/1-infotopam/"
description: "infotopam – convert Amiga .info icons to PAM"
---

<p>infotopam – convert Amiga .info icons to PAM</p>
 <h2>SYNOPSIS</h2>
<p>infotopam [-forcecolor] [-numcolors numcolors] [-selected] [-verbose] [index color ...] [filename]</p><p>Minimum unique abbreviation of option is acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value.</p><h2>EXAMPLES</h2>
<pre>  
    $ infotopam amiga.info &gt; amiga.first.pam
  
</pre>
<p>Use the <i>-selected</i> option to convert the 'selected' version of the icon rather than the regular version. Here <b>infotopam</b> reads from Standard Input:</p>

<pre>  
    infotopam -selected &lt; amiga.info &gt; amiga.second.pam
  
</pre>
<p>Use <i>-numcolors</i> to change the colors.</p>

<pre>  
    infotopam -numcolors 2 0 green 3 rgb:FF/00/00 icon.info &gt; icon.pam
  
</pre>
<p>Since Amiga monitors do not use square pixels, some icons may appear squished. Filtering the output through <b>pamscale</b> can fix this:</p>

<pre>  
    $ infotopam squish.info | pamtopnm | pamscale -yscale 1.7 &gt; normal.pnm
  
</pre>

 <h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>infotopam</b> converts an Amiga .info (icon) image to a PAM image. <b>infotopam</b> reads a .info file from <i>filename</i>, or from Standard Input if you do not specify a file name, and writes the converted PAM image to Standard Output.</p>
<p><b>infotopam</b> handles 1- and 2 bit-plane icons. If the .info icon has only 1 bit-plane, <b>infotopam</b> generates a black and white PAM image; otherwise it generates a color PAM image. In the latter case, you can choose the colors or keep the original Amiga standard colors. You can force <b>infotopam</b> to produce a color PAM with 1 bit-plane input with a <b>-forcecolor</b> option.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see Common Options ), <b>infotopam</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-numcolors</b> <i>numcolors</i></dt> 
<dd>This causes the program to change the colors in the conversion. A <br/> 2-bit-plane Amiga .icon image has four colors, numbered 0 through 3. <br/> Those colors are as follows.   </dd> 
<dt>0</dt> 
<dd> <p>Blue (00, 55, AA)</p> </dd> 
<dt>1</dt> 
<dd> <p>White (FF, FF, FF)</p> </dd> 
<dt>2</dt> 
<dd> <p>Black (00, 00, 20)</p> </dd> 
<dt>3</dt> 
<dd> <p>Orange (FF, 8A, 00)</p>  <p>To specify the changes, specify the number of colors you are changing <br/> as the argument of <b>-numcolors</b> and for each color, specify a pair <br/> of command line arguments, the first being the color index 0 through 3 <br/> and the second being the color to substitute. Specify the color <br/> (<i>color</i>) as described for the</p> <p>argument of the <b>pnm_parsecolor()</b> library routine .</p> <p><b>These arguments go before the input file name argument,</b> <br/> <b> if any</b>. This is an unusual syntax for a Netpbm program.</p>  </dd> 
<dt><b>-selected</b></dt> 
<dd>  <p>An Amiga .info image contains two versions of the icon: one for <br/> regular display and one to display when the thing represented by <br/> the icon is selected. By default, <b>infotopam</b> converts the <br/> regular icon, but this option causes it to convert the selected icon <br/> instead.</p>  </dd> 
<dt><b>-forcecolor</b></dt> 
<dd> <p>This causes <b>infotopam</b> to convert 1 bit-plane icons to color <br/> PAM images instead of black and white. The colors are the index 2 <br/> color for black and the index 1 color for white.</p>  </dd> 
<dt><b>-verbose</b></dt> 
<dd> <p>This causes <b>infotopam</b> to issue informational messages about <br/> the conversion process.</p> <p>This option was new in Netpbm 11.06 (March 2024).</p>   </dd>
</dl>
<p>All options can be abbreviated to their shortest unique prefix.</p>
 <h2>SEE ALSO</h2>
<p><b>pam</b>(1) <b><a href="/docs/linux/man/1-pamtopnm/">pamtopnm</a></b>(1) <b><a href="/docs/linux/man/1-pamscale/">pamscale</a></b>(1)</p>

 <h2>NOTES</h2>
<p>Thanks to the following people on comp.sys.amiga.programmer for tips and pointers on decoding the info file format:</p>

<ul> <li>Ben Hutchings</li> <li>Thomas Richter</li> <li>Kjetil Svalastog Matheussen</li> <li>Anders Melchiorsen</li> <li>Dirk Stoecker</li> <li>Ronald V.D.  </li>
</ul>
<p>The format of the Amiga .info file is as follows:</p>

<pre>    DiskObject header            78 bytes
    Optional DrawerData header   56 bytes
    First icon header            20 bytes
    First icon data              Varies
    Second icon header           20 bytes
    Second icon data             Varies  
</pre>
<p>The DiskObject header contains, among other things, the magic number (0xE310), the object width and height (inside the embedded Gadget header), and the version.</p>
<p>Each icon header contains the icon width and height, which can be smaller than the object width and height, and the number of bit-planes.</p>
<p>The icon data has the following format:</p>
 
<p><i>BIT-PLANE</i> planes, each with <i>HEIGHT</i> rows of (<i>WIDTH</i> <br/> +15) / 16 * 2 bytes length.</p> <p>So if you have a 9x3x2 icon, the icon data will look like this:</p>

<pre>    aaaa aaaa a000 0000
    aaaa aaaa a000 0000
    aaaa aaaa a000 0000
    bbbb bbbb b000 0000
    bbbb bbbb b000 0000
    bbbb bbbb b000 0000
</pre>
<p>where <i>a</i> is a bit for the first bit-plane, <i>b</i> is a bit for the second bit-plane, and <i>0</i> is padding. Thanks again to Ben Hutchings for his very helpful post!</p>
 <h2>HISTORY</h2>
<p><b>infotopam</b> was new in Netpbm 10.22 (April 2004).</p>
 <h2>LIMITATIONS</h2>
<p><b>infotopam</b> currently only handles 1 and 2 bit-plane icons.</p>
<p>There is no <b>pamtoinfo</b> command, since the .info files contain a lot more than just icon data, and mapping the colors would be difficult.</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 2000, 2004 by Richard Griswold.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/infotopam.html</b></dd>
</dl>
