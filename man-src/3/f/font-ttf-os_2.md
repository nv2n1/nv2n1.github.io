---
title: "Font::TTF::OS_2(3)"
name: "font-ttf-os_2"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-os_2/"
description: "Font::TTF::OS_2 – the OS/2 table in a TTF font"
---

<p>Font::TTF::OS_2 – the OS/2 table in a TTF font</p> <h2>DESCRIPTION</h2>
<p>The OS/2 table has two versions and forms, one an extension of the other. This module supports both forms and the switching between them.</p> <h2>INSTANCE VARIABLES</h2>
<p>No other variables than those in table and those in the standard:</p>

<pre>    Version
    xAvgCharWidth
    usWeightClass
    usWidthClass
    fsType
    ySubscriptXSize
    ySubScriptYSize
    ySubscriptXOffset
    ySubscriptYOffset
    ySuperscriptXSize
    ySuperscriptYSize
    ySuperscriptXOffset
    ySuperscriptYOffset
    yStrikeoutSize
    yStrikeoutPosition
    sFamilyClass
    bFamilyType
    bSerifStyle
    bWeight
    bProportion
    bContrast
    bStrokeVariation
    bArmStyle
    bLetterform
    bMidline
    bXheight
    ulUnicodeRange1
    ulUnicodeRange2
    ulUnicodeRange3
    ulUnicodeRange4
    achVendID
    fsSelection
    usFirstCharIndex
    usLastCharIndex
    sTypoAscender
    sTypoDescender
    sTypoLineGap
    usWinAscent
    usWinDescent
    ulCodePageRange1
    ulCodePageRange2
    xHeight
    CapHeight
    defaultChar
    breakChar
    maxLookups
</pre>
<p>Notice that versions 0, 1, 2 &amp; 3 of the table are supported. Notice also that the Panose variable has been broken down into its elements.</p> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads in the various values from disk (see details of OS/2 table)</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes the table to a file either from memory or by copying.</p> <h3>$t-&gt;XML_element($context, $depth, $key, $value)</h3>
<p>Tidies up the hex values to output them in hex</p> <h3>$t-&gt;XML_end($context, $tag, %attrs)</h3>
<p>Now handle them on the way back in</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h3>$t-&gt;update</h3>
<p>Updates the OS/2 table by getting information from other sources:</p>
<p>Updates the &quot;firstChar&quot; and &quot;lastChar&quot; values based on the MS table in the cmap.</p>
<p>Updates the sTypoAscender, sTypoDescender &amp; sTypoLineGap to be the same values as Ascender, Descender and Linegap from the hhea table (assuming it is dirty) and also sets usWinAscent to be the sum of Ascender+Linegap and usWinDescent to be the negative of Descender.</p> <h3>$t-&gt;guessRangeBits (\%map, [$cp_threshold, [%u_threshold]])</h3>
<p>Set the ulCodePageRange and ulUnicodeRange fields based on characters actually present in the font.</p>
<p>%map is a hash keyed by USV returning non-zero for characters present (e.g. use {'val'} a from Unicode cmap).</p>
<p>The two optional parameters are percentage of characters within the codepage or unicode range that need to be present to constitute coverage. A threshold of 0 causes corresponding range bits to be set if any characters are present at all, while a negative value causes the corresponding range bits to be unchanged. Defaults are 50 and 0, respectively.</p>
<p>For codepage bits, the threshold is percentage of characters between 0xC0 and 0xFF that need to be present to constitute coverage). For codepages other than 1252, characters (e.g., punctuation) that are defined identically to cp1252 are ignored for the purposes of this percentage calculation. Looks only for SBCS codepages, not DBCS.</p>
<p>For Unicode range bits that represent multiple ranges, e.g., bit 29 represents:</p>

<pre>  Latin Extended Additional  1E00-1EFF
  Latin Extended-C           2C60-2C7F
  Latin Extended-D           A720-A7FF
</pre>
<p>the bit will be set if any of these ranges meet the threshold requirement.</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
