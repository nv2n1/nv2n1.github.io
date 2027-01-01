---
title: "Font::TTF::Maxp(3)"
name: "font-ttf-maxp"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-maxp/"
description: "Font::TTF::Maxp – Maximum Profile table in a font"
---

<p>Font::TTF::Maxp – Maximum Profile table in a font</p> <h2>DESCRIPTION</h2>
<p>A collection of useful instance variables following the TTF standard. Probably the most used being &quot;numGlyphs&quot;. Note that this particular value is foundational and should be kept up to date by the application, it is not updated by &quot;update&quot;.</p>
<p>Handles table versions 0.5, 1.0</p> <h2>INSTANCE VARIABLES</h2>
<p>No others beyond those specified in the standard:</p>

<pre>    numGlyphs
    maxPoints
    maxContours
    maxCompositePoints
    maxCompositeContours
    maxZones
    maxTwilightPoints
    maxStorage
    maxFunctionDefs
    maxInstructionDefs
    maxStackElements
    maxSizeOfInstructions
    maxComponentElements
    maxComponentDepth
</pre> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the table into memory</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes the table to a file either from memory or by copying.</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h3>$t-&gt;update</h3>
<p>Calculates all the maximum values for a font based on the glyphs in the font. Only those fields which require hinting code interpretation are ignored and left as they were read.</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
