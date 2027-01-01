---
title: "PDF::API2::Resource::BaseFont(3)"
name: "pdf-api2-resource-basefont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-resource-basefont/"
description: "PDF::API2::Resource::BaseFont – Base class for font resources"
---

<p>PDF::API2::Resource::BaseFont – Base class for font resources</p> <h2>METHODS</h2>
<dl> 
<dt>$font = PDF::API2::Resource::BaseFont-&gt;new($pdf, $name)</dt> 
<dd>Return a font resource object.</dd> 
<dt>$descriptor = $font-&gt;<b>descrByData()</b></dt> 
<dd>Return the font's FontDescriptor key structure based on the font's data.</dd>
</dl> <h2>FONT-MANAGEMENT RELATED METHODS</h2>
<dl> 
<dt>$name = $font-&gt;<b>fontname()</b></dt> 
<dd>Return the font's name (a.k.a. display name).</dd> 
<dt>$name = $font-&gt;<b>altname()</b></dt> 
<dd>Return the font's alternative name (a.k.a. Windows name for a postscript font).</dd> 
<dt>$name = $font-&gt;<b>subname()</b></dt> 
<dd>Return the font's subname (a.k.a. font variant, schriftschnitt).</dd> 
<dt>$name = $font-&gt;<b>apiname()</b></dt> 
<dd>Return the font's name to be used internally (should be equal to $font-&gt;<b>name()</b>).</dd> 
<dt>$issymbol = $font-&gt;<b>issymbol()</b></dt> 
<dd>Return the font's symbol flag.</dd> 
<dt>$iscff = $font-&gt;<b>iscff()</b></dt> 
<dd>Return the font's Compact Font Format flag.</dd>
</dl> <h2>TYPOGRAPHY RELATED METHODS</h2>
<dl> 
<dt>($llx, $lly, $urx, $ury) = $font-&gt;<b>fontbbox()</b></dt> 
<dd>Return the font's bounding box.</dd> 
<dt>$capheight = $font-&gt;<b>capheight()</b></dt> 
<dd>Return the font's capheight value.</dd> 
<dt>$xheight = $font-&gt;<b>xheight()</b></dt> 
<dd>Return the font's xheight value.</dd> 
<dt>$missingwidth = $font-&gt;<b>missingwidth()</b></dt> 
<dd>Return the font's missingwidth value.</dd> 
<dt>$maxwidth = $font-&gt;<b>maxwidth()</b></dt> 
<dd>Return the font's maxwidth value.</dd> 
<dt>$avgwidth = $font-&gt;<b>avgwidth()</b></dt> 
<dd>Return the font's avgwidth value.</dd> 
<dt>$flags = $font-&gt;<b>flags()</b></dt> 
<dd>Return the font's flags value.</dd> 
<dt>$stemv = $font-&gt;<b>stemv()</b></dt> 
<dd>Return the font's stemv value.</dd> 
<dt>$stemh = $font-&gt;<b>stemh()</b></dt> 
<dd>Return the font's stemh value.</dd> 
<dt>$italicangle = $font-&gt;<b>italicangle()</b></dt> 
<dd>Return the font's italicangle value.</dd> 
<dt>$isfixedpitch = $font-&gt;<b>isfixedpitch()</b></dt> 
<dd>Return the font's isfixedpitch flag.</dd> 
<dt>$underlineposition = $font-&gt;<b>underlineposition()</b></dt> 
<dd>Return the font's underlineposition value.</dd> 
<dt>$underlinethickness = $font-&gt;<b>underlinethickness()</b></dt> 
<dd>Return the font's underlinethickness value.</dd> 
<dt>$ascender = $font-&gt;<b>ascender()</b></dt> 
<dd>Return the font's ascender value.</dd> 
<dt>$descender = $font-&gt;<b>descender()</b></dt> 
<dd>Return the font's descender value.</dd>
</dl> <h2>GLYPH RELATED METHODS</h2>
<dl> 
<dt>@names = $font-&gt;<b>glyphNames()</b></dt> 
<dd>Return the defined glyph names of the font.</dd> 
<dt>$glNum = $font-&gt;<b>glyphNum()</b></dt> 
<dd>Return the number of defined glyph names of the font.</dd> 
<dt>$uni = $font-&gt;uniByGlyph($char)</dt> 
<dd>Return the unicode by glyph name.</dd> 
<dt>$uni = $font-&gt;uniByEnc($char)</dt> 
<dd>Return the unicode by the fonts encoding map.</dd> 
<dt>$uni = $font-&gt;uniByMap($char)</dt> 
<dd>Return the unicode by the font's default map.</dd> 
<dt>$char = $font-&gt;encByGlyph($glyph)</dt> 
<dd>Return the character by the given glyph name of the font's encoding map.</dd> 
<dt>$char = $font-&gt;encByUni($uni)</dt> 
<dd>Return the character by the given unicode of the font's encoding map.</dd> 
<dt>$char = $font-&gt;mapByGlyph($glyph)</dt> 
<dd>Return the character by the given glyph name of the font's default map.</dd> 
<dt>$char = $font-&gt;mapByUni($uni)</dt> 
<dd>Return the character by the given unicode of the fonts default map.</dd> 
<dt>$name = $font-&gt;glyphByUni($uni)</dt> 
<dd>Return the glyph's name by the font's unicode map. <b>BEWARE:</b> non-standard glyph-names are mapped onto the ms-symbol area (0xF000).</dd> 
<dt>$name = $font-&gt;glyphByEnc($char)</dt> 
<dd>Return the glyph's name by the font's encoding map.</dd> 
<dt>$name = $font-&gt;glyphByMap($char)</dt> 
<dd>Return the glyph's name by the font's default map.</dd> 
<dt>$width = $font-&gt;wxByGlyph($glyph)</dt> 
<dd>Return the glyph's width.</dd> 
<dt>$width = $font-&gt;wxByUni($uni)</dt> 
<dd>Return the unicode's width.</dd> 
<dt>$width = $font-&gt;wxByEnc($char)</dt> 
<dd>Return the character's width based on the current encoding.</dd> 
<dt>$width = $font-&gt;wxByMap($char)</dt> 
<dd>Return the character's width based on the font's default encoding.</dd> 
<dt>$wd = $font-&gt;width($text)</dt> 
<dd>Return the width of $text as if it were at size 1.</dd> 
<dt>@widths = $font-&gt;width_array($text)</dt> 
<dd>Return the widths of the words in $text as if they were at size 1.</dd>
</dl> <h2>STRING METHODS</h2>
<dl> 
<dt>$utf8_string = $font-&gt;utfByStr($string)</dt> 
<dd>Return the utf8-string from string based on the font's encoding map.</dd> 
<dt>$string = $font-&gt;strByUtf($utf8_string)</dt> 
<dd>Return the encoded string from utf8-string based on the font's encoding map.</dd> 
<dt>$pdf_string = $font-&gt;textByStr($text)</dt> 
<dd>Return a properly formatted representation of $text for use in the PDF.</dd>
</dl>
