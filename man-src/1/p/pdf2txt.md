---
title: "pdf2txt(1)"
name: "pdf2txt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdf2txt/"
description: "pdf2txt – extracts text contents of PDF files"
---

<p>pdf2txt – extracts text contents of PDF files</p> <h2>SYNOPSIS</h2>
<pre><code>pdf2txt [option...] file...</code></pre><h2>DESCRIPTION</h2>
<p><b>pdf2txt</b> extracts text contents from a PDF file. It extracts all the text that is to be rendered programmatically, i.e. text represented as ASCII or Unicode strings. It cannot recognize text drawn as images that would require optical character recognition. It also extracts the corresponding locations, font names, font sizes, writing direction (horizontal or vertical) for each text portion. You need to provide a password for protected PDF documents when its access is restricted. You cannot extract any text from a PDF document which does not have extraction permission.</p> <h2>OPTIONS</h2>
<p><b>-o </b><b></b><i>file</i></p>
<p>Specifies the output file name. The default is to print the extracted contents to standard output in text format.</p>
<p><b>-p </b><b></b><i>pageno</i><b></b><i>[,pageno,...]</i></p>
<p>Specifies the comma-separated list of the page numbers to be extracted. Page numbers start at one. By default, it extracts text from all the pages.</p>
<p><b>-c </b><b></b><i>codec</i></p>
<p>Specifies the output codec.</p>
<p><b>-t </b><b></b><i>type</i></p>
<p>Specifies the output format. The following formats are currently supported:</p><p>text</p>
<p>Text format. This is the default.</p>
<p>html</p>
<p>HTML format. It is not recommended.</p>
<p>xml</p>
<p>XML format. It provides the most information.</p>
<p>tag</p>
<p>“Tagged PDF” format. A tagged PDF has its own contents annotated with HTML-like tags. <b>pdf2txt</b> tries to extract its content streams rather than inferring its text locations. Tags used here are defined in the <b>PDF Reference, Sixth Edition</b>[1] (§10.7 “Tagged PDF”).</p> <p><b>-D </b><b></b><i>writing-mode</i></p>
<p>Specifies the writing mode of text outputs:</p><p>lr-tb</p>
<p>Left-to-right, top-to-bottom.</p>
<p>tb-rl</p>
<p>Top-to-bottom, right-to-left.</p>
<p>auto</p>
<p>Determine writing mode automatically</p> <p><b>-M </b><b></b><i>char-margin</i>, <b>-L </b><b></b><i>line-margin</i>, <b>-W </b><b></b><i>word-margin</i></p>
<p>These are the parameters used for layout analysis. In an actual PDF file, text portions might be split into several chunks in the middle of its running, depending on the authoring software. Therefore, text extraction needs to splice text chunks. In the figure below, two text chunks whose distance is closer than the <i>char-margin</i> is considered continuous and get grouped into one. Also, two lines whose distance is closer than the <i>line-margin</i> is grouped as a text box, which is a rectangular area that contains a “cluster” of text portions. Furthermore, it may be required to insert blank characters (spaces) as necessary if the distance between two words is greater than the <i>word-margin</i>, as a blank between words might not be represented as a space, but indicated by the positioning of each word.</p><p>Each value is specified not as an actual length, but as a proportion of the length to the size of each character in question. The default values are <i>char-margin</i> = 1.0, <i>line-margin</i> = 0.3, and <i>W = 0.2</i>, respectively.</p> <p><b>-n</b></p>
<p>Suppress layout analysis.</p>
<p><b>-A</b></p>
<p>Force layout analysis for all the text strings, including text contained in figures.</p>
<p><b>-V</b></p>
<p>Enable detection of vertical writing.</p>
<p><b>-s </b><b></b><i>scale</i></p>
<p>Specifies the output scale. This option can be used in HTML format only.</p>
<p><b>-m </b><b></b><i>n</i></p>
<p>Specifies the maximum number of pages to extract. By default, all the pages in a document are extracted.</p>
<p><b>-P </b><b></b><i>password</i></p>
<p>Provides the user password to access PDF contents.</p>
<p><b>-d</b></p>
<p>Increase the debug level.</p> <h2>EXAMPLES</h2>
<p>Extract text as an HTML file whose filename is output.html:</p>
 <pre>$ <b>pdf2txt</b> -o output.html samples/naacl06-shinyama.pdf</pre> <p>Extract a Japanese HTML file in vertical writing:</p>
 <pre>$ <b>pdf2txt</b> -c euc-jp -D tb-rl -o output.html samples/jo.pdf</pre> <p>Extract text from an encrypted PDF file:</p>
 <pre>$ <b>pdf2txt</b> -P mypassword -o output.txt secret.pdf</pre>  <h2>SEE ALSO</h2>
<p><b>dumppdf</b>(1)</p> <h2>AUTHORS</h2>
<p><b>Jakub Wilk</b> &lt;jwilk@debian.org&gt;</p>
<p>Wrote this manual page for the Debian system.</p>
<p><b>Yusuke Shinyama</b> &lt;yusuke@cs.nyu.edu&gt;</p>
<p>Author of PDFMiner and its original HTML documentation.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>PDF Reference, Sixth Edition</dd>
</dl>
<p>http://www.adobe.com/devnet/acrobat/pdfs/pdf_reference_1-7.pdf</p>
