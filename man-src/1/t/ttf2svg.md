---
title: "ttf2svg(1)"
name: "ttf2svg"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttf2svg/"
description: "svgpp – font converter for SVG"
---

<p>svgpp – font converter for SVG</p>
 <h2><b>ttf2svg</b></h2>
<p><i>&lt;ttf-path&gt; [-l &lt;range-begin&gt;] [-h &lt;range-end&gt;] [-autorange] [-ascii] [-id &lt;id&gt;] [-o &lt;output-path&gt;] [-testcard]</i></p>

 <h2>DESCRIPTION</h2>
<p>Converts a true type font into a SVG font. <i>&lt;ttf-path&gt;</i> is the path of the font file to convert.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b><i> range-begin</i><b> -h</b><i> range-end</i></dt> 
<dd>specifies the range of characters (by codepoint, in decimal) to be converted,  </dd> 
<dt><b>-ascii</b></dt> 
<dd>forces usage of the ASCII character map in the font, instead of the Unicode character map,  </dd> 
<dt><b>-id</b><i> id</i></dt> 
<dd>specifies the value for the id attribute of the generated font element,  </dd> 
<dt><b>-o</b><i> output-path</i></dt> 
<dd>specifies the pathname of the output SVG document containing the generated SVG font  </dd> 
<dt><b>-testcard</b></dt> 
<dd>specifies that a sequence of SVG text elements should be appended to the output SVG file to test the characters in the SVG font, providing an easy way to validate that generated SVG font visually.  </dd>
</dl> <h2>JAVA-WRAPPERS NOTE</h2>
<p>This program is a shell script wrapper based on <b><a href="/docs/linux/man/7-java-wrappers/">java-wrappers</a></b>(7). You therefore benefit from several features; please see the <b><a href="/docs/linux/man/7-java-wrappers/">java-wrappers</a></b>(7) manual page for more information about them.</p>

 <h2>AUTHORS</h2>
<p><b>ttf2svg</b> is part of <b>batik</b>, written by the Apache Software Foundation.</p>
<p>This manual page was written by Vincent Fourmond &lt;fourmond@debian.org&gt; for the Debian Project, but may be used by others.</p>
 <h2>SEE ALSO</h2>
<p>The web page of <b>batik</b>, http://xml.apache.org/batik</p>
<p><b><a href="/docs/linux/man/7-java-wrappers/">java-wrappers</a></b>(7)</p>
