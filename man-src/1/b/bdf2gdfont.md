---

title: "bdf2gdfont(1)"
name: "bdf2gdfont"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bdf2gdfont/"
description: "bdf2gdfont.pl – Convert X11 \"BDF\" fonts into a loadable font format for GD."
---

<p>bdf2gdfont.pl – Convert X11 &quot;BDF&quot; fonts into a loadable font format for GD.</p> <h2>SYNOPSIS</h2>
<pre><code>  % bdf2gdfont.pl courR12.bdf &gt; courR12.fnt</code></pre><h2>DESCRIPTION</h2>
<p>This script converts BDF-style X11 font files into a format that can be loaded by the GD module using the GD::Font-&gt;<b>load()</b> method. There are a number of ways to obtain BDF fonts.</p>
<dl> 
<dt>1. The font is already present on your system.</dt> 
<dd>Some BDF fonts can be found in the standard X11R6 distribution. This script will automatically uncompress gzipped font files if their extension ends with .gz (the gunzip program must be on your path).</dd> 
<dt>2. From a font server.</dt> 
<dd>The &quot;fstobdf&quot; utility, a standard X11 utility, will read a named font from the font server of your choice and return it in BDF format. You can pipe it to bdf2gdfont.pl:  <pre>  fstobdf -s fontserverhost:7100 -fn 8x16 | bdf2gdfont.pl &gt; newfont.fnt
    </pre> <p>Use xlsfonts to find out what fonts are available. Most fonts will have long names like -B&amp;H-LucidaTypewriter-Bold-R-Normal-Sans-18-180-75-75-M-110-ISO8859-10.</p> </dd> 
<dt>3. Using the pcf2bdf utility.</dt> 
<dd>Some fonts are only available in PCF (compiled) format. To obtain these, you can either turn on a font server and follow recipe (2), or use TAGA Nayuta's pcf2bdf utility. This utility is available from http://www.tsg.ne.jp/GANA/S/pcf2bdf/ (page is in Japanese, but you can find the download link).</dd>
</dl> <h3>Limitations</h3>
<p>This font converter only works with fixed-width fonts. If used with a TrueType or proportional font it will die with an error message.</p> <h2>SEE ALSO</h2>
<p>GD</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;, heavily adapted from bdftogd from Jan Pazdziora &lt;adelton@fi.muni.cz&gt;.</p>
<p>Copyright (c) 2004 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
