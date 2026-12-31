---

title: "ipetoipe(1)"
name: "ipetoipe"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipetoipe/"
description: "ipetoipe – Convert between Ipe file formats"
---

<p>ipetoipe – Convert between Ipe file formats</p> <h2>SYNOPSIS</h2>
<pre><code>ipetoipe ( -pdf | -xml ) { options } input-file [ output-file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ipetoipe</b> converts between the two Ipe file formats XML and PDF. Options are:</p>
<dl> 
<dt><b>-pdf</b></dt> 
<dd>convert to PDF format</dd> 
<dt><b>-xml</b></dt> 
<dd>convert to XML format</dd> 
<dt><b>-export</b></dt> 
<dd>do not include Ipe markup in the output file. <br/> <i>Warning:</i> this means that Ipe will not be able to read the resulting output file.</dd> 
<dt><b>-pages</b> <i>from</i>-<i>to</i></dt> 
<dd>restrict exporting to PDF to this page range. This implies the <b>-export</b> option.</dd> 
<dt><b>-view</b> <i>page</i>-<i>view</i></dt> 
<dd>only export this single view from the document. This implies the <b>-export</b> option.</dd> 
<dt><b>-markedview</b></dt> 
<dd>create a PDF page only for the marked views of marked Ipe pages. This is for instance convenient for making handouts for slides used in a presentation. This implies the <b>-export</b> option.</dd> 
<dt><b>-runlatex</b></dt> 
<dd>run Latex even for XML output. This has the effect of including the dimensions of each text object in the XML file.</dd> 
<dt><b>-nozip</b></dt> 
<dd>do not compress streams in PDF or Postscript output.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>ipetoipe</b> respects the following environment variables:</p>

<dl> 
<dt><b>IPELATEXDIR</b></dt> 
<dd>the directory where <b>ipetoipe</b> runs Pdflatex.  </dd> 
<dt><b>IPELATEXPATH</b></dt> 
<dd>the directory containing pdflatex and xelatex. If not set, they are searched for on the path.  </dd> 
<dt><b>IPEDEBUG</b></dt> 
<dd>set this to 1 for debugging output.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Otfried Cheong</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs using Ipe bugzilla at <i>http://ipe.otfried.org/bugzilla.html</i></p>
 <h2>SEE ALSO</h2>
<p>Ipe is documented fully in <i>The Ipe Manual</i>, which is available online at <i>http://ipe.otfried.org/manual/manual.html .</i></p>
