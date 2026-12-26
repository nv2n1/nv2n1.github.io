---

title: "pdfmom(1)"
name: "pdfmom"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfmom/"
description: "pdfmom – produce PDF documents using the mom macro package for groff"
---

<p>pdfmom - produce PDF documents using the <i>mom</i> macro package for <i>groff</i></p> <h2>Synopsis</h2>
<table> <tr> <td><code>pdfmom</code></td> <td>[<b>--roff</b>] [<b>-Tpdf</b>] [<i>groff-options</i>] [<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>pdfmom</code></td> <td>[<b>--roff</b>] <b>-Tps</b> [<i>pdfroff-options</i>] [<i>groff-options</i>] [<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>pdfmom</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>pdfmom</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>pdfmom</i> is a wrapper around <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1) that facilitates the production of PDF documents from files formatted with the <i>mom</i> macros.</p>
<p>If the <b>--roff</b> option is used, the wrapper can be used with macro packages other than <i><a href="/docs/linux/man/7-groff_mom/">groff_mom</a></i>(7). This is also true if the wrapper is renamed or linked as a pseudonym; for example, creating a <i>pdfms</i> link pointing to the <i>pdfmom</i> executable makes a wrapper for producing PDFs with the <i>ms</i> package.</p>
<p><i>pdfmom</i> prints to the standard output, so output must usually be redirected to a destination file. The size of the final PDF can be reduced by piping the output through <i><a href="/docs/linux/man/1-ps2pdf/">ps2pdf</a></i>(1).</p>
<p>If called with the <b>-Tpdf</b> option (which is the default), <i>pdfmom</i> processes files using <i>groff</i>'s native PDF driver, <i><a href="/docs/linux/man/1-gropdf/">gropdf</a></i>(1). If <b>-Tps</b> is given, processing is passed over to <i>pdfroff</i>, which uses <i>groff</i>'s PostScript driver. In either case, multiple runs of the source file are performed in order to satisfy any forward references in the document.</p>
<p><i>pdfmom</i> accepts all the same options as <i>groff</i>. If <b>-Tps</b> is given, the options associated with <i>pdfroff</i> are accepted as well. When <i>pdfmom</i> calls <i>pdfroff</i>, the options “<b>-mpdfmark -mom --no-toc</b>” options are implied and should not be given on the command line. Equally, it is not necessary to supply the <b>-mom</b> or <b>-m mom</b> options when <b>-Tps</b> is absent.</p>
<p>PDF integration with the <i>mom</i> macros is discussed in full in the manual “Producing PDFs with <i>groff</i> and <i>mom</i>”, which was itself produced with <i>pdfmom</i>.</p>
<p>If called with the <b>-v</b> or <b>--version</b> options, <i>pdfmom</i> displays its version information and exits. Using the <b>--help</b> option displays a usage message and exits.</p> <h2>Authors</h2>
<p><i>pdfmom</i> was written by <a href="mailto:deri@chuzzlewit.myzen.co.uk">Deri James</a> and <a href="mailto:peter@schaffter.ca">Peter Schaffter</a>, and is maintained by James.</p> <h2>See also</h2>
<dl> 
<dt><i>/usr/share/doc/groff-base/pdf/mom-pdf.pdf</i></dt> 
<dd>“Producing PDFs with <i>groff</i> and <i>mom</i>”, by Deri James and Peter Schaffter. This file, together with its source, <i>mom-pdf.mom</i>, is part of the <i>groff</i> distribution.</dd>
</dl>
<p><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-gropdf/">gropdf</a></i>(1), <i><a href="/docs/linux/man/1-pdfroff/">pdfroff</a></i>(1), <i><a href="/docs/linux/man/1-ps2pdf/">ps2pdf</a></i>(1)</p>
