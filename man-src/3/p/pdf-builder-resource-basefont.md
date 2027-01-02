---
title: "PDF::Builder::Resource::BaseFont(3)"
name: "pdf-builder-resource-basefont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-basefont/"
description: "PDF::Builder::Resource::BaseFont – Base class for font resources"
---

<p>PDF::Builder::Resource::BaseFont – Base class for font resources</p>
<p>Inherits from PDF::Builder::Resource</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $font = PDF::Builder::Resource::BaseFont-&gt;new($pdf, $name)
</pre>

<p>Return a font resource object.</p> <h3>descrByData</h3>
<pre>    $descriptor = $font-&gt;descrByData()
</pre>

<p>Return the font's FontDescriptor key structure based on the font's data.</p> <h2>FONT-MANAGEMENT RELATED METHODS</h2> <h3>fontname</h3>
<pre>    $name = $font-&gt;fontname()
</pre>

<p>Return the font's name (a.k.a. display name).</p> <h3>altname</h3>
<pre>    $name = $font-&gt;altname()
</pre>

<p>Return the font's alternative name (a.k.a. Windows name for a PostScript font).</p> <h3>subname</h3>
<pre>    $name = $font-&gt;subname()
</pre>

<p>Return the font's subname (a.k.a. font variant).</p> <h3>apiname</h3>
<pre>    $name = $font-&gt;apiname()
</pre>

<p>Return the font's name to be used internally (should be equal to $font-&gt;<b>name()</b>).</p> <h3>issymbol</h3>
<pre>    $issymbol = $font-&gt;issymbol()
</pre>

<p>Return the font's symbol flag (i.e., is this a symbol font).</p> <h3>iscff</h3>
<pre>    $iscff = $font-&gt;iscff()
</pre>

<p>Return the font's Compact Font Format flag.</p> <h2>TYPOGRAPHY-RELATED METHODS</h2> <h3>upem</h3>
<pre>    $upem = $font-&gt;upem()
</pre>

<p>Return the font's scaling factor (Units Per em). It is typically 1000 in most fonts, but more recent TTF and OTF fonts often use 2048 units.</p> <h3>fontbbox</h3>
<pre>    ($llx,$lly, $urx,$ury) = $font-&gt;fontbbox()
</pre>

<p>Return the font's bounding box.</p> <h3>capheight</h3>
<pre>    $capheight = $font-&gt;capheight()
</pre>

<p>Return the font's capheight value.</p> <h3>xheight</h3>
<pre>    $xheight = $font-&gt;xheight()
</pre>

<p>Return the font's xheight value.</p> <h3>missingwidth</h3>
<pre>    $missingwidth = $font-&gt;missingwidth()
</pre>

<p>Return the font's missingwidth value.</p> <h3>maxwidth</h3>
<pre>    $maxwidth = $font-&gt;maxwidth()
</pre>

<p>Return the font's maxwidth value.</p> <h3>avgwidth</h3>
<pre>    $avgwidth = $font-&gt;avgwidth()
</pre>

<p>Return the font's avgwidth (average width) value.</p> <h3>flags</h3>
<pre>    $flags = $font-&gt;flags()
</pre>

<p>Return the font's flags value.</p> <h3>stemv</h3>
<pre>    $stemv = $font-&gt;stemv()
</pre>

<p>Return the font's stemv value.</p> <h3>stemh</h3>
<pre>    $stemh = $font-&gt;stemh()
</pre>

<p>Return the font's stemh value.</p> <h3>italicangle</h3>
<pre>    $italicangle = $font-&gt;italicangle()
</pre>

<p>Return the font's italicangle (slant, obliqueness) value.</p> <h3>isfixedpitch</h3>
<pre>    $isfixedpitch = $font-&gt;isfixedpitch()
</pre>

<p>Return the font's isfixedpitch flag.</p> <h3>underlineposition</h3>
<pre>    $underlineposition = $font-&gt;underlineposition()
</pre>

<p>Return the font's underlineposition value.</p> <h3>underlinethickness</h3>
<pre>    $underlinethickness = $font-&gt;underlinethickness()
</pre>

<p>Return the font's underlinethickness value.</p> <h3>ascender</h3>
<pre>    $ascender = $font-&gt;ascender()
</pre>

<p>Return the font's ascender value.</p> <h3>descender</h3>
<pre>    $descender = $font-&gt;descender()
</pre>

<p>Return the font's descender value.</p> <h2>GLYPH-RELATED METHODS</h2> <h3>glyphNames</h3>
<pre>    @names = $font-&gt;glyphNames()
</pre>

<p>Return the defined glyph names of the font.</p> <h3>glyphNum</h3>
<pre>    $glNum = $font-&gt;glyphNum()
</pre>

<p>Return the number of defined glyph names of the font.</p> <h3>uniByGlyph</h3>
<pre>    $uni = $font-&gt;uniByGlyph($char)
</pre>

<p>Return the unicode by glyph name.</p> <h3>uniByEnc</h3>
<pre>    $uni = $font-&gt;uniByEnc($char)
</pre>

<p>Return the Unicode by the font's encoding map.</p> <h3>uniByMap</h3>
<pre>    $uni = $font-&gt;uniByMap($char)
</pre>

<p>Return the Unicode by the font's default map.</p> <h3>encByGlyph</h3>
<pre>    $char = $font-&gt;encByGlyph($glyph)
</pre>

<p>Return the character by the given glyph name of the font's encoding map.</p> <h3>encByUni</h3>
<pre>    $char = $font-&gt;encByUni($uni)
</pre>

<p>Return the character by the given Unicode of the font's encoding map.</p> <h3>mapByGlyph</h3>
<pre>    $char = $font-&gt;mapByGlyph($glyph)
</pre>

<p>Return the character by the given glyph name of the font's default map.</p> <h3>mapByUni</h3>
<pre>    $char = $font-&gt;mapByUni($uni)
</pre>

<p>Return the character by the given Unicode of the font's default map.</p> <h3>glyphByUni</h3>
<pre>    $name = $font-&gt;glyphByUni($unicode)
</pre>

<p>Return the glyph's name by the font's Unicode map. <b>CAUTION:</b> non-standard glyph-names are mapped onto the ms-symbol area (0xF000).</p> <h3>glyphByEnc</h3>
<pre>    $name = $font-&gt;glyphByEnc($char)
</pre>

<p>Return the glyph's name by the font's encoding map.</p> <h3>glyphByMap</h3>
<pre>    $name = $font-&gt;glyphByMap($char)
</pre>

<p>Return the glyph's name by the font's default map.</p> <h3>wxByGlyph</h3>
<pre>    $width = $font-&gt;wxByGlyph($glyph)
</pre>

<p>Return the glyph's width. This is a value, that when divided by 1000 and multiplied by the font size (height in points), gives the advance width to the next character's start. Typically, the width will be under 1000.</p> <h3>wxByUni</h3>
<pre>    $width = $font-&gt;wxByUni($uni)
</pre>

<p>Return the Unicode character's width. This is a value, that when divided by 1000 and multiplied by the font size (height in points), gives the advance width to the next character's start. Typically, the width will be under 1000.</p> <h3>wxByEnc</h3>
<pre>    $width = $font-&gt;wxByEnc($char)
</pre>

<p>Return the character's width based on the current encoding. This is a value, that when divided by 1000 and multiplied by the font size (height in points), gives the advance width to the next character's start. Typically, the width will be under 1000.</p> <h3>wxMissingByEnc</h3>
<pre>    $flag = $font-&gt;wxMissingByEnc($char)
</pre>

<p>Return true if the character's width (based on the current encoding) is supplied by &quot;missing width&quot; of font.</p> <h3>wxByMap</h3>
<pre>    $width = $font-&gt;wxByMap($char)
</pre>

<p>Return the character's width based on the font's default encoding. This is a value, that when divided by 1000 and multiplied by the font size (height in points), gives the advance width to the next character's start. Typically, the width will be under 1000.</p> <h3>width</h3>
<pre>    $wd = $font-&gt;width($text)
</pre>

<p>Return the width of $text as if it were at font size 1 (unscaled). <b>CAUTION:</b> works correctly only if a proper Perl string is used, either in native or UTF-8 format (check utf8-flag).</p> <h3>width_array</h3>
<pre>    @widths = $font-&gt;width_array($text)
</pre>

<p>Return (as an array) the widths of the words in $text as if they were at size 1.</p> <h3>utfByStr</h3>
<pre>    $utf8string = $font-&gt;utfByStr($string)
</pre>

<p>Return the utf8-string from string based on the font's encoding map.</p> <h3>strByUtf</h3>
<pre>    $string = $font-&gt;strByUtf($utf8_string)
</pre>

<p>Return the encoded string from utf8-string based on the font's encoding map.</p> <h3>textByStr</h3>
<pre>    $pdf_string = $font-&gt;textByStr($string)
</pre>

<p>Return a properly formatted representation of $string for use in the PDF.</p> <h3>textByStrKern</h3>
<pre>    $pdf_string = $font-&gt;textByStrKern($string)
</pre>

<p>Return a properly formatted representation of $string, with kerning, for use in the PDF.</p>
