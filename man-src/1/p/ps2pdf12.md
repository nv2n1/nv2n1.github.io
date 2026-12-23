---

title: "ps2pdf12(1)"
name: "ps2pdf12"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ps2pdf12/"
description: "ps2pdf – Convert PostScript to PDF using ghostscript ps2pdf12 – Convert PostScript to PDF 1.2 (Acrobat 3-and-later compatible) using ghostscript ps2pdf13 - Convert PostScript to PDF 1.3 (Acrobat 4-and-later compatible) using ghostscript ps2pdf14 - Convert PostScript to PDF 1.4 (Acrobat 5-and-later compatible) using ghostscript"
---

<p>ps2pdf – Convert PostScript to PDF using ghostscript <br/> ps2pdf12 - Convert PostScript to PDF 1.2 (Acrobat 3-and-later compatible) using ghostscript <br/> ps2pdf13 - Convert PostScript to PDF 1.3 (Acrobat 4-and-later compatible) using ghostscript <br/> ps2pdf14 - Convert PostScript to PDF 1.4 (Acrobat 5-and-later compatible) using ghostscript</p> <h2>SYNOPSIS</h2>
<pre><code>ps2pdf [options...] {input.[e]ps|-} [output.pdf|-]
  
  ps2pdf12 [options...] {input.[e]ps|-} [output.pdf|-]
  
  ps2pdf13 [options...] {input.[e]ps|-} [output.pdf|-]
  
  ps2pdf14 [options...] {input.[e]ps|-} [output.pdf|-]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ps2pdf</b> scripts are work-alikes for nearly all the functionality (but not the user interface) of Adobe's Acrobat(TM) Distiller(TM) product: they convert PostScript files to Portable Document Format (PDF) files.</p>
<p>If the output filename is not specified, the output is placed in a file of the same name with a '.pdf' extension in the current working directory. Either the input filename or the output filename can be '-' to request reading from stdin or writing to stdout, respectively, when used as a filter.</p>
<p>The three scripts differ as follows:</p>
<dl> 
<dt>–</dt> 
<dd><b>ps2pdf12</b> will always produce PDF 1.2 output (Acrobat 3-and-later compatible).</dd> 
<dt>–</dt> 
<dd><b>ps2pdf13</b> will always produce PDF 1.3 output (Acrobat 4-and-later compatible).</dd> 
<dt>–</dt> 
<dd><b>ps2pdf14</b> will always produce PDF 1.4 output (Acrobat 5-and-later compatible).</dd> 
<dt>–</dt> 
<dd><b>ps2pdf</b> per se currently produces PDF 1.4 output. However, this may change in the future. If you care about the compatibility level of the output, use <b>ps2pdf12</b>, <b>ps2pdf13</b> or <b>ps2pdf14</b>, or use the <b>-dCompatibilityLevel=1.x</b> switch in the command line.</dd>
</dl>
<p>There are some limitations in <b>ps2pdf</b>'s conversion. See the HTML documentation for more information. A large number of Adobe Distiller(TM) parameters which can be used to control the conversion are also documented there, including instructions for generating PDF/X and PDF/A documents.</p> <h2>OPTIONS</h2>
<p>The <b>ps2pdf</b> scripts use the same options as <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1).</p> <h2>EXAMPLES</h2>
<p>Converting a figure.ps to figure.pdf:</p>
<div><b>ps2pdf</b> <i>figure.ps</i></div>
<p>A conversion with more specifics:</p>
<div><b>ps2pdf</b> -dPDFSETTINGS=/prepress <i>figure.ps proof.pdf</i></div>
<p>Converting as part of a pipe:</p>
<div><b>make_report.pl</b> -t ps | <b>ps2pdf</b> -dCompatibilityLevel=1.3 - - | <b>lpr</b></div> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gs/">gs</a></b>(1), <b><a href="/docs/linux/man/1-ps2pdfwr/">ps2pdfwr</a></b>(1), <br/> VectorDevices.htm in the Ghostscript documentation</p> <h2>BUGS</h2>
<p>See http://bugs.ghostscript.com/ and the Usenet news group comp.lang.postscript.</p> <h2>VERSION</h2>
<p>This document was last revised for Ghostscript version 10.04.0.</p> <h2>AUTHOR</h2>
<p>Artifex Software, Inc. are the primary maintainers of Ghostscript. This manpage by George Ferguson.</p>
