---
title: "ALLEGRO_GLYPH(3)"
name: "allegro_glyph"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_glyph/"
description: "ALLEGRO_GLYPH – Allegro 5 API"
---

<p>ALLEGRO_GLYPH – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
typedef struct ALLEGRO_GLYPH ALLEGRO_GLYPH;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>A structure containing the properties of a character in a font.</p>
<dl> 
 
<dd> <pre>typedef struct ALLEGRO_GLYPH {
   ALLEGRO_BITMAP *bitmap;   // the bitmap the character is on
   int x;                    // the x position of the glyph on bitmap
   int y;                    // the y position of the glyph on bitmap
   int w;                    // the width of the glyph in pixels
   int h;                    // the height of the glyph in pixels
   int kerning;              // pixels of kerning (see below)
   int offset_x;             // x offset to draw the glyph at
   int offset_y;             // y offset to draw the glyph at
   int advance;              // number of pixels to advance after this character
} ALLEGRO_GLYPH;
    </pre> </dd>
</dl>
<p>bitmap may be a sub-bitmap in the case of color fonts. Bitmap can also be NULL in which case nothing should be drawn (sometimes true for whitespace characters in TTF fonts).</p>
<p>kerning should be added to the x position you draw to if you want your text kerned and depends on which codepoints al_get_glyph(3alleg5) was called with.</p>
<p>Glyphs are tightly packed onto the bitmap, so you need to add offset_x and offset_y to your draw position for the text to look right.</p>
<p>advance is the number of pixels to add to your x position to advance to the next character in a string and includes kerning.</p> <h2>SINCE</h2>
<p>5.2.1</p> <p><i>[Unstable API]:</i> This API is new and subject to refinement.</p> <h2>SEE ALSO</h2>
<p>al_get_glyph(3alleg5)</p>
