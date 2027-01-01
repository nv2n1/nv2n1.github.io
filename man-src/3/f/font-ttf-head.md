---
title: "Font::TTF::Head(3)"
name: "font-ttf-head"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-head/"
description: "Font::TTF::Head – The head table for a TTF Font"
---

<p>Font::TTF::Head – The head table for a TTF Font</p> <h2>DESCRIPTION</h2>
<p>This is a very basic table with just instance variables as described in the TTF documentation, using the same names. One of the most commonly used is &quot;unitsPerEm&quot;.</p> <h2>INSTANCE VARIABLES</h2>
<p>The &quot;head&quot; table has no internal instance variables beyond those common to all tables and those specified in the standard:</p>

<pre>    version
    fontRevision
    checkSumAdjustment
    magicNumber
    flags
    unitsPerEm
    created
    modified
    xMin
    yMin
    xMax
    yMax
    macStyle
    lowestRecPPEM
    fontDirectionHint
    indexToLocFormat
    glyphDataFormat
</pre>
<p>The two dates are held as an array of two unsigned longs (32-bits)</p> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the table into memory thanks to some utility functions</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes the table to a file either from memory or by copying. If in memory (which is usually) the checkSumAdjustment field is set to 0 as per the default if the file checksum is not to be considered.</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h3>$t-&gt;XML_element($context, $depth, $key, $value)</h3>
<p>Handles date process for the XML exporter</p> <h3>$t-&gt;update</h3>
<p>Updates the head table based on the glyph data and the hmtx table</p> <h3>$t-&gt;getdate($is_create)</h3>
<p>Converts font modification time (or creation time if $is_create is set) to a 32-bit integer as returned from <b>time()</b>. Returns undef if the value is out of range, either before the epoch or after the maximum storable time.</p> <h3>$t-&gt;setdate($time, $is_create)</h3>
<p>Sets the time information for modification (or creation time if $is_create is set) according to the 32-bit time information.</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
