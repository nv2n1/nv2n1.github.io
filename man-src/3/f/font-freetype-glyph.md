---
title: "Font::FreeType::Glyph(3)"
name: "font-freetype-glyph"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-freetype-glyph/"
description: "Font::FreeType::Glyph – glyphs from font typefaces loaded from Font::FreeType"
---

<p>Font::FreeType::Glyph – glyphs from font typefaces loaded from Font::FreeType</p> <h2>SYNOPSIS</h2>
<pre><code>    use Font::FreeType;
    my $freetype = Font::FreeType-&gt;new;
    my $face = $freetype-&gt;face('Vera.ttf');
    $face-&gt;set_char_size(24, 24, 100, 100);
    my $glyph = $face-&gt;glyph_from_char('A');
    my $glyph = $face-&gt;glyph_from_char_code(65);
    # Render into an array of strings, one byte per pixel.
    my ($bitmap, $left, $top) = $glyph-&gt;bitmap;
    # Read vector outline.
    $glyph-&gt;outline_decompose(
        move_to =&gt; sub { ... },
        line_to =&gt; sub { ... },
        conic_to =&gt; sub { ... },
        cubic_to =&gt; sub { ... },
    );</code></pre><h2>DESCRIPTION</h2>
<p>This class represents an individual glyph (character image) loaded from a font. See Font::FreeType::Face for how to obtain a glyph object, in particular the glyph_from_char_code() and glyph_from_char() methods.</p>
<p>Things you an do with glyphs include:</p>
<ul> <li>Get metadata about the glyph, such as the size of its image and other metrics.</li> <li>Render a bitmap image of the glyph (if it's from a vector font) or extract the existing bitmap (if it's from a bitmap font), using the bitmap() method.</li> <li>Extract a precise description of the lines and curves that make up the glyph's outline, using the outline_decompose() method.</li>
</ul>
<p>For a detailed description of the meaning of glyph metrics, and the structure of vectorial outlines, see &lt;http://freetype.sourceforge.net/freetype2/docs/glyphs/&gt;</p> <h2>METHODS</h2>
<p>Unless otherwise stated, all methods will die if there is an error, and the metrics are scaled to the size of the font face.</p>
<dl> 
<dt>bitmap([<i>render-mode</i>])</dt> 
<dd>If the glyph is from a bitmap font, the bitmap image is returned. If it is from a vector font, then the outline is rendered into a bitmap at the face's current size. <p>Three values are returned: the bitmap itself, the number of pixels from the origin to where the left of the area the bitmap describes, and the number of pixels from the origin to the top of the area of the bitmap (positive being up).</p> <p>The bitmap value is a reference to an array. Each item in the array represents a line of the bitmap, starting from the top. Each item is a string of bytes, with one byte representing one pixel of the image, starting from the left. A value of 0 indicates background (outside the glyph outline), and 255 represents a point inside the outline.</p> <p>If antialiasing is used then shades of grey between 0 and 255 may occur. Antialiasing is performed by default, but can be turned off by passing the &quot;FT_RENDER_MODE_MONO&quot; option.</p> <p>The size of the bitmap can be obtained as follows:</p>  <pre>    my ($bitmap, $left, $top) = $glyph-&gt;bitmap;
    my $width = length $bitmap-&gt;[0];
    my $height = @$bitmap;
    </pre> <p>The optional &quot;render_mode&quot; argument can be any one of the following:</p> </dd>
</dl> <dl> 
<dt>FT_RENDER_MODE_NORMAL</dt> 
<dd>The default. Uses antialiasing.</dd> 
<dt>FT_RENDER_MODE_LIGHT</dt> 
<dd>Changes the hinting algorithm to make the glyph image closer to it's real shape, but probably more fuzzy. <p>Only available with Freetype version 2.1.4 or newer.</p> </dd> 
<dt>FT_RENDER_MODE_MONO</dt> 
<dd>Render with antialiasing disabled. Each pixel will be either 0 or 255.</dd> 
<dt>FT_RENDER_MODE_LCD</dt> 
<dd>Render in colour for an LCD display, with three times as many pixels across the image as normal. This mode probably won't work yet. <p>Only available with Freetype version 2.1.3 or newer.</p> </dd> 
<dt>FT_RENDER_MODE_LCD_V</dt> 
<dd>Render in colour for an LCD display, with three times as many rows down the image as normal. This mode probably won't work yet. <p>Only available with Freetype version 2.1.3 or newer.</p> </dd>
</dl> 
<dl> 
<dt>bitmap_magick([<i>render_mode</i>])</dt> 
<dd>A simple wrapper around the bitmap() method. Renders the bitmap as normal and returns it as an Image::Magick object, which can then be composited onto a larger bitmapped image, or manipulated using any of the features available in Image::Magick. <p>The image is in the 'gray' format, with a depth of 8 bits.</p> <p>The left and top distances in pixels are returned as well, in the same way as for the bitmap() method.</p> <p>This method, particularly the use of the left and top offsets for correct positioning of the bitmap, is demonstrated in the <i>magick.pl</i> example program.</p> </dd> 
<dt>bitmap_pgm([<i>render_mode</i>])</dt> 
<dd>A simple wrapper around the bitmap() method. It renders the bitmap and constructs it into a PGM (portable grey-map) image file, which it returns as a string. The optional <i>render-mode</i> is passed directly to the bitmap() method. <p>The PGM image returned is in the 'binary' format, with one byte per pixel. It is not an efficient format, but can be read by many image manipulation programs. For a detailed description of the format see &lt;http://netpbm.sourceforge.net/doc/pgm.html&gt;</p> <p>The left and top distances in pixels are returned as well, in the same way as for the bitmap() method.</p> <p>The <i>render-glyph.pl</i> example program uses this method.</p> </dd> 
<dt><b>char_code()</b></dt> 
<dd>The character code (in Unicode) of the glyph. Could potentially return codes in other character sets if the font doesn't have a Unicode character mapping, but most modern fonts do.</dd> 
<dt><b>has_outline()</b></dt> 
<dd>True if the glyph has a vector outline, in which case it is safe to call outline_decompose(). Otherwise, the glyph only has a bitmap image.</dd> 
<dt><b>height()</b></dt> 
<dd>The height of the glyph.</dd> 
<dt><b>horizontal_advance()</b></dt> 
<dd>The distance from the origin of this glyph to the place where the next glyph's origin should be. Only applies to horizontal layouts. Always positive, so for right-to-left text (such as Hebrew) it should be subtracted from the current glyph's position.</dd> 
<dt><b>index()</b></dt> 
<dd>The glyph's index number in the font. This number is determined by the FreeType library, and so isn't necessarily the same as any special index number used by the font format.</dd> 
<dt><b>left_bearing()</b></dt> 
<dd>The left side bearing, which is the distance from the origin to the left of the glyph image. Usually positive for horizontal layouts and negative for vertical ones.</dd> 
<dt><b>load()</b></dt> 
<dd>Tell FreeType to load the glyph. There are very few reasons to use this as it is called implicitly if needed, by most of the other methods. <p>A few of these reasons include: timing or profiling tests of FreeType, debugging FreeType via side effects of glyph loading (by setting FT2_DEBUG).</p> </dd> 
<dt><b>name()</b></dt> 
<dd>The name of the glyph, if the font format supports glyph names, otherwise <i>undef</i>.</dd> 
<dt><b>outline_bbox()</b></dt> 
<dd>The bounding box of the glyph's outline. This box will enclose all the 'ink' that would be laid down if the outline were filled in. It is calculated by studying each segment of the outline, so may not be particularly efficient. <p>The bounding box is returned as a list of four values, so the method should be called as follows:</p>  <pre>    my ($xmin, $ymin, $xmax, $ymax) = $glyph-&gt;outline_bbox();
    </pre> </dd> 
<dt>outline_decompose(<i>%callbacks</i><i></i>)</dt> 
<dd>This method can be used to extract a description of the glyph's outline, scaled to the face's current size. It will die if the glyph doesn't have an outline (if it comes from a bitmap font). <p>Vector outlines of glyphs are represented by a sequence of operations. Each operation can start a new curve (by moving the imaginary pen position), or draw a line or curve from the current position of the pen to a new position. This Perl interface will walk through the outline calling subroutines (through code references you supply) for each operation. Arguments are passed to your subroutines as normal, in @_.</p> <p>Note: when you intend to extract the outline of a glyph, always pass the &quot;FT_LOAD_NO_HINTING&quot; option when creating the face object, or the hinting will distort the outline.</p> <p>The <i>%callbacks</i><i></i> parameter should contain three or four of the following keys, each with a reference to a &quot;sub&quot; as it's value. The &quot;conic_to&quot; handler is optional, but the others are required.</p> </dd>
</dl> <dl> 
<dt>&quot;move_to&quot;</dt> 
<dd>Move the pen to a new position, without adding anything to the outline. The first operation should always be &quot;move_to&quot;, but characters with disconnected parts, such as &quot;i&quot;, might have several of these. <p>The <i>x</i> and <i>y</i> coordinates of the new pen position are supplied.</p> </dd> 
<dt>&quot;line_to&quot;</dt> 
<dd>Move the pen to a new position, drawing a straight line from the old position. <p>The <i>x</i> and <i>y</i> coordinates of the new pen position are supplied. Depending you how you are using this information you may have to keep track of the previous position yourself.</p> </dd> 
<dt>&quot;conic_to&quot;</dt> 
<dd>Move the pen to a new position, drawing a conic Bézier arc (also known as a quadratic Bézier curve) from the old position, using a single control point. <p>If you don't supply a &quot;conic_to&quot; handler, all conic curves will be automatically translated into cubic curves.</p> <p>The <i>x</i> and <i>y</i> coordinates of the new pen position are supplied, followed by the <i>x</i> and <i>y</i> coordinates of the control point.</p> </dd> 
<dt>&quot;cubic_to&quot;</dt> 
<dd>Move the pen to a new position, drawing a cubic Bézier arc from the old position, using two control points. <p>Cubic arcs are the ones produced in PostScript by the &quot;curveto&quot; operator.</p> <p>The <i>x</i> and <i>y</i> coordinates of the new pen position are supplied, followed by the <i>x</i> and <i>y</i> coordinates of the first control point, then the same for the second control point.</p> </dd>
</dl> <p>Note that TrueType fonts use conic curves and PostScript ones use cubic curves.</p> <dl> 
<dt>postscript([<i>file-handle</i>])</dt> 
<dd>Generate PostScript code to draw the outline of the glyph. More precisely, the output will construct a PostScript path for the outline, which can then be filled in or stroked as you like. <p>The <i>glyph-to-eps.pl</i> example program shows how to wrap the output in enough extra code to generate a complete EPS file.</p> <p>If you pass a file-handle to this method then it will write the PostScript code to that file, otherwise it will return it as a string.</p> </dd> 
<dt><b>right_bearing()</b></dt> 
<dd>The distance from the right edge of the glyph image to the place where the origin of the next character should be (i.e., the end of the advance width). Only applies to horizontal layouts. Usually positive.</dd> 
<dt><b>svg_path()</b></dt> 
<dd>Turn the outline of the glyph into a string in a format suitable for including in an SVG graphics file, as the &quot;d&quot; attribute of a &quot;path&quot; element. Note that because SVG's coordinate system has its origin in the top left corner the outline will be upside down. An SVG transformation can be used to flip it. <p>The <i>glyph-to-svg.pl</i> example program shows how to wrap the output in enough XML to generate a complete SVG file, and one way of transforming the outline to be the right way up.</p> <p>If you pass a file-handle to this method then it will write the path string to that file, otherwise it will return it as a string.</p> </dd> 
<dt><b>vertical_advance()</b></dt> 
<dd>The distance from the origin of the current glyph to the place where the next glyph's origin should be, moving down the page. Only applies to vertical layouts. Always positive.</dd> 
<dt><b>width()</b></dt> 
<dd>The width of the glyph. This is the distance from the left side to the right side, not the amount you should move along before placing the next glyph when typesetting. For that, see the horizontal_advance() method.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Font::FreeType, Font::FreeType::Face</p> <h2>AUTHOR</h2>
<p>Geoff Richards &lt;qef@laxan.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004, Geoff Richards.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
