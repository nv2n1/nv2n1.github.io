---
title: "Font::FreeType::Face(3)"
name: "font-freetype-face"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-freetype-face/"
description: "Font::FreeType::Face – font typefaces loaded from Font::FreeType"
---

<p>Font::FreeType::Face – font typefaces loaded from Font::FreeType</p> <h2>SYNOPSIS</h2>
<pre><code>    use Font::FreeType;
    my $freetype = Font::FreeType-&gt;new;
    my $face = $freetype-&gt;face('Vera.ttf');</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a font face (or typeface) loaded from a font file. Usually a face represents all the information in the font file (such as a TTF file), although it is possible to have multiple faces in a single file.</p>
<p>Never 'use' this module directly; the class is loaded automatically from Font::FreeType. Use the &quot;Font::FreeType-&gt;face()&quot; method to create a new Font::FreeType::Face object from a filename.</p> <h2>METHODS</h2>
<p>Unless otherwise stated, all methods will die if there is an error.</p>
<dl> 
<dt><b>ascender()</b></dt> 
<dd>The height above the baseline of the 'top' of the font's glyphs, scaled to the current size of the face.</dd> 
<dt>attach_file(<i>filename</i>)</dt> 
<dd>Informs FreeType of an ancillary file needed for reading the font. Hasn't been tested yet.</dd> 
<dt><b>current_face_index()</b></dt> 
<dd>The index number of the current font face. Usually this will be zero, which is the default. See &quot;Font::FreeType-&gt;face()&quot; for how to load other faces from the same file.</dd> 
<dt><b>descender()</b></dt> 
<dd>The depth below the baseline of the 'bottom' of the font's glyphs, scaled to the current size of the face. Actually represents the distance moving up from the baseline, so usually negative.</dd> 
<dt><b>family_name()</b></dt> 
<dd>A string containing the name of the family this font claims to be from.</dd> 
<dt><b>fixed_sizes()</b></dt> 
<dd>In scalar context returns the number of fixed sizes (of embedded bitmaps) available in the font. In list context returns a list of hashes which detail those sizes. Each hash can contain the following keys, but they will be absent if the information isn't available:</dd>
</dl> <dl> 
<dt>size</dt> 
<dd>Size of the glyphs in points. Only available with Freetype 2.1.5 or newer.</dd> 
<dt>height</dt> 
<dd>Height of the bitmaps in pixels.</dd> 
<dt>width</dt> 
<dd>Width of the bitmaps in pixels.</dd> 
<dt>x_res_dpi, y_res_dpi</dt> 
<dd>Resolution the bitmaps were designed for, in dots per inch. Only available with Freetype 2.1.5 or newer.</dd> 
<dt>x_res_ppem, y_res_ppem</dt> 
<dd>Resolution the bitmaps were designed for, in pixels per em. Only available with Freetype 2.1.5 or newer.</dd>
</dl> 
<dl> 
<dt>foreach_char(<i>code-ref</i>)</dt> 
<dd>Iterates through all the characters in the font, and calls <i>code-ref</i> for each of them in turn. Glyphs which don't correspond to Unicode characters are ignored. <p>Each time your callback code is called, $_ will be set to a Font::FreeType::Glyph object for the current glyph. For an example see the program <i>list-characters.pl</i> provided in the distribution.</p> </dd> 
<dt>foreach_glyph(<i>code-ref</i>)</dt> 
<dd>Iterates through all the glyphs in the font, and calls <i>code-ref</i> for each of them in turn. <p>Each time your callback code is called, $_ will be set to a Font::FreeType::Glyph object for the current glyph.</p> </dd> 
<dt>glyph_from_char(<i>character</i>, <i>fallback = 0</i>)</dt> 
<dd>Returns a Font::FreeType::Glyph object for the glyph corresponding to the first character in the string provided. Note that currently non-ASCII characters are not likely to work with this, so you might be better using the glyph_from_char_code() method below and the Perl &quot;ord&quot; function. <p>Returns <i>undef</i> if the glyph is not available in the font and <i>fallback</i> isn't defined; otherwise, i.e. if <i>fallback = true</i> returns fonts <i>missing glyph</i>.</p> </dd> 
<dt>glyph_from_char_code(<i>char-code</i>, <i>fallback = 0</i>)</dt> 
<dd>Returns a Font::FreeType::Glyph object for the glyph corresponding to Unicode character <i>char-code</i>. FreeType supports using other character sets, but this module doesn't yet. <p>Returns <i>undef</i> if the glyph is not available in the font and <i>fallback</i> isn't defined; otherwise, i.e. if <i>fallback = true</i> returns fonts <i>missing glyph</i>.</p> </dd> 
<dt>get_name_index(<i>name</i>)</dt> 
<dd>Looks up a glyph by name and returns the index for that glyph in the font. Returns 0 if the name is not found.</dd> 
<dt>glyph_from_index(<i>index</i>)</dt> 
<dd>Returns a Font::FreeType::Glyph object for the glyph at the given index.</dd> 
<dt>glyph_from_name(<i>name</i>, <i>fallback = 0</i>)</dt> 
<dd>Looks up a glyph by name and returns a Font::FreeType::Glyph object. <p>Returns <i>undef</i> if the glyph is not available in the font and <i>fallback</i> isn't defined; otherwise, i.e. if <i>fallback = true</i> returns fonts <i>missing glyph</i>.</p> </dd> 
<dt><b>has_glyph_names()</b></dt> 
<dd>True if individual glyphs have names. If so, the names can be retrieved with the name() method on Font::FreeType::Glyph objects. <p>See also has_reliable_glyph_names() below.</p> </dd> 
<dt><b>has_horizontal_metrics()</b></dt> 
 
<dt><b>has_vertical_metrics()</b></dt> 
<dd>These return true if the font contains metrics for the corresponding directional layout. Most fonts will contain horizontal metrics, describing (for example) how the characters should be spaced out across a page when being written horizontally like English. Some fonts, such as Chinese ones, may contain vertical metrics as well, allowing typesetting down the page.</dd> 
<dt><b>has_kerning()</b></dt> 
<dd>True if the font provides kerning information. See the kerning() method below.</dd> 
<dt><b>has_reliable_glyph_names()</b></dt> 
<dd>True if the font contains reliable PostScript glyph names. Some Some fonts contain bad glyph names. This method always returns false when used with Freetype versions earlier than 2.1.1. <p>See also has_glyph_names() above.</p> </dd> 
<dt><b>height()</b></dt> 
<dd>The line height of the text, i.e. distance between baselines of two lines of text.</dd> 
<dt><b>is_bold()</b></dt> 
<dd>True if the font claims to be in a bold style.</dd> 
<dt><b>is_fixed_width()</b></dt> 
<dd>True if all the characters in the font are the same width. Will be true for monospaced fonts like Courier.</dd> 
<dt><b>is_italic()</b></dt> 
<dd>Returns true if the font claims to be in an italic style.</dd> 
<dt><b>is_scalable()</b></dt> 
<dd>True if the font has a scalable outline, meaning it can be rendered nicely at virtually any size. Returns false for bitmap fonts.</dd> 
<dt><b>is_sfnt()</b></dt> 
<dd>True if the font file is in the 'sfnt' format, meaning it is either TrueType or OpenType. This isn't much use yet, but future versions of this library might provide access to extra information about sfnt fonts.</dd> 
<dt>kerning(<i>left-glyph-index</i>, <i>right-glyph-index</i>, [<i>mode</i>])</dt> 
<dd>Returns the suggested kerning adjustment between two glyphs. When called in scalar context returns a single value, which should be added to the position of the second glyph on the <i>x</i> axis for horizontal layouts, or the <i>y</i> axis for vertical layouts. <p>Note: currently always returns the <i>x</i> axis kerning, but this will be fixed when vertical layouts are handled properly.</p> <p>For example, assuming $left and $right are two Font::FreeType::Glyph objects:</p>  <pre>    my $kern_distance = $face-&gt;kerning($left-&gt;index, $right-&gt;index);
    </pre> <p>In list context this returns two values corresponding to the <i>x</i> and <i>y</i> axes, which should be treated in the same way.</p> <p>The &quot;mode&quot; argument controls how the kerning is calculated, with the following options available:</p> </dd>
</dl> <dl> 
<dt>FT_KERNING_DEFAULT</dt> 
<dd>Grid-fitting (hinting) and scaling are done. Use this when rendering glyphs to bitmaps to make the kerning take the resolution of the output in to account.</dd> 
<dt>FT_KERNING_UNFITTED</dt> 
<dd>Scaling is done, but not hinting. Use this when extracting the outlines of glyphs. If you used the &quot;FT_LOAD_NO_HINTING&quot; option when creating the face then use this when calculating the kerning.</dd> 
<dt>FT_KERNING_UNSCALED</dt> 
<dd>Leave the measurements in font units, without scaling, and without hinting.</dd>
</dl> 
<dl> 
<dt><b>load_flags()</b></dt> 
<dd>Retrieve the <i>load_flags</i> option used.</dd> 
<dt>load_flags(<i>load_flags</i>)</dt> 
<dd>Setting the <i>load_flags</i> option. Returns the newly set value.</dd> 
<dt><b>number_of_faces()</b></dt> 
<dd>The number of faces contained in the file from which this one was created. Usually there is only one. See &quot;Font::FreeType-&gt;face()&quot; for how to load the others if there are more.</dd> 
<dt><b>number_of_glyphs()</b></dt> 
<dd>The number of glyphs in the font face.</dd> 
<dt><b>postscript_name()</b></dt> 
<dd>A string containing the PostScript name of the font, or <i>undef</i> if it doesn't have one.</dd> 
<dt>set_char_size(<i>width</i>, <i>height</i>, <i>x_res</i>, <i>y_res</i>)</dt> 
<dd>Set the size at which glyphs should be rendered. Metrics are also scaled to match. The width and height will usually be the same, and are in points. The resolution is in dots-per-inch. <p>When generating PostScript outlines a resolution of 72 will scale to PostScript points.</p> </dd> 
<dt>set_pixel_size(<i>width</i>, <i>height</i>)</dt> 
<dd>Set the size at which bitmapped fonts will be loaded. Bitmap fonts are automatically set to the first available standard size, so this usually isn't needed.</dd> 
<dt><b>style_name()</b></dt> 
<dd>A string describing the style of the font, such as 'Roman' or 'Demi Bold'. Most TrueType fonts are just 'Regular'.</dd> 
<dt><b>underline_position()</b></dt> 
 
<dt><b>underline_thickness()</b></dt> 
<dd>The suggested position and thickness of underlining for the font, or <i>undef</i> if the information isn't provided. Currently in font units, but this is likely to be changed in a future version.</dd> 
<dt><b>units_per_em()</b></dt> 
<dd>The size of the em square used by the font designer. This can be used to scale font-specific measurements to the right size, although that's usually done for you by FreeType. Usually this is 2048 for TrueType fonts.</dd> 
<dt><b>charmap()</b></dt> 
<dd>The current active charmap for this face.</dd> 
<dt><b>charmaps()</b></dt> 
<dd>An array of the charmaps of the face.</dd> 
<dt><b>bounding_box()</b></dt> 
<dd>The outline's bounding box for this face.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Font::FreeType, Font::FreeType::Glyph Font::FreeType::CharMap</p> <h2>AUTHOR</h2>
<p>Geoff Richards &lt;qef@laxan.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004, Geoff Richards.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
