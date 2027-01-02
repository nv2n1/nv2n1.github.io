---
title: "rtf2brl(1)"
name: "rtf2brl"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rtf2brl/"
description: "rtf2brl – Translate an RTF file into an embosser-ready Braille file."
---

<p>rtf2brl – Translate an RTF file into an embosser-ready Braille file.</p> <h2>DESCRIPTION</h2>
<p>rtf2brl [OPTION] infile outfile</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print this message</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information</dd>
</dl>
<p>Infile must be a rich-text (rtf) file. The script first calls the `rtf2xml' program, so you must have this installed on your machine. You can find it on the downloads page of www.abilitiessoft.com. rtf2brl produces an xml file with the root element `doc'. This is piped to `xml2brl'. The output file from `xml2brl' contains much of the formatting, including emphasis, of the rtf file.</p> <h2>AUTHOR</h2>
<p>Written by John J. Boyer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2009 ViewPlus Technologies, Inc. <br/> Copyright © 2007,2009 Abilitiessoft, Inc. License LGPL: GNU LGPL &lt;http://gnu.org/licenses/lgpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>rtf2brl</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>rtf2brl</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info liblouisxml</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
