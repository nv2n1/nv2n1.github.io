---
title: "Text::PDF::SFont(3)"
name: "text-pdf-sfont"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-pdf-sfont/"
description: "Text::PDF::SFont – PDF Standard inbuilt font resource object. Inherits from Text::PDF::Dict"
---

<p>Text::PDF::SFont – PDF Standard inbuilt font resource object. Inherits from Text::PDF::Dict</p> <h2>METHODS</h2> <h3>Text::PDF::SFont-&gt;new($parent, $name, $pdfname)</h3>
<p>Creates a new font object with given parent and name. The name must be from one of the core 14 base fonts included with PDF. These are:</p>

<pre>    Courier,     Courier-Bold,   Courier-Oblique,   Courier-BoldOblique
    Times-Roman, Times-Bold,     Times-Italic,      Times-BoldItalic
    Helvetica,   Helvetica-Bold, Helvetica-Oblique, Helvetica-BoldOblique
    Symbol,      ZapfDingbats
</pre>
<p>The $pdfname is the name that this particular font object will be referenced by throughout the PDF file. If you want to play silly games with naming, then you can write the code to do it!</p>
<p>All fonts in this system are full PDF objects.</p> <h2>BUGS</h2>
<p>Currently no width support for Symbol or ZapfDingbats, I haven't got my head around the AFMs yet.</p>
<p>MacExpertEncoding not supported yet (I don't have the width info for any of the fonts)</p> <h3>$f-&gt;width($text)</h3>
<p>Returns the width of the text in em.</p> <h3>$f-&gt;trim($text, $len)</h3>
<p>Trims the given text to the given length (in em) returning the trimmed text</p> <h3>$f-&gt;out_text($text)</h3>
<p>Acknowledges the text to be output for subsetting purposes, etc.</p>
