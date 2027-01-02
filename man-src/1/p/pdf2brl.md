---
title: "pdf2brl(1)"
name: "pdf2brl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdf2brl/"
description: "pdf2brl – Translate a PDF file into an embosser-ready Braille file."
---

<p>pdf2brl – Translate a PDF file into an embosser-ready Braille file.</p> <h2>DESCRIPTION</h2>
<p>pdf2brl [options] infile outfile</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print this message</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information</dd>
</dl>
<p>Infile must be a pdf file. The script first calls the `pdftotext' program, so you must have this installed on your machine. It is part of xpdf. `pdftotext' is called with the '-raw' and '-' options, which cause it to place its output on stdout. This is piped to `xml2brl', which is called with the '-p' option, since output from `pdftotext' is likely to be poorly formatted. The output file from `xml2brl' is mostly in sensible paragraphs.</p> <h2>AUTHOR</h2>
<p>Written by John J. Boyer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2009 ViewPlus Technologies, Inc. <br/> Copyright © 2007,2009 JJB Software, Inc. License LGPL: GNU LGPL &lt;http://gnu.org/licenses/lgpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>pdf2brl</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>pdf2brl</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info liblouisxml</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
