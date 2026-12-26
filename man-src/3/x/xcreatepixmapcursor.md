---
title: "xcreatepixmapcursor(3)"
name: "xcreatepixmapcursor"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcreatepixmapcursor/"
description: "XCreateFontCursor, XCreatePixmapCursor, XCreateGlyphCursor – create cursors"
---

<p>XCreateFontCursor, XCreatePixmapCursor, XCreateGlyphCursor – create cursors</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/cursorfont.h&gt;</p>
<p>Cursor XCreateFontCursor(Display *<i>display</i>, unsigned int <i>shape</i>);</p>
<p>Cursor XCreatePixmapCursor(Display *<i>display</i>, Pixmap <i>source</i>, Pixmap <i>mask</i>, XColor *<i>foreground_color</i>, XColor *<i>background_color</i>, unsigned int <i>x</i>, unsigned int <i>y</i>);</p>
<p>Cursor XCreateGlyphCursor(Display *<i>display</i>, Font <i>source_font</i>, Font <i>mask_font</i>, unsigned int <i>source_char</i>, unsigned int <i>mask_char</i>, XColor _Xconst *<i>foreground_color</i>, XColor _Xconst *<i>background_color</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>background_color</i></dt> 
<dd>Specifies the RGB values for the background of the source.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>foreground_color</i></dt> 
<dd>Specifies the RGB values for the foreground of the source.</dd> 
<dt><i>mask</i></dt> 
<dd>Specifies the cursor's source bits to be displayed or <b>None</b>.</dd> 
<dt><i>mask_char</i></dt> 
<dd>Specifies the glyph character for the mask.</dd> 
<dt><i>mask_font</i></dt> 
<dd>Specifies the font for the mask glyph or <b>None</b>.</dd> 
<dt><i>shape</i></dt> 
<dd>Specifies the shape of the cursor.</dd> 
<dt><i>source</i></dt> 
<dd>Specifies the shape of the source cursor.</dd> 
<dt><i>source_char</i></dt> 
<dd>Specifies the character glyph for the source.</dd> 
<dt><i>source_font</i></dt> 
<dd>Specifies the font for the source glyph.</dd> 
<dt><i>x</i></dt> 
<dd></dd> 
<dt><i>y</i></dt> 
<dd>Specify the x and y coordinates, which indicate the hotspot relative to the source's origin.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>X provides a set of standard cursor shapes in a special font named cursor. Applications are encouraged to use this interface for their cursors because the font can be customized for the individual display type. The shape argument specifies which glyph of the standard fonts to use.</p>
<p>The hotspot comes from the information stored in the cursor font. The initial colors of a cursor are a black foreground and a white background (see <b>XRecolorCursor</b>).</p>
<p><b>XCreateFontCursor</b> can generate <b>BadAlloc</b> and <b>BadValue</b> errors.</p>
<p>The <b>XCreatePixmapCursor</b> function creates a cursor and returns the cursor ID associated with it. The foreground and background RGB values must be specified using foreground_color and background_color, even if the X server only has a <b>StaticGray</b> or <b>GrayScale</b> screen. The foreground color is used for the pixels set to 1 in the source, and the background color is used for the pixels set to 0. Both source and mask, if specified, must have depth one (or a <b>BadMatch</b> error results) but can have any root. The mask argument defines the shape of the cursor. The pixels set to 1 in the mask define which source pixels are displayed, and the pixels set to 0 define which pixels are ignored. If no mask is given, all pixels of the source are displayed. The mask, if present, must be the same size as the pixmap defined by the source argument, or a <b>BadMatch</b> error results. The hotspot must be a point within the source, or a <b>BadMatch</b> error results.</p>
<p>The components of the cursor can be transformed arbitrarily to meet display limitations. The pixmaps can be freed immediately if no further explicit references to them are to be made. Subsequent drawing in the source or mask pixmap has an undefined effect on the cursor. The X server might or might not make a copy of the pixmap.</p>
<p><b>XCreatePixmapCursor</b> can generate <b>BadAlloc</b> and <b>BadPixmap</b> errors.</p>
<p>The <b>XCreateGlyphCursor</b> function is similar to <b>XCreatePixmapCursor</b> except that the source and mask bitmaps are obtained from the specified font glyphs. The source_char must be a defined glyph in source_font, or a <b>BadValue</b> error results. If mask_font is given, mask_char must be a defined glyph in mask_font, or a <b>BadValue</b> error results. The mask_font and character are optional. The origins of the source_char and mask_char (if defined) glyphs are positioned coincidently and define the hotspot. The source_char and mask_char need not have the same bounding box metrics, and there is no restriction on the placement of the hotspot relative to the bounding boxes. If no mask_char is given, all pixels of the source are displayed. You can free the fonts immediately by calling <b>XFreeFont</b> if no further explicit references to them are to be made.</p>
<p>For 2-byte matrix fonts, the 16-bit value should be formed with the byte1 member in the most significant byte and the byte2 member in the least significant byte.</p>
<p><b>XCreateGlyphCursor</b> can generate <b>BadAlloc</b>, <b>BadFont</b>, and <b>BadValue</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadFont</b></dt> 
<dd>A value for a Font or GContext argument does not name a defined Font.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>Some argument or pair of arguments has the correct type and range but fails to match in some other way required by the request.</dd> 
<dt><b>BadPixmap</b></dt> 
<dd>A value for a Pixmap argument does not name a defined Pixmap.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xdefinecursor/">XDefineCursor</a></b>(3), <b><a href="/docs/linux/man/3-xloadfont/">XLoadFont</a></b>(3), <b><a href="/docs/linux/man/3-xrecolorcursor/">XRecolorCursor</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
