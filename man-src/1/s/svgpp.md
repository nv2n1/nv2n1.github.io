---
title: "svgpp(1)"
name: "svgpp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svgpp/"
description: "svgpp – pretty-printer for SVG files"
---

<p>svgpp – pretty-printer for SVG files</p>
 <h2><b>svgpp</b></h2>
<p><i>[options] &lt;input file&gt; [&lt;output file&gt;]</i></p>
 <h2>DESCRIPTION</h2>
<p><b>svgpp</b> pretty-prints SVG code to standard output.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-xml-decl</b> &lt;string&gt;</dt> 
<dd>The value to set to the XML declaraction.  </dd> 
<dt><b>-system-id</b> &lt;string&gt;</dt> 
<dd> <p>The value to set to the system ID of the doctype.</p> </dd> 
<dt><b>-tab-width</b> &lt;number&gt;</dt> 
<dd> <p>Sets the tabulation width. The default is 4.</p>  </dd> 
<dt><b>-doc-width</b> &lt;number&gt;</dt> 
<dd>Sets the document preferred number of columns. The default is 80.  </dd> 
<dt><b>-no-format</b></dt> 
<dd>Disables any formatting. Useful for doctype modifications, newline conversion, ...  </dd> 
<dt><b>-public-id</b> &lt;string&gt;</dt> 
<dd>The value to set to the public ID of the doctype.</dd> 
<dt><b>-newline</b> (cr | cr-lf | lf)</dt> 
<dd>Specifies the type of newline to output. Possible values are: cr (mac), cr-lf (dos), lf (unix - the default).</dd> 
<dt><b>-doctype</b> (change | remove)</dt> 
<dd>Removes or changes the DOCTYPE declaration. change is used in conjonction with the <b>-public-id</b> and <b>-system-id</b> options.  </dd>
</dl> <h2>JAVA-WRAPPERS NOTE</h2>
<p>This program is a shell script wrapper based on <b><a href="/docs/linux/man/7-java-wrappers/">java-wrappers</a></b>(7). You therefore benefit from several features; please see the <b><a href="/docs/linux/man/7-java-wrappers/">java-wrappers</a></b>(7) manual page for more information about them.</p>

 <h2>AUTHORS</h2>
<p><b>svgpp</b> is part of <b>batik</b>, written by the Apache Software Foundation.</p>
<p>This manual page was written by Vincent Fourmond &lt;fourmond@debian.org&gt; for the Debian Project, but may be used by others.</p>
 <h2>SEE ALSO</h2>
<p>The web page of <b>batik</b>, http://xml.apache.org/batik</p>
<p><b><a href="/docs/linux/man/7-java-wrappers/">java-wrappers</a></b>(7)</p>
