---
title: "stl_header(1)"
name: "stl_header"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stl_header/"
description: "stl_header – stl_header inspects and modifies the header section of an STL file."
---

<p>stl_header – stl_header inspects and modifies the header section of an STL file.</p> <h2>DESCRIPTION</h2>
<p>stl_header inspects and modifies the header section of an STL file.</p>
<p>usage: stl_header [-s &lt;header&gt;] [-o &lt;output file&gt;] &lt;input file&gt;</p>
<dl> 
 
<dd>If both <b>-s</b> and <b>-o</b> flags are specified &lt;input file&gt; is copied to &lt;output file&gt; and its header is set to &lt;header&gt;. If <b>-o</b> is not specified and <b>-s</b> is then the header is set on the input file. If neither <b>-o</b> nor <b>-s</b> is specified, the header of the model is output to the terminal.</dd>
</dl>
