---
title: "Font::FreeType::BoundingBox(3)"
name: "font-freetype-boundingbox"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-freetype-boundingbox/"
description: "Font::FreeType::BoundingBox – a structure used to hold an outline's bounding box"
---

<p>Font::FreeType::BoundingBox – a structure used to hold an outline's bounding box</p> <h2>SYNOPSIS</h2>
<pre><code>    use Font::FreeType;
    my $freetype = Font::FreeType-&gt;new;
    my $face = $freetype-&gt;face('Vera.ttf');
    my ($x_min, $y_min, $x_max, $y_max) =
        ($face-&gt;x_min, $face-&gt;y_min, $face-&gt;x_max, $face-&gt;y_max);</code></pre><h2>DESCRIPTION</h2>
<p>A structure used to hold an outline's bounding box, i.e., the coordinates of its extrema in the horizontal and vertical directions.</p>
<p>The bounding box is specified with the coordinates of the lower left and the upper right corner. In PostScript, those values are often called (llx,lly) and (urx,ury), respectively.</p>
<p>If <i>y_min</i> is negative, this value gives the glyph's descender. Otherwise, the glyph doesn't descend below the baseline. Similarly, if <i>y_max</i> is positive, this value gives the glyph's ascender.</p>
<p><i>x_min</i> gives the horizontal distance from the glyph's origin to the left edge of the glyph's bounding box. If <i>x_min</i> is negative, the glyph extends to the left of the origin.</p> <h2>METHODS</h2>
<dl> 
<dt>x_min</dt> 
 
<dt>y_min</dt> 
 
<dt>x_max</dt> 
 
<dt>y_max</dt> 

</dl>
