---
title: "Font::TTF::PCLT(3)"
name: "font-ttf-pclt"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-pclt/"
description: "Font::TTF::PCLT – PCLT TrueType font table"
---

<p>Font::TTF::PCLT – PCLT TrueType font table</p> <h2>DESCRIPTION</h2>
<p>The PCLT table holds various pieces HP-PCL specific information. Information here is generally not used by other software, except for the xHeight and CapHeight which are stored here (if the table exists in a font).</p> <h2>INSTANCE VARIABLES</h2>
<p>Only from table and the standard:</p>

<pre>    version
    FontNumber
    Pitch
    xHeight
    Style
    TypeFamily
    CapHeight
    SymbolSet
    Typeface
    CharacterComplement
    FileName
    StrokeWeight
    WidthType
    SerifStyle
</pre>
<p>Notice that &quot;Typeface&quot;, &quot;CharacterComplement&quot; and &quot;FileName&quot; return arrays of unsigned characters of the appropriate length</p> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the table into memory thanks to some utility functions</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes the table to a file either from memory or by copying.</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
