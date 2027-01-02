---
title: "Text::PDF::TTFont(3)"
name: "text-pdf-ttfont"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-pdf-ttfont/"
description: "Text::PDF::TTFont – Inherits from Text::PDF::Dict and represents a TrueType font within a PDF file."
---

<p>Text::PDF::TTFont – Inherits from Text::PDF::Dict and represents a TrueType font within a PDF file.</p> <h2>DESCRIPTION</h2>
<p>A font consists of two primary parts in a PDF file: the header and the font descriptor. Whilst two fonts may share font descriptors, they will have their own header dictionaries including encoding and widhth information.</p> <h2>INSTANCE VARIABLES</h2>
<p>There are no instance variables beyond the variables which directly correspond to entries in the appropriate PDF dictionaries.</p> <h2>METHODS</h2> <h3>Text::PDF::TTFont-&gt;new($parent, $fontfname, $pdfname, %opts)</h3>
<p>Creates a new font resource for the given fontfile. This includes the font descriptor and the font stream. The $pdfname is the name by which this font resource will be known throughtout a particular PDF file.</p>
<p>All font resources are full PDF objects.</p> <h3>$t-&gt;width($text)</h3>
<p>Measures the width of the given text according to the widths in the font</p> <h3>$t-&gt;trim($text, $len)</h3>
<p>Trims the given text to the given length (in per mille em) returning the trimmed text</p> <h3>$t-&gt;out_text($text)</h3>
<p>Indicates to the font that the text is to be output and returns the text to be output</p> <h3>$f-&gt;copy</h3>
<p>Copies the font object excluding the name, widths and encoding, etc.</p> <h2>TITLE</h2>
<p>Text::PDF::TTIOString - internal IO type handle for string output for font embedding. This code is ripped out of IO::Scalar, to save the direct dependence for so little. See IO::Scalar for details</p>
