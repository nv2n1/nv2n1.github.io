---
title: "XftDrawSetClipRectangles(3)"
name: "xftdrawsetcliprectangles"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xftdrawsetcliprectangles/"
description: "Xft – X FreeType interface library"
---

<p>Xft – X FreeType interface library</p> <h2>DESCRIPTION</h2>
<p><b>Xft</b> is a simple library which draws text and graphics:</p>
<ul> <li>using information provided by the Fontconfig library,</li> <li><b>Xft</b> converts font glyphs using the FreeType rasterizer, and</li> <li>displays the converted font data using the X Rendering Extension.</li>
</ul>
<p>This manual page barely scratches the surface of this library.</p> <h2>HEADER FILE</h2>
<p><b>#include &lt;X11/Xft/Xft.h&gt;</b></p> <h2>CONSTANTS</h2>
<dl> 
<dt><b>XFT_MAJOR</b></dt> 
<dd>is the major version number of <b>Xft</b>.</dd> 
<dt><b>XFT_MINOR</b></dt> 
<dd>is the minor version number of <b>Xft</b>.</dd> 
<dt><b>XFT_REVISION</b></dt> 
<dd>is the revision number of <b>Xft</b>.</dd> 
<dt><b>XFT_VERSION</b></dt> 
<dd>is <b>XFT_MAJOR</b> times 10000 (ten thousand), plus <b>XFT_MINOR</b> times 100, plus <b>XFT_REVISION</b>.</dd> 
<dt><b>XftVersion</b></dt> 
<dd>is an alias for <b>XFT_VERSION</b>.</dd>
</dl>
<p>The following example illustrates how <b>Xft</b>'s version constants might be used: <br/>
</p>
<pre>    #if (XFT_VERSION &gt;= 20107)
    (void) puts(&quot;Version 2.1.7 or later of the Xft library is in&quot;
                &quot; use.&quot;);
    #else
    (void) printf(&quot;Insufficient version of Xft (%d.%d.%d) installed;
                  &quot; need at least version 2.1.7.\n&quot;, XFT_MAJOR,
                  XFT_MINOR,
                  XFT_REVISION);
    #endif
</pre> <h2>DATA TYPES</h2>
<p>Xft datatypes follow a naming convention, prefixing all names with “Xft”</p> <h3>From Xlib...</h3>
<p>Xlib datatypes do not follow a naming convention. They are documented in <i>Xlib - C Language Interface</i>.</p>
<p><b>Xft</b> uses these names: Bool, Colormap, Display, Drawable, Pixmap, Region, Visual, and XRectangle.</p>
<p>Some datatypes are especially relevant to <b>Xft</b>:</p>
<dl> 
<dt><b>Drawable</b></dt> 
<dd>Declared in <i>&lt;X11/X.h&gt;</i>, this is an X resource ID, e.g., a window associated with a display. Both windows and pixmaps can be used as sources and destinations in graphics operations. These windows and pixmaps are collectively known as drawables. However, an <b>InputOnly</b> window cannot be used as a source or destination in a graphics operation.</dd> 
<dt><b>Region</b></dt> 
<dd>Declared in <i>&lt;X11/Xutil.h&gt;</i> and <i>&lt;X11/Xregion.h&gt;</i>, a <b>Region</b> is an arbitrary set of pixel locations which Xlib can manipulate. Internally, a <b>Region</b> is represented by the union of an arbitrary number of rectangles. Xlib maintains a rectangle which tells it the extent of this union.</dd> 
<dt><b>Visual</b></dt> 
<dd>Declared in <i>&lt;X11/Xutil.h&gt;</i>, this structure contains information about the possible color mapping.</dd>
</dl> <h3>From XRender...</h3>
<p>The X Render Extension library datatypes are inspired by Xlib, but lack the corresponding documentation. Refer to the header file for details:</p> <p><i>&lt;X11/extensions/Xrender.h&gt;</i></p> <p>or read the source code (which provides an outline of libXrender).</p>
<p><b>Xft</b> uses these names: Picture, XGlyphInfo, XRenderColor.</p> <h3>From Fontconfig...</h3>
<p>Fontconfig datatypes follow a naming convention, prefixing all names with “Fc” which are documented in <i>Fontconfig Developers Reference</i>.</p>
<p><b>Xft</b> uses these Fontconfig names: FcBool, FcChar8, FcChar16, FcChar32, FcCharSet, FcEndian, FcFontSet, FcPattern, and FcResult.</p> <h3>From FreeType 2...</h3>
<p>FreeType 2 datatypes follow a naming convention, prefixing all names with “FT_” which are documented in <i>FreeType API Reference</i>.</p>
<p><b>Xft</b> uses these names: FT_Face, FT_Library, and FT_UInt.</p>
<p>FreeType 2 uses <b>FT_UInt</b> (an unsigned integer) to represent <i>glyphs</i>.</p> <h3>XftFont</h3><pre>typedef struct _XftFont {
	int	 ascent;
	int	 descent;
	int	 height;
	int	 max_advance_width;
	FcCharSet	*charset;
	FcPattern	*pattern;
} XftFont;
</pre>
<p>An <b>XftFont</b> is the primary data structure of interest to programmers using <b>Xft</b>; it contains general font metrics and pointers to the Fontconfig character set and pattern associated with the font.</p>
<p><b>XftFont</b>s are populated with any of <b>XftFontOpen</b>(), <b>XftFontOpenName</b>(), <b>XftFontOpenXlfd</b>(), <b>XftFontOpenInfo</b>(), or <b>XftFontOpenPattern</b>(). <b>XftFontCopy</b>() is used to duplicate <b>XftFont</b>s, and <b>XftFontClose</b>() is used to mark an <b>XftFont</b> as unused. <b>XftFont</b>s are internally allocated, reference-counted, and freed by <b>Xft</b>; the programmer does not ordinarily need to allocate or free storage for them.</p>
<p><b>XftDrawGlyphs</b>(), the <b>XftDrawString</b>*() family, <b>XftDrawCharSpec</b>(), and <b>XftDrawGlyphSpec</b>() use <b>XftFont</b>s to render text to an <b>XftDraw</b> object, which may correspond to either a core X drawable or an X Rendering Extension drawable.</p>
<p><b>XftGlyphExtents</b>() and the <b>XftTextExtents</b>*() family are used to determine the extents (maximum dimensions) of an <b>XftFont</b>.</p>
<p>An <b>XftFont</b>'s glyph or character coverage can be determined with <b>XftFontCheckGlyph</b>() or <b>XftCharExists</b>(). <b>XftCharIndex</b>() returns the <b>XftFont</b>-specific character index corresponding to a given Unicode codepoint.</p>
<p><b>XftGlyphRender</b>(), <b>XftGlyphSpecRender</b>(), <b>XftCharSpecRender</b>(), and the <b>XftTextRender</b>*() family use <b>XftFont</b>s to draw into X Rendering Extension <b>Picture</b> structures.</p>
<p><b>Note:</b> <b>XftDrawGlyphs</b>(), the <b>XftDrawString</b>*() family, <b>XftDrawCharSpec</b>(), and <b>XftDrawGlyphSpec</b>() provide a means of rendering fonts that is independent of the availability of the X Rendering Extension on the X server.</p> <h3><b>XftFontInfo</b></h3>
<p>is an opaque object that stores information about a font. <b>XftFontInfo</b> structures are created with <b>XftFontInfoCreate</b>(), freed with <b>XftFontInfoDestroy</b>(), and compared with <b>XftFontInfoEqual</b>(). <b>XftFontInfo</b> objects are internally allocated and freed by <b>Xft</b>; the programmer does not ordinarily need to allocate or free storage for them.</p>
<p>Each <b>XftFontInfo</b> structure in use is associated with a unique identifier, which can be retrieved with <b>XftFontInfoHash</b>(). An <b>XftFont</b> can be opened based on <b>XftFontInfo</b> data with <b>XftFontOpenInfo</b>().</p> <h3><b>XftColor</b></h3><pre>typedef struct _XftColor {
	unsigned long	 pixel;
	XRenderColor	 color;
} XftColor;
</pre>
<p>An <b>XftColor</b> object permits text and other items to be rendered in a particular color (or the closest approximation offered by the X visual in use).</p>
<p><b>XftColorAllocName</b>() and <b>XftColorAllocValue</b>() request a color allocation from the X server (if necessary) and initialize the members of <b>XftColor</b>. <b>XftColorFree</b>() instructs the X server to free the color currently allocated for an <b>XftColor</b>.</p>
<p>Once an <b>XftColor</b> has been initialized, <b>XftDrawSrcPicture</b>(), <b>XftDrawGlyphs</b>(), the <b>XftDrawString</b>*() family, <b>XftDrawCharSpec</b>(), <b>XftDrawCharFontSpec</b>(), <b>XftDrawGlyphSpec</b>(), <b>XftDrawGlyphFontSpec</b>(), and <b>XftDrawRect</b>() may be used to draw various objects using it.</p> <h3><b>XftDraw</b></h3>
<p>is an opaque object which holds information used to render to an X drawable using either the core protocol or the X Rendering extension.</p>
<p><b>XftDraw</b> objects are created with any of <b>XftDrawCreate</b>() (which associates an <b>XftDraw</b> with an existing X drawable), <b>XftDrawCreateBitmap</b>(), or <b>XftDrawCreateAlpha</b>(), and destroyed with <b>XftDrawDestroy</b>(). The X drawable associated with an <b>XftDraw</b> can be changed with <b>XftDrawChange</b>(). <b>XftDraw</b> objects are internally allocated and freed by <b>Xft</b>; the programmer does not ordinarily need to allocate or free storage for them.</p>
<p>The X <b>Display</b>, <b>Drawable</b>, <b>Colormap</b>, and <b>Visual</b> properties of an <b>XftDraw</b> can be queried with <b>XftDrawDisplay</b>(), <b>XftDrawDrawable</b>(), <b>XftDrawColormap</b>(), and <b>XftDrawVisual</b>(), respectively.</p>
<p>Several functions use <b>XftDraw</b> objects: <b>XftDrawCharFontSpec</b>(), <b>XftDrawCharSpec</b>(), <b>XftDrawGlyphFontSpec</b>(), <b>XftDrawGlyphSpec</b>(), <b>XftDrawGlyphs</b>(), <b>XftDrawRect</b>(), <b>XftDrawSetClip</b>(), <b>XftDrawSetClipRectangles</b>(), <b>XftDrawSetSubwindowMode</b>(), and the <b>XftDrawString</b>*() family.</p>
<p>The X Rendering Extension <b>Picture</b> associated with an <b>XftDraw</b> is returned by <b>XftDrawPicture</b>(), and <b>XftDrawSrcPicture</b>(). It is used by <b>XftCharFontSpecRender</b>(), <b>XftCharSpecRender</b>(), <b>XftGlyphFontSpecRender</b>(), <b>XftGlyphRender</b>(), <b>XftGlyphSpecRender</b>(), and the <b>XftTextRender</b>*() family.</p> <h3><b>XftCharSpec</b></h3><pre>typedef struct _XftCharSpec {
	FcChar32	 ucs4;
	short	 x;
	short	 y;
} XftCharSpec;
</pre>
<p><b>XftCharSpec</b> is used by <b>XftDrawCharSpec</b>(), and <b>XftCharSpecRender</b>().</p> <h3><b>XftCharFontSpec</b></h3><pre>typedef struct _XftCharFontSpec {
	XftFont	*font;
	FcChar32	 ucs4;
	short	 x;
	short	 y;
} XftCharFontSpec;
</pre>
<p><b>XftCharFontSpec</b> is used by <b>XftCharFontSpecRender</b>().</p> <h3><b>XftGlyphSpec</b></h3><pre>typedef struct _XftGlyphSpec {
	FT_UInt	  glyph;
	short	  x;
	short	  y;
} XftGlyphSpec;
</pre>
<p><b>XftGlyphSpec</b> is used by <b>XftDrawGlyphSpec</b>().</p> <h3>XftGlyphFontSpec</h3><pre>typedef struct _XftGlyphFontSpec {
	XftFont	*font;
	FT_UInt	 glyph;
	short	 x;
	short	 y;
} XftGlyphFontSpec;
</pre>
<p><b>XftGlyphFontSpec</b> is used by <b>XftDrawGlyphFontSpec</b>(), and <b>XftGlyphFontSpecRender</b>().</p> <h2>FUNCTIONS</h2> <h3>Initialization</h3>
<p>A typical application using <b>Xft</b> does not explicitly initialize the library. That is usually done as a side-effect of opening a font.</p>
<p>When <b>Xft</b> initializes, it collects information about the display, and stores some of that information in a Fontconfig pattern (essentially a collection of properties with typed values). The calling application can modify that pattern to change the library's behavior.</p>
<p>Not all of the collected information is stored in a pattern. The remainder is stored in internal data structures. <b>Xft</b> makes some of that available to the application via functions.</p>

<dl> 
<dt><b>Bool</b> <b>XftDefaultHasRender</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>);
    </pre> <p>Obtain information about the display <i>dpy</i> if not done already, and return true if <b>Xft</b> found that the display supports the X Render extension, and if it is able to find a suitable <b>XRenderPictFormat</b> (X Render's datatype which is analogous to Xlib's Visual) on the display.</p>  </dd> 
<dt><b>Bool</b> <b>XftDefaultSet</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>FcPattern</b>	*<i>defaults</i>);
    </pre> <p>Obtain information about the display <i>dpy</i> if not done already, and set the Fontconfig pattern holding default properties which <b>Xft</b> will use for this display.</p> </dd>
<dd><b>Xft</b> uses those properties initially to obtain these limits:</dd></dl> <dl> 
<dt>XFT_MAX_GLYPH_MEMORY</dt> 
<dd>(maxglyphmemory). This is the maximum amount of glyph memory for all fonts used by <b>Xft</b> (default: 4*1024*1024).</dd> 
<dt>XFT_MAX_UNREF_FONTS</dt> 
<dd>(maxunreffonts). This is the maximum number of unreferenced fonts (default: 16).</dd> 
<dt>XFT_TRACK_MEM_USAGE	</dt> 
<dd>(trackmemusage). When true, <b>Xft</b> tracks usage of glyph memory to improve performance when deciding which to unload when the maximum amount of glyph memory is reached (default: false).</dd>
<dd><b>Xft</b> also uses these default properties in <b>XftDefaultSubstitute</b>().  </dd></dl>
<dl> 
<dt><b>void</b> <b>XftDefaultSubstitute</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>int</b>	 <i>screen</i>,
	<b>FcPattern</b>	*<i>pattern</i>);
    </pre> <p><b>Xft</b> fills in missing properties in the given <i>pattern</i> using default properties for the specified display <i>dpy</i>, e.g., as set in <b>XftDefaultSet</b>().</p> </dd>
<dd>Typical <b>Xft</b> applications use this function to help Fontconfig choose a suitable font. These properties are substituted before calling <b>FcDefaultSubstitute</b>():</dd></dl> <dl> 
<dt>FC_ANTIALIAS</dt> 
<dd>True if FreeType should use antialiasing (default: False). (default: True).</dd> 
<dt>FC_AUTOHINT</dt> 
<dd>True if FreeType should use autohinting (default: False).</dd> 
<dt>FC_DPI</dt> 
<dd>Dots/inch used for resolution (default: computed from the display height).</dd> 
<dt>FC_EMBOLDEN</dt> 
<dd>True if <b>FT_GlyphSlot_Embolden</b>() should be used to embolden a font (default: False).</dd> 
<dt>FC_HINTING</dt> 
<dd>True if hinting should be used when filling in properties to open a font (default: True).</dd> 
<dt>FC_HINT_STYLE</dt> 
<dd>Hinting style used when filling in properties to open a font (default: FC_HINT_FULL).</dd> 
<dt>FC_LCD_FILTER</dt> 
<dd>Parameter passed to <b>FT_Library_SetLcdFilter</b>() when loading glyphs (default: FC_LCD_DEFAULT).</dd> 
<dt>FC_MINSPACE</dt> 
<dd>Minimum space value used when filling in properties to open a font (default: False).</dd> 
<dt>FC_RGBA</dt> 
<dd>RGBA value used when filling in properties to open a font (default: computed by calling <b>XRenderQuerySubpixelOrder</b>()).</dd> 
<dt>FC_SCALE</dt> 
<dd>Scale used in Fontconfig (default: 1.0).</dd> 
<dt>XFT_MAX_GLYPH_MEMORY</dt> 
<dd>Maximum memory for one font (default: 1024*1024).</dd> 
<dt>XFT_RENDER</dt> 
<dd>True if the display supports X Render extension (default: result from <b>XftDefaultHasRender</b>()).</dd>
</dl> 
<dl> 
<dt><b>FcBool</b> <b>XftInit</b> (</dt> 
<dd> <pre>	<b>_Xconst char</b>	*<i>config</i>);
    </pre> <p>Initializes the Fontconfig library (calling <b>FcInit</b>()).</p> </dd>
<dd>The <i>config</i> parameter is unused.</dd> 
 
<dd><b>Xft</b> does not deinitialize the Fontconfig library when it is done.  </dd></dl>
<dl> 
<dt><b>FcBool</b> <b>XftInitFtLibrary</b> (<b>void</b>);</dt> 
<dd>  <p>Initializes the FreeType library (calling <b>FT_Init_FreeType</b>() to create a library object) if it has not already been initialized. This is needed before using the FreeType library to read font data from a file.</p> </dd>
<dd><b>Xft</b> calls <b>XftInitFtLibrary</b>() internally via <b>XftFontInfoCreate</b>() and <b>XftFontOpenPattern</b>().</dd> 
 
<dd><b>Xft</b> does not discard the library object (e.g., using <b>FT_Done_FreeType</b>()) when it is done.  </dd></dl>
<dl> 
<dt><b>int</b> <b>XftGetVersion</b> (<b>void</b>);</dt> 
<dd>  <p>Return <b>XftVersion</b>, enabling an application to determine the actual version of <b>Xft</b> which is in use.</p> </dd>
</dl> <h3>Opening and Matching Fonts</h3>
<dl> 
<dt><b>XftFont</b> *<b>XftFontOpen</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>int</b>	 <i>screen</i>,
	...);
    </pre> <p><b>XftFontOpen</b> takes a list of pattern element triples of the form <i>field</i>,<i> type</i>,<i> value</i> (terminated with a NULL), matches that pattern against the available fonts, and opens the matching font, sizing it correctly for screen number <i>screen</i> on display <i>dpy</i>. Return the matched font, or NULL if no match is found.</p> </dd>
</dl>
<p>Example: <br/>
</p>
<pre>    font = XftFontOpen (dpy, screen,
                        XFT_FAMILY, XftTypeString, &quot;charter&quot;,
                        XFT_SIZE, XftTypeDouble, 12.0,
                        NULL);
</pre>
<dl> 
 
<dd>This opens the “charter” font at 12 points. The point size is automatically converted to the correct pixel size based on the resolution of the monitor.</dd>
</dl>
<dl> 
<dt><b>XftFont</b> *<b>XftFontOpenName</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>int</b>	 <i>screen</i>,
	<b>_Xconst char</b>	*<i>name</i>);
    </pre> <p><b>XftFontOpenName</b> behaves as <b>XftFontOpen</b> does, except that it takes a Fontconfig pattern string (which is passed to the Fontconfig library's <b>FcNameParse</b>() function).</p> </dd> 
<dt><b>XftFont</b> *<b>XftFontOpenXlfd</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>int</b>	 <i>screen</i>,
	<b>_Xconst char</b>	*<i>xlfd</i>)
    </pre> <p><b>XftFontOpenXlfd</b> behaves as <b>XftFontOpen</b> does, except that it takes a string containing an X Logical Font Description (XLFD), and uses the <b>XftXlfdParse</b>() function.</p> </dd> 
<dt><b>FcPattern</b> *<b>XftFontMatch</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>int</b>	 <i>screen</i>,
	<b>_Xconst FcPattern</b>	*<i>pattern</i>,
	<b>FcResult</b>	*<i>result</i>);
    </pre> <p>Also used internally by the <b>XftFontOpen</b>* functions, <b>XftFontMatch</b> can also be used directly to determine the Fontconfig font pattern resulting from an <b>Xft</b> font open request.</p>  </dd> 
<dt><b>FcPattern</b> *<b>XftXlfdParse</b> (</dt> 
<dd> <pre>	<b>_Xconst char</b>	*<i>xlfd_orig</i>,
	<b>Bool</b>	<i>ignore_scalable</i>,
	<b>Bool</b>	<i>complete</i>);
    </pre> <p><b>XftXlfdParse</b> parses the <i>xlfd_orig</i> parameter according to the <i>X Logical Font Description Conventions</i> document, but ignores some of the fields: <i>setwidth_name</i>, <i>add_style_name</i>, <i>spacing</i>, and <i>average_width</i>.</p> </dd>
<dd><b>XftXlfdParse</b> creates a Fontconfig pattern, setting the property <b>XFT_XLFD</b> to the <i>xlfd_orig</i> value, and maps the collected information to Fontconfig properties. Empty or “*” fields are ignored:</dd></dl> <dl> 
<dt>FC_FOUNDRY</dt> 
<dd>from <i>foundry</i>.</dd> 
<dt>FC_FAMILY</dt> 
<dd>from <i>family</i>.</dd> 
<dt>FC_WEIGHT</dt> 
<dd><i>weight_name</i>, defaulting to FC_WEIGHT_MEDIUM.</dd> 
<dt>FC_SLANT</dt> 
<dd>from <i>slant</i>, defaulting to FC_SLANT_ROMAN.</dd> 
<dt>FC_SIZE</dt> 
<dd>from <i>point_size</i>.</dd> 
<dt>FC_PIXEL_SIZE</dt> 
<dd>from <i>pixel_size</i>. If <i>point_size</i> was set, as well as <i>resolution_x</i>and <i>resolution_y</i>, then the value is scaled convert the font's height to points.</dd>
</dl> <h3>Families of Functions</h3>
<p><b>Xft</b> provides groups of drawing functions which differ according to the way the data is encoded, e.g., 8-bit (ISO-8859-1) versus UTF-8. Here is a summary of these related functions:</p>
<table> <tr> <td><b>Encoding</b></td> <td><b>XftDrawString*</b></td> <td><b>XftTextExtents*</b></td> <td><b>XftTextRender*</b></td> </tr> <tr> </tr> <tr> <td>8</td> <td>XftDrawString8</td> <td>XftTextExtents8</td> <td>XftTextRender8</td> </tr> <tr> <td>16</td> <td>XftDrawString16</td> <td>XftTextExtents16</td> <td>XftTextRender16</td> </tr> <tr> <td>16BE</td> <td>XftDrawString16</td> <td>XftTextExtents16</td> <td>XftTextRender16BE</td> </tr> <tr> <td>16LE</td> <td>XftDrawString16</td> <td>XftTextExtents16</td> <td>XftTextRender16LE</td> </tr> <tr> <td>32</td> <td>XftDrawString32</td> <td>XftTextExtents32</td> <td>XftTextRender32</td> </tr> <tr> <td>32BE</td> <td>XftDrawString32</td> <td>XftTextExtents32</td> <td>XftTextRender32BE</td> </tr> <tr> <td>32LE</td> <td>XftDrawString32</td> <td>XftTextExtents32</td> <td>XftTextRender32LE</td> </tr> <tr> <td>UTF-8</td> <td>XftDrawStringUtf8</td> <td>XftTextExtentsUtf8</td> <td>XftTextRenderUtf8</td> </tr> <tr> <td>UTF-16</td> <td>XftDrawStringUtf16</td> <td>XftTextExtentsUtf16</td> <td>XftTextRenderUtf16</td> </tr>
</table> <h3>Determining Text Extents</h3>
<p><b>Xft</b> provides several functions for determining the required height and width for displaying a text-string. After accounting for the <i>offset</i>, in cases where the string will be shifted up, down, left or right, these numbers are referred to as <i>text extents</i>.</p>

<dl> 
<dt><b>void</b> <b>XftTextExtents8</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>XftFont</b>	*<i>font</i>,
	<b>_Xconst FcChar8</b>	*<i>string</i>,
	<b>int</b>	 <i>len</i>,
	<b>XGlyphInfo</b>	*<i>extents</i>);
    </pre> <p><b>XftTextExtents8</b> computes the pixel extents on display <i>dpy</i> of no more than <i>len</i> glyphs of a <i>string</i> consisting of eight-bit characters when drawn with <i>font</i>, storing them in <i>extents</i>.</p> </dd> 
<dt><b>void</b> <b>XftTextExtents16</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>XftFont</b>	*<i>font</i>,
	<b>_Xconst FcChar16</b>	*<i>string</i>,
	<b>int</b>	 <i>len</i>,
	<b>XGlyphInfo</b>	*<i>extents</i>);
    </pre> <p><b>XftTextExtents16</b> computes the pixel extents on display <i>dpy</i> of no more than <i>len</i> glyphs of a <i>string</i> consisting of sixteen-bit characters when drawn with <i>font</i>, storing them in <i>extents</i>.</p> </dd> 
<dt><b>void</b> <b>XftTextExtents32</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>XftFont</b>	*<i>font</i>,
	<b>_Xconst FcChar32</b>	*<i>string</i>,
	<b>int</b>	 <i>len</i>,
	<b>XGlyphInfo</b>	*<i>extents</i>);
    </pre> <p><b>XftTextExtents32</b> computes the pixel extents on display <i>dpy</i> of no more than <i>len</i> glyphs of a <i>string</i> consisting of thirty-two-bit characters when drawn with <i>font</i>, storing them in <i>extents</i>.</p> </dd> 
<dt><b>void</b> <b>XftTextExtentsUtf8</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>XftFont</b>	*<i>font</i>,
	<b>_Xconst FcChar8</b>	*<i>string</i>,
	<b>int</b>	 <i>len</i>,
	<b>XGlyphInfo</b>	*<i>extents</i>);
    </pre> <p><b>XftTextExtentsUtf8</b> computes the pixel extents on display <i>dpy</i> of no more than <i>len</i> bytes of a UTF-8 encoded <i>string</i> when drawn with <i>font</i>, storing them in <i>extents</i>.</p> </dd> 
<dt><b>void</b> <b>XftTextExtentsUtf16</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>XftFont</b>	*<i>font</i>,
	<b>_Xconst FcChar8</b>	*<i>string</i>,
	<b>FcEndian</b>	 <i>endian</i>,
	<b>int</b>	 <i>len</i>,
	<b>XGlyphInfo</b>	*<i>extents</i>);
    </pre> <p><b>XftTextExtentsUtf16</b> computes the pixel extents on display <i>dpy</i> of no more than <i>len</i> bytes of a UTF-16LE- or UTF-16BE-encoded <i>string</i> when drawn with <i>font</i>, storing them in <i>extents</i>. The endianness of <i>string</i> must be specified in <i>endian</i>.</p> </dd> 
<dt><b>void</b> <b>XftGlyphExtents</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>XftFont</b>	*<i>font</i>,
	<b>_Xconst FT_UInt</b>	*<i>glyphs</i>,
	<b>int</b>	 <i>nglyphs</i>,
	<b>XGlyphInfo</b>	*<i>extents</i>);
    </pre> <p>Also used internally by the <b>XftTextExtents</b>*() functions, <b>XftGlyphExtents</b> computes the pixel extents on display <i>dpy</i> of no more than <i>nglyphs</i> in the array <i>glyphs</i> drawn with <i>font</i>, storing them in <i>extents</i>.</p> </dd>
<dd>If any of the <i>glyphs</i> are missing (determined by a check with <b>XftFontCheckGlyph</b>()), the corresponding entry in <i>extents</i> is filled with zeroes.</dd></dl> <h3>Managing XftColor</h3>
<dl> 
<dt><b>Bool</b> <b>XftColorAllocName</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>_Xconst Visual</b>	*<i>visual</i>,
	<b>Colormap</b>	 <i>cmap</i>,
	<b>_Xconst char</b>	*<i>name</i>,
	<b>XftColor</b>	*<i>result</i>);
    </pre> <p>Use <b>XAllocNamedColor</b>() to look up the named color <i>name</i> for the screen associated with the colormap <i>cmap</i>.</p> </dd>
</dl> <ul> <li>If <b>XAllocNamedColor</b>() returns nonzero, <b>XftColorAllocName</b>() fills in the resulting <b>XftColor</b> pixel field with the closest color supported by the screen, as well as the exact red, green and blue fields from the database, and returns True.</li> <li>If <b>XAllocNamedColor</b>() returns zero, <b>XftColorAllocName</b>() returns False, and does not update the <b>XftColor</b> referenced by <i>result</i>.</li>
</ul> <dl> 
 
<dd>The <i>visual</i> parameter is unused.  </dd>
</dl>
<dl> 
<dt><b>Bool</b> <b>XftColorAllocValue</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>Visual</b>	*<i>visual</i>,
	<b>Colormap</b>	 <i>cmap</i>,
	<b>_Xconst XRenderColor</b>	*<i>color</i>,
	<b>XftColor</b>	*<i>result</i>);
    </pre> <p>Allocate a color value:</p> </dd>
</dl> <ul> <li>If the <i>visual</i> class is TrueColor, <b>XftColorAllocValue</b>() sets the <i>pixel</i> field in the <b>XftColor</b> referenced by <i>result</i> using the red, green and blue fields from the <i>color</i> parameter.</li> <li>If the <i>visual</i> class is not TrueColor, <b>XftColorAllocValue</b>() calls <b>XAllocColor</b>() to allocate an entry in the colormap <i>cmap</i>. which returns the pixel value of the color closest to the specified RGB elements supported by the hardware.</li>
</ul>
<dl> 
 
<dd>If <b>XAllocColor</b>() succeeds <b>XftColorAllocValue</b>() stores that pixel value in the <b>XRenderColor</b> referenced by <i>result</i> and returns True.</dd> 
 
<dd>If <b>XAllocColor</b>() fails, <b>XftColorAllocValue</b>() returns False and does not modify the result.</dd>
</dl> 
<dl> 
<dt><b>void</b> <b>XftColorFree</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>Visual</b>	*<i>visual</i>,
	<b>Colormap</b>	 <i>cmap</i>,
	<b>XftColor</b>	*<i>color</i>);
    </pre> <p>If the <i>visual</i> class is not TrueColor, <b>Xft</b> calls <b>XFreeColors</b>() to free the entry from the colormap <i>cmap</i> whose pixel value in the <i>color</i> parameter was allocated by <b>XftColorAllocName</b>().</p> </dd>
</dl> <h3>Managing XftDraw</h3>
<dl> 
<dt><b>XftDraw</b> *<b>XftDrawCreate</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>Drawable</b>	 <i>drawable</i>,
	<b>Visual</b>	*<i>visual</i>,
	<b>Colormap</b>	 <i>colormap</i>);
    </pre> <p><b>XftDrawCreate</b> creates a structure that can be used to render text and rectangles using the specified <i>drawable</i>, <i>visual</i>, and <i>colormap</i> on <i>display</i>.</p> </dd> 
<dt><b>XftDraw</b> *<b>XftDrawCreateBitmap</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i><b>,</b>
	<b>Pixmap</b>	 <i>bitmap</i><b>);</b>
    </pre> <p><b>XftDrawCreateBitmap</b> behaves as <b>XftDrawCreate</b>(), except that it uses an X pixmap of color depth 1 instead of an X drawable.</p> </dd> 
<dt><b>XftDraw *</b> <b>XftDrawCreateAlpha</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>Pixmap</b>	 <i>pixmap</i>,
	<b>int</b>	 <i>depth</i>);
    </pre> <p><b>XftDrawCreateAlpha</b> behaves as <b>XftDrawCreate</b>(), except that it uses an X pixmap of color depth <i>depth</i> instead of an X drawable.</p> </dd> 
<dt><b>void</b> <b>XftDrawChange</b> (</dt> 
<dd> <pre>	<b>XftDraw</b>	*<i>draw</i>,
	<b>Drawable</b>	 <i>drawable</i>);
    </pre> <p><b>XftDrawChange</b> changes the X drawable association of the existing <b>Xft</b> draw object <i>draw</i> from its current value to <i>drawable</i>.</p> </dd> 
<dt><b>Display</b> *<b>XftDrawDisplay</b> (</dt> 
<dd> <pre>	<b>XftDraw</b>	*<i>draw</i>);
    </pre> <p><b>XftDrawDisplay</b> returns a pointer to the display associated with the <b>Xft</b> draw object <i>draw</i>.</p> </dd> 
<dt><b>Drawable</b> <b>XftDrawDrawable</b> (</dt> 
<dd> <pre>	<b>XftDraw</b>	*<i>draw</i>);
    </pre> <p><b>XftDrawDrawable</b> returns the X drawable associated with the <b>Xft</b> draw object <i>draw</i>.</p> </dd> 
<dt><b>Colormap</b> <b>XftDrawColormap</b> (</dt> 
<dd> <pre>	<b>XftDraw</b>	*<i>draw</i>);
    </pre> <p><b>XftDrawColormap</b>() returns the colormap associated with the <b>Xft</b> draw object <i>draw</i>.</p> </dd> 
<dt><b>Visual</b> *<b>XftDrawVisual</b> (</dt> 
<dd> <pre>	<b>XftDraw</b>	*<i>draw</i>);
    </pre> <p><b>XftDrawVisual</b> returns a pointer to the visual associated with the <b>Xft</b> draw object <i>draw</i>.</p> </dd> 
<dt><b>Picture</b> <b>XftDrawPicture</b> (</dt> 
<dd> <pre>	<b>XftDraw</b>	*<i>draw</i>);
    </pre> <p><b>XftDrawPicture</b> returns the picture associated with the <b>Xft</b> draw object <i>draw</i>.</p> </dd>
<dd>If the the X server does not support the X Rendering Extension, 0 is returned.</dd></dl>
<dl> 
<dt><b>Picture</b> <b>XftDrawSrcPicture</b> (</dt> 
<dd> <pre>	<b>XftDraw</b>	*<i>draw</i>,
	<b>_Xconst XftColor</b>	*<i>color</i>);
    </pre> <p>Return an X Render Picture object, which is used for rendering glyphs, e.g., with <b>XftGlyphRender</b>(), <b>XftGlyphSpecRender</b>(), or <b>XftGlyphFontSpecRender</b>(), by <b>XftDrawGlyphs</b>(), <b>XftDrawGlyphSpec</b>(), <b>XftDrawGlyphFontSpec</b>(), respectively.</p> </dd>
<dd>If the X server does not support the X Render extension, those functions use <b>XftGlyphCore</b>(), <b>XftGlyphSpecCore</b>(), or <b>XftGlyphFontSpecCore</b>().  </dd></dl>
<dl> 
<dt><b>void</b> <b>XftDrawDestroy</b> (</dt> 
<dd> <pre>	<b>XftDraw</b>	*<i>draw</i>);
    </pre> <p><b>XftDrawDestroy</b> destroys <i>draw</i> (created by one of the <b>XftDrawCreate</b>*() functions) and frees the memory that was allocated for it.</p>  </dd> 
<dt><b>Bool</b> <b>XftDrawSetClip</b> (</dt> 
<dd> <pre>	<b>XftDraw</b>	*<i>draw</i>,
	<b>Region</b>	 <i>r</i>);
    </pre> <p>Set up clipping for the given <b>XftDraw</b> parameter <i>draw</i> starting with a <b>Region</b>:</p> </dd>
</dl> <ul> <li>If the <b>Region</b> parameter <i>r</i> is not null, <b>Xft</b> creates a new <b>Region</b> (to copy the parameter),</li> <li><b>Xft</b> destroys any existing clipping region.</li> <li><b>Xft</b> sets the clip_type for the <i>draw</i> parameter to <b>XftClipTypeRegion</b> if the <i>r</i> parameter was not null. Otherwise it sets the clip_type to <b>XftClipTypeNone</b>.</li> <li>Finally, <b>Xft</b> updates clipping for existing objects, updates the clip_mask for its X Render <b>Picture</b> object and sets the clipping-mask in the graphic context (GC) associated with the <b>XftDraw</b> parameter.</li>
</ul> <dl> 
 
<dd><b>XftDrawSetClip</b>() returns <b>True</b> if no change was necessary, or if the operation succeeded. It returns <b>False</b> if it was unable to create the new <b>Region</b>().  </dd>
</dl>
<dl> 
<dt><b>Bool</b> <b>XftDrawSetClipRectangles</b> (</dt> 
<dd> <pre>	<b>XftDraw</b>	*<i>draw</i>,
	<b>int</b>	 <i>xOrigin</i>,
	<b>int</b>	 <i>yOrigin</i>,
	<b>_Xconst XRectangle</b>	*<i>rects</i>,
	<b>int</b>	 <i>n</i>);
    </pre> <p>Like <b>XftDrawSetClip</b>(), <b>XftDrawSetClipRectangles()</b> sets up clipping for the given <b>XftDraw</b> parameter <i>draw</i> but uses a set of <i>n</i> rectangles (the <i>rects</i> parameter) which could be used to construct a <b>Region .</b></p> </dd>
<dd><b>Xft</b> sets the clip_type for <i>draw</i> to XftClipTypeRectangles and uses <b>XSetClipRectangles</b>() for core (X11) clipping and <b>XRenderSetPictureClipRectangles</b>() for X Render clipping.  </dd></dl>
<dl> 
<dt><b>void</b> <b>XftDrawSetSubwindowMode</b> (</dt> 
<dd> <pre>	<b>XftDraw</b>	*<i>draw</i>,
	<b>int</b>	 <i>mode</i>);
    </pre> <p>Sets the subwindow-mode for the given <b>XftDraw</b> parameter <i>draw</i>. The mode can be either <b>ClipByChildren</b> (the default), or <b>IncludeInferiors</b>:</p> </dd>
</dl> <ul> <li>For <b>ClipByChildren</b>, both source and destination windows are additionally clipped by all viewable <b>InputOutput</b> children.</li> <li>For <b>IncludeInferiors</b>, neither source nor destination window is clipped by inferiors. This will result in including subwindow contents in the source and drawing through subwindow boundaries of the destination.</li>
</ul> <dl> 
 
<dd>In addition to the subwindow-mode maintained by <b>Xft</b>, it updates the subwindow mode for any associated graphics context <b>GC</b> using <b>XSetSubwindowMode</b>() as well as for an X Render <b>Picture</b> using <b>XRenderChangePicture</b>().</dd>
</dl> <h3>Drawing Strings</h3>
<dl> 
<dt><b>void</b> <b>XftDrawString8</b> (</dt> 
<dd> <pre>	<b>XftDraw</b>	*<i>d</i>,
	<b>_Xconst XftColor</b>	*<i>color</i>,
	<b>XftFont</b>	*<i>font</i>,
	<b>int</b>	 <i>x</i>,
	<b>int</b>	 <i>y</i>,
	<b>_Xconst FcChar8</b>	*<i>string</i>,
	<b>int</b>	 <i>len</i>);
    </pre> <p><b>XftDrawString8</b> draws no more than <i>len</i> glyphs of <i>string</i> to <b>Xft</b> drawable <i>d</i> using <i>font</i> in <i>color</i> at position <i>x</i>,<i> y</i>.</p> </dd>
</dl> <h3>Drawing Other Things</h3>
<dl> 
<dt><b>void</b> <b>XftDrawRect</b> (</dt> 
<dd> <pre>	<b>XftDraw</b>	*<i>d</i>,
	<b>_Xconst XftColor</b>	*<i>color</i>,
	<b>int</b>	 <i>x</i>,
	<b>int</b>	 <i>y</i>,
	<b>unsigned int</b>	 <i>width</i>,
	<b>unsigned int</b>	 <i>height</i>);
    </pre> <p><b>XftDrawRect</b> draws a solid rectangle of the specified <i>color</i>, <i>width</i>, and <i>height</i> at position <i>x</i>,<i> y</i> to <b>Xft</b> drawable <i>d</i>.</p>  </dd> 
<dt><b>void</b> <b>XftCharFontSpecRender</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>int</b>	 <i>op</i>,
	<b>Picture</b>	 <i>src</i>,
	<b>Picture</b>	 <i>dst</i>,
	<b>int</b>	 <i>srcx</i>,
	<b>int</b>	 <i>srcy</i>,
	<b>_Xconst XftCharFontSpec</b>	*<i>chars</i>,
	<b>int</b>	 <i>len</i>);
    </pre> <p><b>XftCharFontSpecRender</b>() converts the <i>chars</i> parameter from <b>XftCharFontSpec</b> to <b>XftGlyphFontSpec</b>, passing the converted array along with the other parameters unchanged to <b>XftGlyphFontSpecRender</b>() to render the data.</p>  </dd> 
<dt><b>void</b> <b>XftDrawGlyphFontSpec</b> (</dt> 
<dd> <pre>	<b>XftDraw</b>	*<i>draw</i>,
	<b>_Xconst XftColor</b>	*<i>color</i>,
	<b>_Xconst XftGlyphFontSpec</b>	*<i>glyphs</i>,
	<b>int</b>	 <i>len</i>);
    </pre> <p>Draw a list of glyphs associated with fonts at specified coordinates, passed as an array of <i>len</i> <b>XftGlyphFontSpec</b> structures via the parameter <i>glyphs</i>. All of the glyphs are drawn using the color specified in the <i>color</i> parameter.</p> </dd>
<dd>For each entry in the <i>glyphs</i> array:</dd></dl> <ul> <li>If the associated font uses the X Render extension, then <b>Xft</b> uses <b>XftGlyphFontSpecRender</b>() to draw the glyph, using a <b>Picture</b> obtained from calling <b>XftDrawSrcPicture ()</b> with the <i>draw</i> and <i>color</i> parameters.</li> <li>Otherwise, <b>Xft</b> provides an analogous feature using Xlib.</li>
</ul> 
<dl> 
<dt><b>void</b> <b>XftGlyphFontSpecRender</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>int</b>	 <i>op</i>,
	<b>Picture</b>	 <i>src</i>,
	<b>Picture</b>	 <i>dst</i>,
	<b>int</b>	 <i>srcx</i>,
	<b>int</b>	 <i>srcy</i>,
	<b>_Xconst XftGlyphFontSpec</b>	*<i>glyphs</i>,
	<b>int</b>	 <i>nglyphs</i>);
    </pre> <p>This involves several steps:</p> </dd>
</dl> <ul> <li>First, <b>Xft</b> ensures that the <i>glyphs</i> array is complete using <b>XftFontCheckGlyph</b>() and loading any missing glyphs with <b>XftFontLoadGlyphs</b>().</li> <li>Then <b>Xft</b> examines the glyphs to find the maximum Unicode value. That determines the encoding size, i.e., the <i>width</i>.</li> <li>Then, for each glyph, <b>Xft</b> checks if its Unicode value is handled by the corresponding font. If not, the value is set to zero (0), to ignore it. While doing this, <b>Xft</b> also remembers which was the first font used, and computes the position at which each glyph will be drawn.</li> <li><b>Xft</b> then constructs an equivalent array of glyphs in the format expected by the X Render library.</li> <li>Finally, <b>XftGlyphFontSpecRender</b>() uses the X Render extension to draw the glyphs, with the appropriate <b>XRenderCompositeText</b>*() function according to the <i>width</i>, and discards temporary data.</li>
</ul>
<dl> 
 
<dd>The <i>op</i>, <i>dst</i>, <i>src</i>, <i>srcx</i>, and <i>srcy</i> parameters are used as described in the documentation for the X Render library.</dd>
</dl> <h3>Manipulating patterns</h3>
<dl> 
<dt><b>FcFontSet</b> *<b>XftListFonts</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>int</b>	 <i>screen</i>,
	...);
    </pre> <p><b>Xft</b> uses <b>FcPatternVapBuild</b>() and <b>FcObjectSetVapBuild</b>() to process the variable-length parameter list, and <b>FcFontList</b>() to obtain a list of matching Fontconfig patterns, which it returns to the caller. The caller can dispose of the return value using <b>FcPatternDestroy</b>().</p>  </dd> 
<dt><b>FcPattern</b> *<b>XftNameParse</b> (</dt> 
<dd> <pre>	<b>_Xconst char</b>	*<i>name</i>);
    </pre> <p><b>Xft</b> uses Fontconfig to parse the name, passing the <i>name</i> to <b>FcNameParse</b>(), returning the result.</p>  </dd> 
<dt><b>FcBool</b> <b>XftNameUnparse</b> (</dt> 
<dd> <pre>	<b>FcPattern</b>	*<i>pat</i>,
	<b>char</b>	*<i>dest</i>,
	<b>int</b>	 <i>len</i>);
    </pre> <p>Like <b>XfgNameParse</b>(), <b>Xft</b> uses Fontconfig. In this case, it uses <b>FcNameUnparse</b>(), which converts the pattern <i>pat</i> back into a string that can be parsed. <b>XftNameUnparse</b>() stores the result via the caller's pointer <i>dest</i>, but checks first if it will fit, using the <i>len</i> parameter. If it fits, <b>Xft</b> copies the string and returns <b>FcTrue</b>, otherwise it returns <b>FcFalse</b>.</p> </dd>
</dl> <h3>Manipulating Font data</h3>
<dl> 
<dt><b>void</b> <b>XftFontLoadGlyphs</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>XftFont</b>	*<i>pub</i>,
	<b>FcBool</b>	 <i>need_bitmaps</i>,
	<b>_Xconst FT_UInt</b>	*<i>glyphs</i>,
	<b>int</b>	 <i>nglyph</i>);
    </pre> <p>Using <b>FT_Load_Glyph</b>(), load <i>nglyphs</i> for the glyph indices (Unicode values) listed in the array <i>glyphs</i> from the given font <i>pub</i>.</p> </dd>
<dd>Loading a glyph entails more than just reading data into memory. <b>Xft</b> uses the Fontconfig pattern associated with the display <i>dpy</i> (e.g., via <b>XftDefaultSet</b>()) to determine whether to use a bounding box, clip the glyphs into those bounds, scale the glyphs, compute font metrics, and add it to the X Render extension using <b>XRenderAddGlyphs</b>().  </dd></dl>
<dl> 
<dt><b>void</b> <b>XftFontUnloadGlyphs</b> (</dt> 
<dd> <pre>	<b>Display</b>	*<i>dpy</i>,
	<b>XftFont</b>	*<i>pub</i>,
	<b>_Xconst FT_UInt</b>	*<i>glyphs</i>,
	<b>int</b>	 <i>nglyph</i>);
    </pre> <p>Discards data for up to <i>nglyph</i> glyphs whose glyph indices (Unicode values) are listed in the array <i>glyphs</i> for the given font <i>pub</i>. If the glyphs were added to the X Render extension, <b>Xft</b> removes those using <b>XRenderFreeGlyphs</b>(). <b>Xft</b> keeps track of the amount of memory used for glyphs, and updates the usage associated with the display <i>dpy</i>.</p>  </dd> 
<dt><b>FT_Face</b> <b>XftLockFace</b> (</dt> 
<dd> <pre>	<b>XftFont</b>	*<i>pub</i>);
    </pre> <p>If no FreeType 2 “face” (in-memory representation of a given typeface in a given style) has been created for the <i>pub</i> font, create one using <b>FT_New_Face</b>(). Face-locks are a reference count used by <b>Xft</b> to ensure that only one face is created, and that it is retained until the font is no longer used.</p> </dd>
<dd>Face-locking is used directly in <b>XftCharIndex</b>() and <b>XftFontLoadGlyphs</b>(), which in turn are used in many functions of <b>Xft</b>.</dd> 
 
<dd>Face-locking was introduced in version 1 (October 2002). A few applications, such as Gdk/Gimp relied upon these functions. In version 2.1.9 (June 2006), face-locking was retained as part of the public API when improved shared-library configurations provided for hiding private symbols.  </dd></dl>
<dl> 
<dt><b>void</b> <b>XftUnlockFace</b> (</dt> 
<dd> <pre>	<b>XftFont</b>	*<i>pub</i>);
    </pre> <p>Decrements the reference count for the FreeType 2 “face” associated with the font.</p> </dd>
<dd><b>FT_Face</b> objects are deallocated using <b>FT_Done_Face</b>(). <b>Xft</b> does this in <b>XftFontInfoDestroy</b>() and when cleaning up on failure in <b>XftFontInfoCreate</b>() and <b>XftFontOpenPattern</b>().</dd></dl> <h2>DEBUGGING</h2>
<p><b>Xft</b> reads the environment variable <b>XFT_DEBUG</b> and converts that to an integer. Each bit in the resulting value tells <b>Xft</b> to print debugging information to the standard output:</p>
<dl> 
<dt>1</dt> 
<dd>font-opening</dd> 
<dt>2</dt> 
<dd>additional font-matching and opening (verbose)</dd> 
<dt>4</dt> 
<dd>shows details about the <b>XRenderPictFormat</b> which will be used.</dd> 
<dt>8</dt> 
<dd>shows the string which <b>XftDrawString8</b>() will draw.</dd> 
<dt>16</dt> 
<dd>shows which font-ids are matched.</dd> 
<dt>32</dt> 
<dd>shows useful information about the glyphs which will be drawn</dd> 
<dt>64</dt> 
<dd>shows an ASCII-art representation of the glyphs.</dd> 
<dt>128</dt> 
<dd>shows details about the memory-cache management</dd> 
<dt>256</dt> 
<dd>shows details about managing glyph cached-memory</dd> 
<dt>512</dt> 
<dd>shows a report on memory-usage</dd> 
<dt>1024</dt> 
<dd>shows details on extended management of glyph cached-memory</dd>
</dl> <h2>COMPATIBILITY</h2>
<p>As of version 2 (May 2002), <b>Xft</b> became relatively stable. It is expected to retain source and binary compatibility in future releases.</p>
<p><b>Xft</b> provides a compatibility interface to its previous major version, Xft 1.<i>x</i>, described below.</p> <h3>Xft 1.x Header File</h3>
<p><b>#include &lt;X11/Xft/XftCompat.h&gt;</b></p> <h3>Xft 1.x Data Types</h3>
<dl> 
<dt><b>XftPattern</b></dt> 
<dd>holds a set of names with associated value lists; each name refers to a property of a font. <b>XftPattern</b>s are used as inputs to the matching code as well as holding information about specific fonts.</dd> 
<dt><b>XftFontSet</b></dt> 
<dd>contains a list of <b>XftPattern</b>s. Internally, <b>Xft</b> uses this data structure to hold sets of fonts. Externally, <b>Xft</b> returns the results of listing fonts in this format.</dd> 
<dt><b>XftObjectSet</b></dt> 
<dd>holds a set of names and is used to specify which fields from fonts are placed in the the list of returned patterns when listing fonts.</dd>
</dl> <h2>AUTHOR</h2>
<p>Keith Packard <br/> Thomas E. Dickey (performance improvements)</p> <h2>SEE ALSO</h2>
<p><i>Fontconfig Developers Reference</i> <br/> <i>FreeType API Reference</i> <br/> <i>Xlib - C Language Interface</i> <br/> <i>X Logical Font Description Conventions</i></p>
