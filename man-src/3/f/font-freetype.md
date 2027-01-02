---
title: "Font::FreeType(3)"
name: "font-freetype"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-freetype/"
description: "Font::FreeType – read font files and render glyphs from Perl using FreeType2"
---

<p>Font::FreeType – read font files and render glyphs from Perl using FreeType2</p> <h2>SYNOPSIS</h2>
<pre><code>    use Font::FreeType;
    my $freetype = Font::FreeType-&gt;new;
    my $face = $freetype-&gt;face('Vera.ttf');
    $face-&gt;set_char_size(24, 24, 100, 100);
    my $glyph = $face-&gt;glyph_from_char('A');</code></pre><h2>DESCRIPTION</h2>
<p>This module allows Perl programs to conveniently read information from font files. All the font access is done through the FreeType2 library, which supports many formats. It can render images of characters with high-quality hinting and antialiasing, extract metrics information, and extract the outlines of characters in scalable formats like TrueType.</p>
<p>Warning: this module is currently in 'beta' stage. It'll be another release or two before it stabilizes. The API may change in ways that break programs based on it, but I don't think it will change much. Some of the values returned may be wrong, or not scaled correctly. See the <i>TODO</i> file to get a handle on how far along this work is. Contributions welcome, particularly if you know more than I do (which isn't much) about fonts and the FreeType2 library.</p>
<p>The Font::FreeType API is not intended to replicate the C API of the FreeType library -- it offers a much more Perl-friendly interface.</p>
<p>The quickest way to get started with this library is to look at the examples in the <i>examples</i> directory of the distribution. Full details of the API are contained in this documentation, and (more importantly) the documentation for the Font::FreeType::Face and Font::FreeType::Glyph classes.</p>
<p>To use the library, first create a Font::FreeType object. This can be used to load <b>faces</b> from files, for example:</p>

<pre>    my $freetype = Font::FreeType-&gt;new;
    my $face = $freetype-&gt;face('Vera.ttf');
</pre>
<p>If your font is scalable (i.e., not a bitmapped font) then set the size and resolution you want to see it at, for example 24pt at 100dpi:</p>

<pre>    $face-&gt;set_char_size(24, 24, 100, 100);
</pre>
<p>Then load a particular glyph (an image of a character), either by character code (in Unicode) or the actual character:</p>

<pre>    my $glyph = $face-&gt;glyph_from_char_code(65);
    my $glyph = $face-&gt;glyph_from_char('A');
</pre>
<p>Glyphs can be rendered to bitmap images, among other things:</p>

<pre>    my $bitmap = $glyph-&gt;bitmap;
</pre>
<p>See the documentation for Font::FreeType::Glyph for details of the format of the bitmap array reference that returns, and for other ways to get information about a glyph.</p> <h2>METHODS</h2>
<p>Unless otherwise stated, all methods will die if there is an error.</p>
<dl> 
<dt><b>new()</b></dt> 
<dd>Create a new 'instance' of the freetype library and return the object. This is a class method, which doesn't take any arguments. If you only want to load one face, then it's probably not even worth saving the object to a variable:  <pre>    my $face = Font::FreeType-&gt;new-&gt;face('Vera.ttf');
    </pre> </dd> 
<dt>face(<i>filename</i>, <i>%options</i><i></i>)</dt> 
<dd>Return a Font::FreeType::Face object representing a font face from the specified file. <p>The &quot;index&quot; option specifies which face to load from the file. It defaults to 0, and since most fonts only contain one face it rarely needs to be provided.</p> <p>The &quot;load_flags&quot; option takes various flags which alter the way glyphs are loaded. The default is usually OK for rendering fonts to bitmap images. When extracting outlines from fonts, be sure to set the FT_LOAD_NO_HINTING flag.</p> <p>The following load flags are available. They can be combined with the bitwise OR operator (&quot;|&quot;). The symbols are exported by the module and so will be available once you do &quot;use Font::FreeType&quot;.</p> </dd>
</dl> <dl> 
<dt>FT_LOAD_DEFAULT</dt> 
<dd>The same as doing nothing special.</dd> 
<dt>FT_LOAD_COMPUTE_METRICS</dt> 
<dd>Compute glyph metrics from the glyph data, without the use of bundled metrics tables (for example, the 'hdmx' table in TrueType fonts). This flag is mainly used by font validating or font editing applications, which need to ignore, verify, or edit those tables. <p>This option is only available with FreeType 2.6.1 or newer.</p> </dd> 
<dt>FT_LOAD_CROP_BITMAP</dt> 
<dd>Remove extraneous black bits round the edges of bitmaps when loading embedded bitmaps.</dd> 
<dt>FT_LOAD_FORCE_AUTOHINT</dt> 
<dd>Use FreeType's own automatic hinting algorithm rather than the normal TrueType one. Probably only useful for testing the FreeType library.</dd> 
<dt>FT_LOAD_IGNORE_GLOBAL_ADVANCE_WIDTH</dt> 
<dd>Probably only useful for loading fonts with wrong metrics.</dd> 
<dt>FT_LOAD_IGNORE_TRANSFORM</dt> 
<dd>Don't transform glyphs. This module doesn't yet have support for transformations.</dd> 
<dt>FT_LOAD_LINEAR_DESIGN</dt> 
<dd>Don't scale the metrics.</dd> 
<dt>FT_LOAD_NO_AUTOHINT</dt> 
<dd>Don't use the FreeType autohinting algorithm. Hinting with other algorithms (such as the TrueType one) will still be done if possible. Apparently some fonts look worse with the autohinter than without any hinting. <p>This option is only available with FreeType 2.1.3 or newer.</p> </dd> 
<dt>FT_LOAD_NO_BITMAP</dt> 
<dd>Don't load embedded bitmaps provided with scalable fonts. Bitmap fonts are still loaded normally. This probably doesn't make much difference in the current version of this module, as embedded bitmaps aren't deliberately used.</dd> 
<dt>FT_LOAD_NO_HINTING</dt> 
<dd>Prevents the coordinates of the outline from being adjusted ('grid fitted') to the current size. Hinting should be turned on when rendering bitmap images of glyphs, and off when extracting the outline information if you don't know at what resolution it will be rendered. For example, when converting glyphs to PostScript or PDF, use this to turn the hinting off.</dd> 
<dt>FT_LOAD_NO_SCALE</dt> 
<dd>Don't scale the font's outline or metrics to the right size. This will currently generate bad numbers. To be fixed in a later version.</dd> 
<dt>FT_LOAD_PEDANTIC</dt> 
<dd>Raise errors when a font file is broken, rather than trying to work around it.</dd> 
<dt>FT_LOAD_VERTICAL_LAYOUT</dt> 
<dd>Return metrics and glyphs suitable for vertical layout. This module doesn't yet provide any intentional support for vertical layout, so this probably won't be much use.</dd>
</dl> 
<dl> 
<dt><b>version()</b></dt> 
<dd>Returns the version number of the underlying FreeType library being used. If called in scalar context returns a string containing three numbers in the format &quot;major.minor.patch&quot;. In list context returns the three numbers as separate values.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Font::FreeType::Face, Font::FreeType::Glyph</p> <h2>AUTHOR</h2>
<p>Geoff Richards &lt;qef@laxan.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004, Geoff Richards.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
