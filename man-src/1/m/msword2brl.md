---
title: "msword2brl(1)"
name: "msword2brl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msword2brl/"
description: "msword2brl – Translate an MS Word file into an embosser-ready Braille file."
---

<p>msword2brl – Translate an MS Word file into an embosser-ready Braille file.</p> <h2>DESCRIPTION</h2>
<p>msword2brl [OPTION] infile outfile</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print this message</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information</dd>
</dl>
<p>Infile must be a Microsoft Word file. The script first calls the `antiword' program, so you must have this installed on your machine. `antiword' is called with `-x db', which causes the output to be in docbook format. This is piped to `xml2brl'. The output file from `xml2brl' contains much of the formatting, including emphasis, of the word file.</p> <h2>AUTHOR</h2>
<p>Written by John J. Boyer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2007 ViewPlus Technologies, Inc. <br/> Copyright © 2007,2008 JJB Software, Inc. License LGPL: GNU LGPL &lt;http://gnu.org/licenses/lgpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>msword2brl</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>msword2brl</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info liblouisxml</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
