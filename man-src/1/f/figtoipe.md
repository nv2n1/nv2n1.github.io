---

title: "figtoipe(1)"
name: "figtoipe"
section: "1"
letter: "f"
url: "/docs/linux/man/1-figtoipe/"
description: "figtoipe – Convert FIG figures into Ipe format"
---

<p>figtoipe – Convert FIG figures into Ipe format</p> <h2>SYNOPSIS</h2>
<pre><code>figtoipe [-g] [-p preamble] FIGfile XMLfile</code></pre><h2>DESCRIPTION</h2>
<p><b>figtoipe</b> converts files in FIG format (as created, e.g., by <b>xfig</b>) to Ipe's XML format.</p>
<p><b>figtoipe</b> is not complete. The main lacking feature is the conversion of splines. Arc-boxes are replaced by rectangles. Feel free to improve this version!</p>
<p>The drawing models of FIG and Ipe are somewhat different. Ipe does not support depth ordering independent of grouping, pattern fill, and Postscript fonts.</p>
<p><b>figtoipe</b> tries to include images specified in the XFIG file. For JPEG pictures, it tries include the compressed image data into the XML file. For files not recognized as JPEG, <b>anytopnm</b> is called; its output is compressed and included in the XML file. Some output of <b>anytopnm</b> might be rejected (e.g. images larger than 5000x5000 pixels or B&amp;W bitmaps), or misunderstood.</p>
 <h2>OPTIONS</h2>
<p><b>-g</b> group the figure in the output XML</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>tell ipe to crop PDF output to the boundingbox</dd> 
<dt><b>-6</b></dt> 
<dd>write in ipe 6 format instead of ipe 7 format</dd> 
<dt><b>-p <i>latex</i></b></dt> 
<dd>add <i>latex</i> as a preamble to the generated XML file, e.g. <pre>´\usepackage{amsmath}´
    </pre>  </dd>
</dl> <h2>AUTHORS</h2>
<pre>Otfried Cheong
Alexander Bürger &lt;acfb@users.sf.net&gt; (image handling)
</pre>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs using Ipe bugzilla at <i>https://github.com/otfried/ipe-tools/issues</i></p>
 <h2>SEE ALSO</h2>
<p>More information about Ipe can be found in <i>The Ipe Manual</i>, which can be found in your Ipe installation.</p>
 <h2>LICENSE &amp; WARRANTY</h2>
<p><b>figtoipe</b> comes with ABSOLUTELY NO WARRANTY. It is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>See the file <b>gpl.txt</b> accompanying the source for details.</p>
