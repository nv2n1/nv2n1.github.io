---

title: "thumbpdf(1)"
name: "thumbpdf"
section: "1"
letter: "t"
url: "/docs/linux/man/1-thumbpdf/"
description: "thumbpdf – generate thumbnail images for a PDF file created with pdftex"
---

<p>thumbpdf – generate thumbnail images for a PDF file created with <b>pdftex</b></p> <h2>SYNOPSIS</h2>
<pre><code>thumbpdf [ OPTION... ] PDF_FILE</code></pre><h2>DESCRIPTION</h2>
<p><b>thumbpdf</b> is used to create thumbnail images of individual pages within a PDF (Portable Document Format) document.</p> <h2>USAGE</h2>
<p>First run <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1) on your document to create a PDF file. Then run <b>thumbpdf</b> to generate the thumbnails, a PDF file containing the thumbnails, and a pdfTeX file to include the thumbnails in the PDF file. Finally, run <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1) on your file again to create the final PDF file.</p>
<p><b>thumbpdf</b> calls <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1) to generate PNG images of the pages within <i>PDF_FILE</i>, and <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1) to create a PDF file containing the thumbnail images.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>print usage</dd> 
<dt><b>--(no)makepng</b></dt> 
<dd>make PNG thumbnail images (default: true)</dd> 
<dt><b>--(no)makepdf</b></dt> 
<dd>generate new PDF file containing the thumbnails (default: true)</dd> 
<dt><b>--(no)makedef</b></dt> 
<dd>create a TeX file for <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1) to read in (default: true)</dd> 
<dt><b>--(no)quiet</b></dt> 
<dd>suppress messages (default: false)</dd> 
<dt><b>--(no)verbose</b></dt> 
<dd>verbose messages (default: false)</dd> 
<dt><b>--(no)debug</b></dt> 
<dd>print debugging information while parsing (default: false)</dd> 
<dt><b>--resolution</b> <i>res</i></dt> 
<dd>resolution for GhostScript step (default: 9)</dd> 
<dt><b>--compress</b> <i>n</i></dt> 
<dd>\pdfcompresslevel for <b>thumbpdf.pdf</b> (0-9; default: 9)</dd> 
<dt><b>--device</b> | <b>png</b><i>dev</i></dt> 
<dd>GhostScript PNG device; <i>dev</i> = `mono´, `gray´, `16´, `256´, `16m´ (default: `png16m´)</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>thumb</i>nn<i>.png</i></dt> 
<dd>PNG thumbnail images</dd> 
<dt><i>thumbpdf.pdf</i></dt> 
<dd>PDF file containing thumbnail images</dd> 
<dt><i>thumbpdf.tex</i></dt> 
<dd>A pdfTeX program to include the thumbnails file</dd> 
<dt><i>thumbpdf.log</i></dt> 
<dd>pdfTeX log file</dd> 
<dt><i>thumbpdf.sty</i></dt> 
<dd>a LaTeX package to be included in files for which a user wants to generate thumbnails</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gs/">gs</a></b>(1), <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1).</p>
<p>Web page: &lt;https://ctan.org/pkg/thumbpdf/&gt;</p> <h2>BUGS</h2>
<p>Submit reports via the bug url on the CTAN package page.</p> <h2>COPYRIGHT</h2>
<p>Copyright �© 1999. <b>thumbpdf</b> is distributed under version 1, or (at your option) a later version of the LaTeX Project Public License.</p> <h2>AUTHOR</h2>
<p><b>thumbpdf</b> was written by Heiko Oberdiek.</p>
<p>This manual page was written by C.M. Connelly for the Debian GNU/Linux system. It is now maintained as part of TeX Live.</p>
