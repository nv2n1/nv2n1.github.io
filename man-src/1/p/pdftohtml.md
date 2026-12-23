---

title: "pdftohtml(1)"
name: "pdftohtml"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdftohtml/"
description: "pdftohtml – program to convert PDF files into HTML, XML and PNG images"
---

<p>pdftohtml – program to convert PDF files into HTML, XML and PNG images</p> <h2>SYNOPSIS</h2>
<pre><code>pdftohtml [options] &lt;PDF-file&gt; [&lt;HTML-file&gt;
    &lt;XML-file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pdftohtml</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>pdftohtml</b> is a program that converts PDF documents into HTML. It generates its output in the current working directory. If <i>PDF-file</i> is ´-', it reads the PDF file from stdin.</p> <h2>OPTIONS</h2>
<p>A summary of options are included below.</p>
<dl> 
<dt><b>-h, -help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-f &lt;int&gt;</b></dt> 
<dd>first page to print</dd> 
<dt><b>-l &lt;int&gt;</b></dt> 
<dd>last page to print</dd> 
<dt><b>-q</b></dt> 
<dd>do not print any messages or errors</dd> 
<dt><b>-v</b></dt> 
<dd>print copyright and version info</dd> 
<dt><b>-p</b></dt> 
<dd>exchange .pdf links with .html</dd> 
<dt><b>-c</b></dt> 
<dd>generate complex output</dd> 
<dt><b>-s</b></dt> 
<dd>generate single HTML that includes all pages</dd> 
<dt><b>-dataurls</b></dt> 
<dd>use data URLs instead of external images in HTML. No available in all platforms</dd> 
<dt><b>-i</b></dt> 
<dd>ignore images</dd> 
<dt><b>-noframes</b></dt> 
<dd>generate no frames. Not supported in complex output mode.</dd> 
<dt><b>-stdout</b></dt> 
<dd>use standard output</dd> 
<dt><b>-zoom &lt;fp&gt;</b></dt> 
<dd>zoom the PDF document (default 1.5) (1 means 72 DPI)</dd> 
<dt><b>-xml</b></dt> 
<dd>output for XML post-processing</dd> 
<dt><b>-noroundcoord</b></dt> 
<dd>do not round coordinates (with XML output only)</dd> 
<dt><b>-enc &lt;string&gt;</b></dt> 
<dd>output text encoding name</dd> 
<dt><b>-opw &lt;string&gt;</b></dt> 
<dd>owner password (for encrypted files)</dd> 
<dt><b>-upw &lt;string&gt;</b></dt> 
<dd>user password (for encrypted files)</dd> 
<dt><b>-hidden</b></dt> 
<dd>force hidden text extraction</dd> 
<dt><b>-fmt</b></dt> 
<dd>image file format for Splash output (png or jpg). If complex is selected, but -fmt is not specified, -fmt png will be assumed</dd> 
<dt><b>-nomerge</b></dt> 
<dd>do not merge paragraphs</dd> 
<dt><b>-nodrm</b></dt> 
<dd>override document DRM settings</dd> 
<dt><b>-wbt &lt;fp&gt;</b></dt> 
<dd>adjust the word break threshold percent. Default is 10. Word break occurs when distance between two adjacent characters is greater than this percent of character height.</dd> 
<dt><b>-fontfullname</b></dt> 
<dd>outputs the font name without any substitutions.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Pdftohtml was developed by Gueorgui Ovtcharov and Rainer Dorsch. It is based and benefits a lot from Derek Noonburg's xpdf package.</p>
<p>This manual page was written by Søren Boll Overgaard &lt;boll@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdfdetach/">pdfdetach</a></b>(1), <b><a href="/docs/linux/man/1-pdffonts/">pdffonts</a></b>(1), <b><a href="/docs/linux/man/1-pdfimages/">pdfimages</a></b>(1), <b><a href="/docs/linux/man/1-pdfinfo/">pdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-pdftocairo/">pdftocairo</a></b>(1), <b><a href="/docs/linux/man/1-pdftoppm/">pdftoppm</a></b>(1), <b><a href="/docs/linux/man/1-pdftops/">pdftops</a></b>(1), <b><a href="/docs/linux/man/1-pdftotext/">pdftotext</a></b>(1) <b><a href="/docs/linux/man/1-pdfseparate/">pdfseparate</a></b>(1), <b><a href="/docs/linux/man/1-pdfsig/">pdfsig</a></b>(1), <b><a href="/docs/linux/man/1-pdfunite/">pdfunite</a></b>(1)</p>
