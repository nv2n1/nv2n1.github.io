---
title: "m17nDraw(3)"
name: "m17ndraw"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17ndraw/"
description: "m17nDraw_-_Dra – – Drawing M-texts on a window."
---

<p>m17nDraw_-_Dra – - Drawing M-texts on a window.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct MDrawControl Type of a text drawing control. struct MDrawMetric Type of metric for glyphs and texts. struct MDrawGlyphInfo Type of information about a glyph. struct MDrawGlyph Type of information about a glyph metric and font.</p><h3>Typedefs</h3><pre><code>typedef void * MDrawWindow
Window system dependent type for a window. typedef void * MDrawRegion
Window system dependent type for a region.</code></pre><h3>Functions</h3><p>int mdraw_text (MFrame *frame, MDrawWindow win, int x, int y, MText *mt, int from, int to) Draw an M-text on a window. int mdraw_image_text (MFrame *frame, MDrawWindow win, int x, int y, MText *mt, int from, int to) Draw an M-text on a window as an image. int mdraw_text_with_control (MFrame *frame, MDrawWindow win, int x, int y, MText *mt, int from, int to, MDrawControl *control) Draw an M-text on a window with fine control. int mdraw_text_extents (MFrame *frame, MText *mt, int from, int to, MDrawControl *control, MDrawMetric *overall_ink_return, MDrawMetric *overall_logical_return, MDrawMetric *overall_line_return) Compute text pixel width. int mdraw_text_per_char_extents (MFrame *frame, MText *mt, int from, int to, MDrawControl *control, MDrawMetric *ink_array_return, MDrawMetric *logical_array_return, int array_size, int *num_chars_return, MDrawMetric *overall_ink_return, MDrawMetric *overall_logical_return) Compute the text dimensions of each character of M-text. int mdraw_coordinates_position (MFrame *frame, MText *mt, int from, int to, int x_offset, int y_offset, MDrawControl *control) Return the character position nearest to the coordinates. int mdraw_glyph_info (MFrame *frame, MText *mt, int from, int pos, MDrawControl *control, MDrawGlyphInfo *info) Compute information about a glyph. int mdraw_glyph_list (MFrame *frame, MText *mt, int from, int to, MDrawControl *control, MDrawGlyph *glyphs, int array_size, int *num_glyphs_return) Compute information about glyph sequence. void mdraw_text_items (MFrame *frame, MDrawWindow win, int x, int y, MDrawTextItem *items, int nitems) Draw one or more textitems. int mdraw_default_line_break (MText *mt, int pos, int from, int to, int line, int y) Calculate a line breaking position. void mdraw_per_char_extents (MFrame *frame, MText *mt, MDrawMetric *array_return, MDrawMetric *overall_return) Obtain per character dimension information. void mdraw_clear_cache (MText *mt) clear cached information. "</p><h3>Variables</h3><p>int mdraw_line_break_option Option of line breaking for drawing text.</p><h2>Detailed Description</h2>
<p>Drawing M-texts on a window.</p>
<p>The m17n GUI API provides functions to draw M-texts.</p>
<p>The fonts used for drawing are selected automatically based on the fontset and the properties of a face. A face also specifies the appearance of M-texts, i.e. font size, color, underline, etc.</p>
<p>The drawing format of M-texts can be controlled in a variety of ways, which provides powerful 2-dimensional layout facility. <br/>
</p>

 <h2>Data Structure Documentation</h2> <h3>MDrawControl</h3>
<p>Type of a text drawing control.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>unsigned MDrawControl::as_image</b> If nonzero, draw an M-text as image, i.e. with background filled with background colors of faces put on the M-text. Otherwise, the background is not changed.</p>

<p><b>unsigned MDrawControl::align_head</b> If nonzero and the first glyph of each line has negative lbearing, shift glyphs horizontally to right so that no pixel is drawn to the left of the specified position.</p>

<p><b>unsigned MDrawControl::two_dimensional</b> If nonzero, draw an M-text two-dimensionally, i.e., newlines in M-text breaks lines and the following characters are drawn in the next line. If &lt;format&gt; is non-NULL, and the function returns nonzero line width, a line longer than that width is also broken.</p>

<p><b>unsigned MDrawControl::orientation_reversed</b> If nonzero, draw an M-text to the right of a specified position.</p>

<p><b>unsigned MDrawControl::enable_bidi</b> If nonzero, reorder glyphs correctly for bidi text.</p>
<p><b>unsigned MDrawControl::ignore_formatting_char</b> If nonzero, don't draw characters whose general category (in Unicode) is Cf (Other, format).</p>

<p><b>unsigned MDrawControl::fixed_width</b> If nonzero, draw glyphs suitable for a terminal. Not yet implemented.</p>

<p><b>unsigned MDrawControl::anti_alias</b> If nonzero, draw glyphs with anti-aliasing if a backend font driver supports it.</p>

<p><b>unsigned MDrawControl::disable_overlapping_adjustment</b> If nonzero, disable the adjustment of glyph positions to avoid horizontal overlapping at font boundary.</p>

<p><b>unsigned int MDrawControl::min_line_ascent</b> If nonzero, the values are minimum line ascent pixels.</p>
<p><b>unsigned int MDrawControl::min_line_descent</b> If nonzero, the values are minimum line descent pixels.</p>
<p><b>unsigned int MDrawControl::max_line_ascent</b> If nonzero, the values are maximum line ascent pixels.</p>
<p><b>unsigned int MDrawControl::max_line_descent</b> If nonzero, the values are maximum line descent pixels.</p>
<p><b>unsigned int MDrawControl::max_line_width</b> If nonzero, the value specifies how many pixels each line can occupy on the display. The value zero means that there is no limit. It is ignored if &lt;format&gt; is non-NULL.</p>

<p><b>unsigned int MDrawControl::tab_width</b> If nonzero, the value specifies the distance between tab stops in columns (the width of one column is the width of a space in the default font of the frame). The value zero means</p>
<dl> 
<dt>8.</dt> 

</dl>
<p><b>void(* MDrawControl::format) (int line, int y, int *indent, int *width)</b> If non-NULL, the value is a function that calculates the indentation and width limit of each line based on the line number LINE and the coordinate Y. The function store the indentation and width limit at the place pointed by INDENT and WIDTH respectively.</p>
<p>The indentation specifies how many pixels the first glyph of each line is shifted to the right (if the member &lt;orientation_reversed&gt; is zero) or to the left (otherwise). If the value is negative, each line is shifted to the reverse direction.</p>
<p>The width limit specifies how many pixels each line can occupy on the display. The value 0 means that there is no limit.</p>
<p>LINE and Y are reset to 0 when a line is broken by a newline character, and incremented each time when a long line is broken because of the width limit.</p>
<p>This has an effect only when &lt;two_dimensional&gt; is nonzero.</p>

<p><b>int(* MDrawControl::line_break) (</b><b>MText</b><b> *mt, int pos, int from, int to, int line, int y)</b><b></b> <b>If non-NULL, the value is a function that calculates a line breaking position when a line is too long to fit within the width limit. POS is the position of the character next to the last one that fits within the limit. FROM is the position of the first character of the line, and TO is the position of the last character displayed on the line if there were not width limit. LINE and Y are the same as the arguments to &lt;format&gt;.</b></p>
<p>The function must return a character position to break the line.</p>
<p>The function should not modify MT.</p>
<p>The <b>mdraw_default_line_break()</b> function is useful for such a script that uses SPACE as a word separator.</p>

<p><b>int MDrawControl::with_cursor</b> If nonzero, show the cursor according to &lt;cursor_width&gt;.</p>
<p><b>int MDrawControl::cursor_pos</b> Specifies the character position to display a cursor. If it is greater than the maximum character position, the cursor is displayed next to the last character of an M-text. If the value is negative, even if &lt;cursor_width&gt; is nonzero, cursor is not displayed.</p>

<p><b>int MDrawControl::cursor_width</b> If nonzero, display a cursor at the character position &lt;cursor_pos&gt;. If the value is positive, it is the pixel width of the cursor. If the value is negative, the cursor width is the same as the underlining glyph(s).</p>

<p><b>int MDrawControl::cursor_bidi</b> If nonzero and &lt;cursor_width&gt; is also nonzero, display double bar cursors; at the character position &lt;cursor_pos&gt; and at the logically previous character. Both cursors have one pixel width with horizontal fringes at upper or lower positions.</p>

<p><b>int MDrawControl::partial_update</b> If nonzero, on drawing partial text, pixels of surrounding texts that intrude into the drawing area are also drawn. For instance, some CVC sequence of Thai text (C is consonant, V is upper vowel) is drawn so that V is placed over the middle of two Cs. If this CVC sequence is already drawn and only the last C is drawn again (for instance by updating cursor position), the right half of V is erased if this member is zero. By setting this member to nonzero, even with such a drawing, we can keep this CVC sequence correctly displayed.</p>

<p><b>int MDrawControl::disable_caching</b> If nonzero, don't cache the result of any drawing information of an M-text.</p>

<p><b></b><b>MDrawRegion</b><b> MDrawControl::clip_region</b><b></b> <b>If non-NULL, limit the drawing effect to the specified region.</b></p>
 <h3>MDrawMetric</h3>
<p>Type of metric for glyphs and texts.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>int MDrawMetric::x</b> X coordinates of a glyph or a text.</p>
<p><b>int MDrawMetric::y</b> Y coordinates of a glyph or a text.</p>
<p><b>unsigned int MDrawMetric::width</b> Pixel width of a glyph or a text.</p>
<p><b>unsigned int MDrawMetric::height</b> Pixel height of a glyph or a text.</p>
 <h3>MDrawGlyphInfo</h3>
<p>Type of information about a glyph.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>int MDrawGlyphInfo::from</b> Start position of character range corresponding to the glyph.</p>
<p><b>int MDrawGlyphInfo::to</b> End position of character range corresponding to the glyph.</p>
<p><b>int MDrawGlyphInfo::line_from</b> Start position of character range corresponding to the line of the glyph.</p>
<p><b>int MDrawGlyphInfo::line_to</b> End position of character range corresponding to the line of the glyph.</p>
<p><b>int MDrawGlyphInfo::x</b> X coordinates of the glyph.</p>
<p><b>int MDrawGlyphInfo::y</b> Y coordinates of the glyph.</p>
<p><b></b><b>MDrawMetric</b><b> MDrawGlyphInfo::metrics</b><b></b> <b>Metric of the glyph.</b></p>
<p><b></b><b>MFont</b><b>* MDrawGlyphInfo::font</b><b></b> <b>Font used for the glyph. Set to NULL if no font is found for the glyph.</b></p>

<p><b>int MDrawGlyphInfo::prev_from</b> Character ranges corresponding to logically previous glyphs. Note that we do not need the members prev_to because it must be the same as the member &lt;from&gt;.</p>

<p><b>int MDrawGlyphInfo::next_to</b> Character ranges corresponding to logically next glyphs. Note that we do not need the members next_from because it must be the same as the member &lt;to&gt; respectively.</p>

<p><b>int MDrawGlyphInfo::left_from</b> Start position of character ranges corresponding to visually left glyphs.</p>

<p><b>int MDrawGlyphInfo::left_to</b> End position of character ranges corresponding to visually left glyphs.</p>

<p><b>int MDrawGlyphInfo::right_from</b> Start position of character ranges corresponding to visually right glyphs.</p>

<p><b>int MDrawGlyphInfo::right_to</b> End position of character ranges corresponding to visually left glyphs.</p>

<p><b>int MDrawGlyphInfo::logical_width</b> Logical width of the glyph. Nominal distance to the next glyph.</p>

 <h3>MDrawGlyph</h3>
<p>Type of information about a glyph metric and font.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>int MDrawGlyph::from</b> Character range corresponding to the glyph.</p>
<p><b>int MDrawGlyph::to</b></p>

<p><b>int MDrawGlyph::glyph_code</b> Font glyph code of the glyph.</p>
<p><b>int MDrawGlyph::x_advance</b> Logical width of the glyph. Nominal distance to the next glyph.</p>

<p><b>int MDrawGlyph::y_advance</b> Logical height of the glyph. Nominal distance to the next glyph.</p>

<p><b>int MDrawGlyph::x_off</b> X offset relative to the glyph position.</p>
<p><b>int MDrawGlyph::y_off</b> Y offset relative to the glyph position.</p>
<p><b>int MDrawGlyph::lbearing</b> Metric of the glyph (left-bearing).</p>
<p><b>int MDrawGlyph::rbearing</b> Metric of the glyph (right-bearing).</p>
<p><b>int MDrawGlyph::ascent</b> Metric of the glyph (ascent).</p>
<p><b>int MDrawGlyph::descent</b> Metric of the glyph (descent).</p>
<p><b></b><b>MFont</b><b>* MDrawGlyph::font</b><b></b> <b>Font used for the glyph. Set to NULL if no font is found for the glyph.</b></p>

<p><b>MSymbol MDrawGlyph::font_type</b> Type of the font. One of Mx, Mfreetype, Mxft.</p>
<p><b>void* MDrawGlyph::fontp</b> Pointer to the font structure. The actual type is (XFontStruct *) if &lt;font_type&gt; member is Mx, FT_Face if &lt;font_type&gt; member is Mfreetype, and (XftFont *) if &lt;font_type&gt; member is Mxft.</p>

 <h2>Typedef Documentation</h2> <h3>typedef void* <b>MDrawWindow</b></h3>
<p>Window system dependent type for a window. The type <b>MDrawWindow</b> is for a window; a rectangular area that works in several ways like a miniature screen.</p>
<p>What it actually points depends on a window system. A program that uses the m17n-X library must coerce the type Drawable<b> to this type.</b></p>
 <h3>typedef void* <b>MDrawRegion</b></h3>
<p>Window system dependent type for a region. The type <b>MDrawRegion</b> is for a region; an arbitrary set of pixels on the screen (typically a rectangular area).</p>
<p>What it actually points depends on a window system. A program that uses the m17n-X library must coerce the type Region<b> to this type.</b></p>
 <h2>Variable Documentation</h2> <h3>int mdraw_line_break_option</h3>
<p>Option of line breaking for drawing text. The variable <b>mdraw_line_break_option</b> specifies line breaking options by logical-or of the members of <b>MTextLineBreakOption</b>. It controls the line breaking algorithm of the function <b>mdraw_default_line_break()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
