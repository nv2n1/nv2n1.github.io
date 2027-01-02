---
title: "qtbeads(1)"
name: "qtbeads"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qtbeads/"
description: "beads – 2D gel electrophoresis spot detection"
---

<p>beads – 2D gel electrophoresis spot detection</p>
 <h2>SYNOPSIS</h2>
<pre><code>beads [--inverse --steps -p parameter file]... -i INPUT -o OUTPUT</code></pre><h2>DESCRIPTION</h2>
<p>detect and quantify spots in INPUT gel image file.</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>path to the gel image input file</dd> 
<dt><b>-o</b></dt> 
<dd>path to the output file</dd> 
<dt><b>-p</b>, <b>--param</b></dt> 
<dd>path to the parameter file</dd> 
<dt><b>--inverse</b></dt> 
<dd>inverse pixel intensity in the source gel image, must be &quot;true&quot; or &quot;false&quot; (&quot;true&quot; by default)</dd> 
<dt><b>--steps</b></dt> 
<dd>save each image computed by beads at each step of the process into TIFF files. This option can be used to tune parameter file.</dd>
</dl> <h2>OUTPUT</h2>
<p>beads produces several files format as output: xml, txt, jpg, tif and svg. To choose the output file format, just write the corresponding extension in the output filename OUTPUT</p> <h2>AUTHORS</h2>
<p>beads was written by Michel Zivy &lt;michel.zivy@moulon.inra.fr&gt; and Olivier Langella &lt;olivier.langella@moulon.inra.fr&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright CeCILL</p> <h2>SEE ALSO</h2>
<p>The beads homepage : <br/> http://pappso.inra.fr/bioinfo/beads/index.php</p>
