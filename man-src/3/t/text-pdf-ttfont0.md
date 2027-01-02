---
title: "Text::PDF::TTFont0(3)"
name: "text-pdf-ttfont0"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-pdf-ttfont0/"
description: "Text::PDF::TTFont0 – Inherits from PDF::Dict and represents a TrueType Type 0 font within a PDF file."
---

<p>Text::PDF::TTFont0 – Inherits from PDF::Dict and represents a TrueType Type 0 font within a PDF file.</p> <h2>DESCRIPTION</h2>
<p>A font consists of two primary parts in a PDF file: the header and the font descriptor. Whilst two fonts may share font descriptors, they will have their own header dictionaries including encoding and widhth information.</p> <h2>INSTANCE VARIABLES</h2>
<p>There are no instance variables beyond the variables which directly correspond to entries in the appropriate PDF dictionaries.</p> <h2>METHODS</h2> <h3>Text::PDF::TTFont-&gt;new($parent, $fontfname. $pdfname)</h3>
<p>Creates a new font resource for the given fontfile. This includes the font descriptor and the font stream. The $pdfname is the name by which this font resource will be known throughout a particular PDF file.</p>
<p>All font resources are full PDF objects.</p> <h3>out_text($text)</h3>
<p>Returns the string to be put into a content stream for text to be output in this font. The text is assumed to be UTF8 encoded and the return string is a glyph sequence for the text. If subsetting is enabled, then all the glyphs returned are also marked for output.</p> <h3>out_glyphs(@n)</h3>
<p>Marks the glyphs as being needed in the output font when subsetting. Returns a string to render the glyphs as specified.</p> <h3>width($text)</h3>
<p>Returns the width of the string, assuming it to be UTF8 encoded.</p> <h3>outobjdeep($fh, $pdf, %opts)</h3>
<p>Handles the creation of the font stream including subsetting at this point. So if you get this far, that's it for subsetting.</p> <h3>ship_out($pdf)</h3>
<p>Ship this font out to the given $pdf file context</p> <h3>empty</h3>
<p>Empty the font of as much as possible in order to save memory</p>
