---
title: "asfont(3)"
name: "asfont"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asfont/"
description: "asfont – text drawing functionality and handling of TTF and X11 fonts libAfterImage/asfont.h"
---

<p><b>asfont</b> - text drawing functionality and handling of TTF and X11 fonts libAfterImage/asfont.h</p>  <h2>DESCRIPTION</h2><p>Text drawing functionality. Text is drawn as an ASImage with only alpha channel. Since alpha channel is 8 bit widths that allows for 256 shades to be used in rendered glyphs. That in turn allows for smoothing and antialiasing of the drawn text. Such an approcah allows for easy manipulation of the drawn text, such as changing color, making it transparent, texturizing, rotation, etc.</p>
<p>libAfterImage supports two types of fonts : Fonts that could be rendered using standard Xlib functionality, and fonts rendered by FreeType 2 library. That may include TrueType fonts. When fonts are obtained via Xlib special processing is performed in order to smooth its shape and leverage 256 shades palette available.</p>
<p>Any font being used is has to be opened first. At that time its properties are analysed and glyphs are cached in clients memory. Special RLE compression method is used for font glyphs, significantly reducing memory utilization without any effect on performance.</p>
<p>Font management and drawing functionality has been designed with internatiolization in mind, althou support for locales is not complete yet. <br/>
</p>
 <h2>SEE ALSO</h2><p>Structures : <br/> ASFontManager <br/> ASFont <br/> ASGlyph <br/> ASGlyphRange</p>
<p>Functions : <br/> create_font_manager(), destroy_font_manager(), <br/> open_freetype_font(), open_X11_font(), get_asfont(), <br/> destroy_font(), print_asfont(), print_asglyph(), <br/> draw_text(), <br/> get_asfont_glyph_spacing(), set_asfont_glyph_spacing()</p>
<p>Other libAfterImage modules : <br/> ascmap.h asfont.h asimage.h asvisual.h blender.h export.h <br/> import.h transform.h ximage.h <br/>
</p>
 <h2>AUTHOR</h2><p>Sasha Vasko &lt;sasha at aftercode dot net&gt; <br/> libAfterImage/MAX_GLYPHS_PER_FONT</p> <h2>NAMEMAX_GLYPHS_PER_FONT</h2>
<p>- Max value of glyphs per font allowed. We need that so we can detect and avoid broken fonts somehow.</p>
 <h2>SOURCE</h2><p> <br/> #define MAX_GLYPHS_PER_FONT 2048 <br/>
</p>
<p> <br/> libAfterImage/ASFontType</p> <h2>NAMEASFontType</h2>
<p>- Supported types of fonts - Xlib or FreeType 2 ASF_GuessWho will enable autodetection of the font type. It is attempted to be opened as FreeType font first, and if that fails - it will be opened as Xlib font.</p>
 <h2>SOURCE</h2><p> <br/> typedef enum { <br/> ASF_X11 = 0, <br/> ASF_Freetype = (0x01&lt;&lt;0), <br/> ASF_GuessWho = (0x01&lt;&lt;1), #define ASF_TypeMask (ASF_GuessWho|ASF_Freetype)</p>
<p> <br/> /* flags below should be combined with one of the above values */ <br/> ASF_Monospaced = (0x01&lt;&lt;2), <br/> ASF_RightToLeft = (0x01&lt;&lt;3), /* direction of the text flow */ <br/> ASF_HasKerning = (0x01&lt;&lt;4) }ASFontType; <br/>
</p>
<p> <br/> libAfterImage/ASGlyph</p>  <h2>DESCRIPTION</h2><p>Stores glyph's image, as well as width, height and other characteristics of the glyph. <br/>
</p>
 <h2>SOURCE</h2><p> <br/> typedef struct ASGlyph { <br/> CARD8 *pixmap ; /* glyph's RLE encoded pixmap */ <br/> short width, height ; /* meaningful width and height <br/> * of the glyphs pixmap */ <br/> short lead, step ; /* distance pen position to glyph <br/> * beginning and to the next glyph */ <br/> /* in XRender it should be used as so: <br/> * x = -lead, xOff = step <br/> */ <br/> short ascend, descend ; /* distance of the top of the <br/> * glyph from the baseline */ <br/> /* in XRender it should be used as so: <br/> * y = -ascend, yOff = 0 <br/> */ <br/> unsigned int font_gid ; /* index of the glyph inside the font( TTF only ) */ <br/> long xrender_gid ; /* Used only with XRender - gid of the glyph in GlyphSet */ }ASGlyph; <br/>
</p>
<p> <br/> libAfterImage/ASGlyphRange</p>  <h2>DESCRIPTION</h2><p>Organizes glyphs that belongs to the continuos range of char codes. ASGlyphRange structures could be tied together to cover entire codeset supported by the font. <br/>
</p>
 <h2>SOURCE</h2><p> <br/> typedef struct ASGlyphRange { <br/> unsigned long min_char, max_char; /* Code range. <br/> * for some locales that would <br/> * be sufficient to simply set <br/> * range of characteres <br/> * supported by font */ <br/> ASGlyph *glyphs; /* array of glyphs belonging to <br/> * that code range */ <br/> struct ASGlyphRange *below, *above; }ASGlyphRange; <br/>
</p>
<p> <br/> libAfterImage/ASFont</p>  <h2>DESCRIPTION</h2><p>Structure to contain all the font characteristics, as well as set of glyph images. Such structure has to be created/opened prior to being able to draw characters with any font. <br/>
</p>
 <h2>SOURCE</h2><p> <br/> typedef struct ASFont { <br/> unsigned long magic ; <br/> int ref_count ;</p>
<p> <br/> struct ASFontManager *fontman; /* our owner */ <br/> char *name;</p>
<p> <br/> ASFontType type ; <br/> ASFlagType flags ;</p>
<p> <br/> ASGlyphRange *codemap; /* linked list of glyphsets, each <br/> * representing continuos range of <br/> * available codes - used for ASCII <br/> * codes */ <br/> ASHashTable *locale_glyphs; /* hash of locale specific glyphs */</p>
<p> <br/> ASGlyph default_glyph; /* valid glyph to be drawn when <br/> * code is not valid */</p>
<p> <br/> int max_height; /* maximiu height of the character <br/> * glyph */ <br/> int max_ascend, /* maximum distance from the baseline <br/> * to the top of the character glyph */ <br/> max_descend; /* need both descend and ascend to be <br/> able to dynamically recalculate font <br/> height while adding new characters */ <br/> int space_size; /* fixed width value to be used when <br/> * rendering spaces and tabs */ <br/> int spacing_x, spacing_y; <br/> /* If these are set to anything above 0 then all the glyphs has to be <br/> * padded ( if its smaller then the cell ) or scaled down <br/> * ( if its bigger then the cell ) <br/> */ <br/> int cell_width, cell_height ;</p>
<p>#ifdef HAVE_FREETYPE <br/> FT_Face ft_face; /* free type font handle */ #else <br/> CARD32 *pad; #endif</p>
<p> <br/> unsigned long xrender_glyphset ; /* GlyphSet is the actuall datatype, <br/> * but for easier compilation - <br/> * we use generic which is the same */ }ASFont; <br/>
</p>
<p> <br/> libAfterImage/ASFontManager</p>  <h2>DESCRIPTION</h2><p>Global data identifying connection to external libraries, as well as fonts location paths. This structure has to be created/initialized prior to any font being loaded. It also holds list of fonts that are currently open, allowing for easy access to fonts. When ASFontManagaer object is destroyd it automagically closes all the open fonts. <br/>
</p>
 <h2>SOURCE</h2><p> <br/> typedef struct ASFontManager { <br/> Display *dpy; <br/> char *font_path ;</p>
<p> <br/> ASHashTable *fonts_hash ;</p>
<p> <br/> size_t unicode_used; <br/> CARD32 *local_unicode; /* list of unicodes from current locale <br/> * - we use it to limit number of glyphs <br/> * we load */ <br/> Bool ft_ok ; #ifdef HAVE_FREETYPE <br/> FT_Library ft_library; /* free type library handle */ #else <br/> void *pad ; #endif }ASFontManager; <br/>
</p>
<p> <br/> libAfterImage/ASText3DType</p> <h2>NAMEASText3DType</h2>
<p>- Available types of 3D text to be drawn.</p>
 <h2>SOURCE</h2><p> <br/> typedef enum ASText3DType{ <br/> AST_Plain =0, /* regular 2D text */ <br/> AST_Embossed, <br/> AST_Sunken, <br/> AST_ShadeAbove, <br/> AST_ShadeBelow, <br/> AST_EmbossedThick, <br/> AST_SunkenThick, <br/> AST_OutlineAbove, <br/> AST_OutlineBelow, <br/> AST_OutlineFull, <br/> AST_3DTypes }ASText3DType; <br/>
</p>
<p> <br/> libAfterImage/ASTextAttributes</p> <h2>NAMEASTextAttributes</h2>
<p>- Attributes for text rendering</p>
 <h2>SOURCE</h2><p> <br/> typedef struct ASTextAttributes { #define ASTA_UseTabStops (0x01&lt;&lt;0) <br/> unsigned int version ; <br/> /* structure version, so we can implement future <br/> * extensions without breaking binary apps */ <br/> ASFlagType rendition_flags ; <br/> ASText3DType type; <br/> ASCharType char_type; <br/> unsigned int tab_size ; /* tab size in chars - defaults to 8 */ <br/> unsigned int origin ; /* distance from the left margin <br/> * (in pixels) */ <br/> unsigned int *tab_stops ; /* tab stops in pixels where <br/> * left margin is 0 */ <br/> unsigned int tab_stops_num ;</p>
<p> <br/> ARGB32 fore_color ; /* used with 3D type of Outlined */ <br/> unsigned int width; #define ASTA_VERSION_1 1</p>
<p>#define ASTA_VERSION_INTERNAL ASTA_VERSION_1 }ASTextAttributes; <br/>
</p>
<p> <br/> libAfterImage/asfont/create_font_manager()</p>  <h2>SYNOPSIS</h2>
<pre><code>ASFontManager *create_font_manager( Display *dpy,
const char *font_path,
ASFontManager *reusable_memory );</code></pre><h2>INPUTS</h2>
<dl> 
<dt>dpy</dt> 
<dd>- pointer to valid and opened Display.</dd> 
<dt>font_path</dt> 
<dd>- string, representing colon separated list of directories to search for FreeType fonts.</dd> 
<dt>reusable_memory</dt> 
<dd>- optional preallocated memory for the ASFontMagaer object  </dd>
</dl> <h2>RETURN VALUE</h2><p>Pointer to Initialized ASFontManager object on success. NULL otherwise. <br/>
</p>
 <h2>DESCRIPTION</h2><p>create_font_manager() will create new ASFontManager structure if needed. It wioll then store copy of font_path and supplied pointer to Display in it. At that time Hash table of loaded fonts is initialized, and if needed FreeType library is initialized as well. ASFontManager object returned by this functions has to be open at all times until text drawing is no longer needed. <br/> libAfterImage/asfont/destroy_font_manager()</p>  <h2>SYNOPSIS</h2><p>void destroy_font_manager( ASFontManager *fontman, <br/> Bool reusable ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>fontman</dt> 
<dd>- pointer to valid ASFontManager object to be deallocated.</dd> 
<dt>reusable</dt> 
<dd>- If True, then memory holding object itself will not be freed - only resources will be deallocated. That is useful for structures created on stack.  </dd>
</dl> <h2>DESCRIPTION</h2><p>destroy_font_manager() closes all the fonts open with this ASFontManager. It will also close connection to FreeType library, and deallocate all cached data. If reusable is False - then memory used for object itself will not be freed. <br/> libAfterImage/asfont/open_freetype_font()</p>  <h2>SYNOPSIS</h2><p>ASFont *open_freetype_font( ASFontManager *fontman, <br/> const char *font_string, <br/> int face_no, <br/> int size, Bool verbose); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>fontman</dt> 
<dd>- pointer to previously created ASFontManager. Needed for connection to FreeType library, as well as path to search fonts in.</dd> 
<dt>font_string</dt> 
<dd>- filename of the file containing font's data.</dd> 
<dt>face_no</dt> 
<dd>- number of face within the font file</dd> 
<dt>size</dt> 
<dd>- font size in points. Applicable only to scalable fonts, such as TrueType.</dd> 
<dt>verbose</dt> 
<dd>- if True, extensive error messages will be printed if problems encountered.  </dd>
</dl> <h2>RETURN VALUE</h2><p>pointer to Opened ASFont structure, containing all the glyphs of the font, as well as other relevant info. On failure returns NULL. <br/>
</p>
 <h2>DESCRIPTION</h2><p>open_freetype_font() will attempt to find font file in any of the directories specified in ASFontManager's font_path. If it fails to do so - then it will check if filename has alldigit extensions. It will then try to interpret that extension as a face number, and try and find the file with extension stripped off. If file was found function will atempt to read it using FreeType library. If requested face is not available in the font - face 0 will be used. On success all the font's glyphs will be rendered and cached, and needed font geometry info collected. When FreeType Library is not available that function does nothing. <br/> libAfterImage/asfont/open_X11_font()</p>  <h2>SYNOPSIS</h2><p>ASFont *open_X11_font( ASFontManager *fontman, <br/> const char *font_string); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>fontman</dt> 
<dd>- pointer to previously created ASFontManager. Needed for connection X Server.</dd> 
<dt>font_string</dt> 
<dd>- name of the font as recognized by Xlib.  </dd>
</dl> <h2>RETURN VALUE</h2><p>pointer to Opened ASFont structure, containing all the glyphs of the font, as well as other relevant info. On failure returns NULL. <br/>
</p>
 <h2>DESCRIPTION</h2><p>open_X11_font() attempts to load and query font using Xlib calls. On success it goes thgroughthe codemap of the font and renders all the glyphs available. Glyphs then gets transferred to the client's memory and encoded using RLE compression. At this time smoothing filters are applied on glyph pixmaps, if its size exceeds threshold. <br/>
</p>
 <h2>TODO</h2><p>implement proper XFontSet support, when used with I18N enabled. <br/> libAfterImage/asfont/get_asfont()</p>  <h2>SYNOPSIS</h2><p>ASFont *get_asfont( ASFontManager *fontman, <br/> const char *font_string, <br/> int face_no, int size, <br/> ASFontType type ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>fontman</dt> 
<dd>- pointer to previously created ASFontManager. Needed for connection to FreeType library, path to search fonts in, and X Server connection.</dd> 
<dt>font_string</dt> 
<dd>- font name or filename of the file containing font's data.</dd> 
<dt>face_no</dt> 
<dd>- number of face within the font file</dd> 
<dt>size</dt> 
<dd>- font size in points. Applicable only to scalable fonts, such as TrueType.</dd> 
<dt>type</dt> 
<dd>- specifies the type of the font, or GuessWho for autodetection.  </dd>
</dl> <h2>RETURN VALUE</h2><p>pointer to Opened ASFont structure, containing all the glyphs of the font, as well as other relevant info. On failure returns NULL. <br/>
</p>
 <h2>DESCRIPTION</h2><p>This function provides unified interface to font loading. It performs search in ASFontManager's list to see if this specific font has been loaded already, and if so - returns pointer to relevant structure. Otherwise it tryes to load font as FreeType font first, and then Xlib font, unless exact font type is specifyed. <br/> libAfterImage/asfont/release_font()</p>  <h2>SYNOPSIS</h2><p>void release_font( ASFont *font ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>font</dt> 
<dd>- pointer to the valid ASFont structure containing loaded font.  </dd>
</dl> <h2>RETURN VALUE</h2><p>returns current reference count. -1 means that object has been destroyed. <br/>
</p>
 <h2>DESCRIPTION</h2><p>This function will decrement reference count on loaded font and if reference count will be less then 0 ( meaning that release_font() has been called more times then get_asfont() ) it will close the font, remove it from ASFontManager's list, destroy all the glyphs and generally free everything else used by ASFont. Otherwise font will remain in memory for faster reuse. <br/> libAfterImage/asfont/print_asfont()</p>  <h2>SYNOPSIS</h2><p>void print_asfont( FILE* stream, <br/> ASFont* font); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>stream</dt> 
<dd>- output file pointer</dd> 
<dt>font</dt> 
<dd>- pointer to ASFont structure to print.  </dd>
</dl> <h2>DESCRIPTION</h2><p>prints all the geometry information about font. <br/> libAfterImage/asfont/print_asglyph()</p>  <h2>SYNOPSIS</h2><p>void print_asglyph( FILE* stream, <br/> ASFont* font, unsigned long c); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>stream</dt> 
<dd>- output file pointer</dd> 
<dt>font</dt> 
<dd>- pointer to ASFont structure to print.</dd> 
<dt>c</dt> 
<dd>- character code to print glyph for  </dd>
</dl> <h2>DESCRIPTION</h2><p>prints out contents of the cached glyph for specifyed character code. <br/> libAfterImage/asfont/draw_text()</p> <h2>NAMEdraw_text()</h2>
<p>draw_fancy_text()</p>
<p>get_text_size()</p>
<p>get_fancy_text_size();</p>

 <h2>SYNOPSIS</h2><p>ASImage *draw_text( const char *text, <br/> ASFont *font, ASText3DType type, <br/> int compression ); ASImage *draw_fancy_text( const void *text, <br/> struct ASFont *font, ASTextAttributes *attr, <br/> int compression, <br/> int length ); Bool get_text_size( const char *text, <br/> ASFont *font, ASText3DType type, <br/> unsigned int *width, unsigned int *height ); Bool get_fancy_text_size( const void *text, <br/> struct ASFont *font, ASTextAttributes *attr, <br/> unsigned int *width, unsigned int *height, <br/> int length, <br/> int *x_positions ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>text</dt> 
<dd>- actuall text to render</dd> 
<dt>font</dt> 
<dd>- pointer to ASFont to render text with</dd> 
<dt>type</dt> 
<dd>- one of the few available types of 3D text.</dd> 
<dt>compression</dt> 
<dd>- compression level to attempt on resulting ASImage.</dd> 
<dt>width</dt> 
<dd>- pointer to value to be set to text width.</dd> 
<dt>height</dt> 
<dd>- pointer to value to be set to text height.  </dd>
</dl> <h2>RETURN VALUE</h2><p>Pointer to new ASImage containing rendered text on success. NULL on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>draw_text() creates new ASImage of the size big enough to contain entire text. It then renders the text using supplied font as an alpha channel of ASImage. get_text_size() can be used to determine the size of the text about to be drawn, so that appropriate drawable can be prepared. <br/> libAfterImage/asfont/get_asfont_glyph_spacing()</p>  <h2>SYNOPSIS</h2><p>Bool get_asfont_glyph_spacing( ASFont* font, int *x, int *y ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>font</dt> 
<dd>- Loaded ASFont structure.</dd> 
<dt>x</dt> 
<dd>- pointer to the variable to receive horizontal spacing value.</dd> 
<dt>y</dt> 
<dd>- pointer to the variable to receive vertical spacing value.  </dd>
</dl> <h2>RETURN VALUE</h2><p>True if meaningful information has been returned. <br/>
</p>
 <h2>DESCRIPTION</h2><p>Returns inter-glyph spacing of specified font. <br/> libAfterImage/asfont/set_asfont_glyph_spacing()</p>  <h2>SYNOPSIS</h2><p>Bool set_asfont_glyph_spacing( ASFont* font, int x, int y ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>font</dt> 
<dd>- Loaded ASFont structure.</dd> 
<dt>x</dt> 
<dd>- new horizontal spacing value.</dd> 
<dt>y</dt> 
<dd>- new vertical spacing value.  </dd>
</dl> <h2>RETURN VALUE</h2><p>TRue on success. <br/>
</p>
 <h2>DESCRIPTION</h2><p>Changes inter-glyph spacing of the specified font. <br/>
</p>
