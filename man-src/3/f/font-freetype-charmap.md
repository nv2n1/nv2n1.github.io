---
title: "Font::FreeType::CharMap(3)"
name: "font-freetype-charmap"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-freetype-charmap/"
description: "Font::FreeType::CharMap – character map from font typefaces loaded from Font::FreeType"
---

<p>Font::FreeType::CharMap – character map from font typefaces loaded from Font::FreeType</p> <h2>SYNOPSIS</h2>
<pre><code>    use Font::FreeType;
    my $freetype = Font::FreeType-&gt;new;
    my $face = $freetype-&gt;face('Vera.ttf');
    my $charmap = $face-&gt;charmap;
    say $charmap-&gt;platform_id;
    say $charmap-&gt;encoding_id;
    say $charmap-&gt;encoding;</code></pre><h2>DESCRIPTION</h2>
<p>A charmap is used to translate character codes in a given encoding into glyph indexes for its parent's face. Some font formats may provide several charmaps per font.</p> <h2>CONSTANTS</h2>
<p>The following encoding constants are exported by default by Font::FreeType. See freetype documentation &lt;http://www.freetype.org/freetype2/docs/reference/ft2-base_interface.html#FT_Encoding&gt;</p> <h3>FT_ENCODING_NONE</h3> <h3>FT_ENCODING_UNICODE</h3> <h3>FT_ENCODING_MS_SYMBOL</h3> <h3>FT_ENCODING_SJIS</h3> <h3>FT_ENCODING_GB2312</h3> <h3>FT_ENCODING_BIG5</h3> <h3>FT_ENCODING_WANSUNG</h3> <h3>FT_ENCODING_JOHAB</h3> <h3>FT_ENCODING_ADOBE_LATIN_1</h3> <h3>FT_ENCODING_ADOBE_STANDARD</h3> <h3>FT_ENCODING_ADOBE_EXPERT</h3> <h3>FT_ENCODING_ADOBE_CUSTOM</h3> <h3>FT_ENCODING_APPLE_ROMAN</h3> <h3>FT_ENCODING_OLD_LATIN_2</h3> <h3>FT_ENCODING_MS_SJIS</h3>
<p>Same as FT_ENCODING_SJIS. Deprecated.</p> <h3>FT_ENCODING_MS_GB2312</h3>
<p>Same as FT_ENCODING_GB2312. Deprecated.</p> <h3>FT_ENCODING_MS_BIG5</h3>
<p>Same as FT_ENCODING_BIG5. Deprecated.</p> <h3>FT_ENCODING_MS_WANSUNG</h3>
<p>Same as FT_ENCODING_WANSUNG. Deprecated.</p> <h3>FT_ENCODING_MS_JOHAB</h3>
<p>Same as FT_ENCODING_JOHAB. Deprecated.</p> <h2>METHODS</h2>
<dl> 
<dt>platform_id</dt> 
<dd>An ID number describing the platform for the following encoding ID. This comes directly from the TrueType specification and should be emulated for other formats. <p>For details please refer to the TrueType or OpenType specification.</p> </dd> 
<dt>encoding_id</dt> 
<dd>A platform specific encoding number. This also comes from the TrueType specification and should be emulated similarly. <p>For details please refer to the TrueType or OpenType specification.</p> </dd> 
<dt>encoding</dt> 
<dd>An FreeType Encoding tag (constant) identifying the charmap.</dd>
</dl>
