---
title: "fop-ttfreader(1)"
name: "fop-ttfreader"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fop-ttfreader/"
description: "fop-ttfreader – A tool which reads TTF files and generates XML font metrics file for use in FOP."
---

<p>fop-ttfreader -- A tool which reads TTF files and generates XML font metrics file for use in FOP.</p> <h2>SYNOPSIS</h2>
<pre><code>fop-ttfreader [options] fontfile.ttf xmlfile.xml</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-enc</b> ansi</dt> 
<dd>with this option you can create a WinAnsi encoded font. The default is to create a CID keyed font. If you're not going to use characters outside the pdfencoding range (almost the same as iso-8889-1) you can add this option.</dd> 
<dt><b>-ttcname</b> fontname</dt> 
<dd>if you're reading data from TrueType Collection (.ttc file) you must specify which font from the collection you will read metrics from. If you read from a .ttc file without this option, the fontnames will be listed for you.</dd> 
<dt><b>-fn</b> fontname</dt> 
<dd>default is to use the fontname in the .ttf file, but you can override that name to make sure that the embedded font is used (if you're embedding fonts) instead of installed fonts when viewing documents with Acrobat Reader.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>&quot;fop-ttfreader /usr/share/fonts/truetype/freefont/FreeSerif.ttf freeserif.xml&quot;</dt> 
<dd>generates freeserif.xml file containing XML font metrics from FreeSerif.ttf</dd>
</dl> <h2>JAVA-WRAPPERS NOTE</h2>
<p>This program is a shell script wrapper based on <b>java-wrappers</b>(7). You therefore benefit from several features; please see the <b>java-wrappers</b>(7) manual page for more information about them.</p> <h2>AUTHOR</h2>
<p>Wrapper author: Arnaud Vandyck &lt;avdyk@debian.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>fop</b>(1), <b>java-wrappers</b>(7)</p>
