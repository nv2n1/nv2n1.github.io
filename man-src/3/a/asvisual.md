---
title: "asvisual(3)"
name: "asvisual"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asvisual/"
description: "asvisual – abstraction layer on top of X Visuals, focusing on color handling libAfterImage/asvisual.h"
---

<p><b>asvisual</b> - abstraction layer on top of X Visuals, focusing on color handling libAfterImage/asvisual.h</p> <h2>NAMEasvisual</h2>
<p>- Defines abstraction layer on top of X Visuals, as well as several fundamental color datatypes.</p>
 <h2>SEE ALSO</h2><p>Structures: <br/> ColorPair <br/> ASVisual</p>
<p>Functions : <br/> ASVisual initialization : <br/> query_screen_visual(), setup_truecolor_visual(), <br/> setup_pseudo_visual(), setup_as_colormap(),create_asvisual(), <br/> destroy_asvisual()</p>
<p> <br/> ASVisual encoding/decoding : <br/> visual2visual_prop(), visual_prop2visual()</p>
<p> <br/> ASVisual convenience functions : <br/> create_visual_window(), create_visual_pixmap(), <br/> create_visual_ximage()</p>
<p>Other libAfterImage modules : <br/> ascmap.h asfont.h asimage.h asvisual.h blender.h export.h <br/> import.h transform.h ximage.h <br/>
</p>
 <h2>AUTHOR</h2><p>Sasha Vasko &lt;sasha at aftercode dot net&gt; <br/> libAfterImage/alpha</p> <h2>FUNCTION</h2><p>Alpha channel adds visibility parameter to color value. Alpha channel's value of 0xFF signifies complete visibility, while 0 makes pixel completely transparent. <br/>
</p>
 <h2>SOURCE</h2><p> <br/> #define ALPHA_TRANSPARENT 0x00 #define ALPHA_SEMI_TRANSPARENT 0x7F #define ALPHA_SOLID 0xFF <br/>
</p>
<p> <br/> libAfterImage/ARGB32</p> <h2>NAMEARGB32</h2>
<p>- main color datatype</p>
 <h2>FUNCTION</h2><p>ARGB32 is fundamental datatype that hold 32bit value corresponding to pixels color and transparency value (alpha channel) in ARGB colorspace. It is encoded as follows : Lowermost 8 bits - Blue channel bits 8 to 15 - Green channel bits 16 to 23 - Red channel bits 24 to 31 - Alpha channel <br/>
</p>
 <h2>EXAMPLE</h2><p>ASTile.1 <br/>
</p>
 <h2>SOURCE</h2><p> <br/> typedef CARD32 ARGB32; #define ARGB32_White 0xFFFFFFFF #define ARGB32_Black 0xFF000000 /* default background color is #FF000000 : */ #define ARGB32_DEFAULT_BACK_COLOR ARGB32_Black</p>
<p>#define ARGB32_ALPHA_CHAN 3 #define ARGB32_RED_CHAN 2 #define ARGB32_GREEN_CHAN 1 #define ARGB32_BLUE_CHAN 0 #define ARGB32_CHANNELS 4</p>
<p>#define MAKE_ARGB32(a,r,g,b) ((( (CARD32)a) &lt;&lt;24)| \ <br/> ((((CARD32)r)&amp;0x00FF)&lt;&lt;16)| \ <br/> ((((CARD32)g)&amp;0x00FF)&lt;&lt;8 )| \ <br/> (( (CARD32)b)&amp;0x00FF))</p>
<p>#define MAKE_ARGB32_GREY8(a,l) (((a)&lt;&lt;24)|(((l)&amp;0x00FF)&lt;&lt;16)| \ <br/> (((l)&amp;0x00FF)&lt;&lt;8)|((l)&amp;0x00FF)) #define ARGB32_ALPHA8(c) (((c)&gt;&gt;24)&amp;0x00FF) #define ARGB32_RED8(c) (((c)&gt;&gt;16)&amp;0x00FF) #define ARGB32_GREEN8(c) (((c)&gt;&gt;8 )&amp;0x00FF) #define ARGB32_BLUE8(c) ( (c) &amp;0x00FF) #define ARGB32_CHAN8(c,i) (((c)&gt;&gt;((i)&lt;&lt;3))&amp;0x00FF) #define MAKE_ARGB32_CHAN8(v,i) (((v)&amp;0x0000FF)&lt;&lt;((i)&lt;&lt;3))</p>
<p>#ifdef __GNUC__ #define ARGB32_ALPHA16(c) ({ CARD32 __c = ARGB32_ALPHA8(c); __c | (__c&lt;&lt;8);}) #define ARGB32_RED16(c) ({ CARD32 __c = ARGB32_RED8(c); __c | (__c&lt;&lt;8);}) #define ARGB32_GREEN16(c) ({ CARD32 __c = ARGB32_GREEN8(c); __c | (__c&lt;&lt;8);}) #define ARGB32_BLUE16(c) ({ CARD32 __c = ARGB32_BLUE8(c); __c | (__c&lt;&lt;8);}) #define ARGB32_CHAN16(c,i) ({ CARD32 __c = ARGB32_CHAN8(c,i); __c | (__c&lt;&lt;8);}) #else #define ARGB32_ALPHA16(c) ((((c)&gt;&gt;16)&amp;0x00FF00)|(((c)&gt;&gt;24)&amp;0x0000FF)) #define ARGB32_RED16(c) ((((c)&gt;&gt;8 )&amp;0x00FF00)|(((c)&gt;&gt;16)&amp;0x0000FF)) #define ARGB32_GREEN16(c) (( (c) &amp;0x00FF00)|(((c)&gt;&gt;8 )&amp;0x0000FF)) #define ARGB32_BLUE16(c) ((((c)&lt;&lt;8) &amp;0x00FF00)|(((c) )&amp;0x0000FF)) #define ARGB32_CHAN16(c,i) ((ARGB32_CHAN8(c,i)&lt;&lt;8)|ARGB32_CHAN8(c,i)) #endif</p>
<p>#define MAKE_ARGB32_CHAN16(v,i) ((((v)&amp;0x00FF00)&gt;&gt;8)&lt;&lt;((i)&lt;&lt;3)) <br/>
</p>
<p> <br/> libAfterImage/ARGB32_manhattan_distance()</p> <h2>NAMEARGB32_manhattan_distance()</h2>
<p>- This function can be used to evaluate closeness of two colors.</p>
 <h2>SYNOPSIS</h2>
<pre><code>long ARGB32_manhattan_distance (long a, long b);</code></pre><h2>INPUTS</h2>
<dl> 
<dt>a,</dt> 
<dd>b - ARGB32 color values to calculate Manhattan distance in between  </dd>
</dl> <h2>RETURN VALUE</h2><p>returns calculated Manhattan distance. <br/> libAfterImage/ColorPart</p> <h2>NAMEIC_RED</h2>
<p>- red channel IC_GREEN - green channel IC_BLUE - blue channel IC_ALPHA - alpha channel IC_NUM_CHANNELS - number of supported channels</p>
 <h2>FUNCTION</h2><p>Ids of the channels. These are basically synonyms to related ARGB32 channel numbers <br/>
</p>
 <h2>SOURCE</h2><p> <br/> typedef enum { <br/> IC_BLUE = ARGB32_BLUE_CHAN , <br/> IC_GREEN = ARGB32_GREEN_CHAN, <br/> IC_RED = ARGB32_RED_CHAN , <br/> IC_ALPHA = ARGB32_ALPHA_CHAN, <br/> IC_NUM_CHANNELS = ARGB32_CHANNELS } ColorPart; <br/>
</p>
<p> <br/> libAfterImage/ColorPair</p> <h2>NAMEColorPair</h2>
<p>- convenient structure to hold pair of colors.</p>
 <h2>SOURCE</h2><p> <br/> typedef struct ColorPair { <br/> ARGB32 fore; <br/> ARGB32 back; }ColorPair; <br/>
</p>
<p> <br/> libAfterImage/ASVisual</p> <h2>NAMEASVisual</h2>
<p>- an abstraction layer on top of X Server Visual.</p>
 <h2>DESCRIPTION</h2><p>This structure has been introduced in order to compensate for the fact that X may have so many different types of Visuals. It provides shortcuts to most Visual data, compensated for differences in Visuals. For PseudoColor visual it also contains preallocated set of colors. This colormap allows us to write XImages very fast and without exhausting available X colors. This colormap consist of 8, 64, or 4096 colors and constitutes fraction of colors available in particular colordepth. This colors are allocated to be evenly spread around RGB spectrum. Thus when converting from internal presentation - all we need to do is to discard unused bits, and use rest of them bits as an index in our colormap. Opposite conversion is much trickier and we engage into nasty business of having hash table mapping pixel values into colors, or straight table doing same in lower colordepths. Idea is that we do all internal processing in 32bit colordepth, and ASVisual provides us with means to convert it to actual X display format. Respectively ASVisual has methods to write out XImage lines and read XImage lines. ASVisual creation is a tricky process. Basically first we have to go through the list of available Visuals and choose the best suitable. Then based on the type of this Visual we have to setup our data members and method hooks. Several functions provided for that : <br/> query_screen_visual() - will lookup best suitable visual <br/> setup_truecolor_visual() - will setup hooks if visual is TrueColor <br/> setup_pseudo_visual() - will setup hooks and data if Visual is <br/> PseudoColor. <br/> setup_as_colormap() - will preallocate colors for PseudoColor. Alternative to the above is : <br/> create_asvisual() - it encapsulates all of the above <br/> functionality, and returns completely set <br/> up ASVisual object. Since Visual selected for ASVisual may differ from default ( we choose the best suitable ), all the window creation function must provide colormap and some other parameters, like border color for example. Thus we created some convenience functions. These should be used instead of standard Xlib calls : <br/> create_visual_window() - to create window <br/> create_visual_pixmap() - to create pixmap <br/> create_visual_ximage() - to create XImage ASVisual could be dealolocated and its resources freed with : <br/> destroy_asvisual() <br/>
</p>
 <h2>EXAMPLE</h2><p>asview.c: ASView <br/>
</p>
 <h2>SOURCE</h2><p> <br/> typedef struct ASVisual { <br/> Display *dpy;</p>
<p> <br/> /* This envvar will be used to determine what X Visual <br/> * (in hex) to use. If unset then best possible will <br/> * be selected automagically : */ #define ASVISUAL_ID_ENVVAR &quot;AFTERIMAGE_VISUAL_ID&quot;</p>
<p> <br/> XVisualInfo visual_info; <br/> /* this things are calculated based on Visual : */ <br/> unsigned long rshift, gshift, bshift; <br/> unsigned long rbits, gbits, bbits; <br/> unsigned long true_depth; /* could be 15 when X reports 16 */ <br/> Bool BGR_mode; <br/> Bool msb_first; <br/> /* we must have colormap so that we can safely create windows <br/> * with different visuals even if we are in TrueColor mode : */ <br/> Colormap colormap; <br/> Bool own_colormap; /* tells us to free colormap when we <br/> * done */ <br/> unsigned long black_pixel, white_pixel; <br/> /* for PseudoColor mode we need some more stuff : */ <br/> enum { <br/> ACM_None = 0, <br/> ACM_3BPP, <br/> ACM_6BPP, <br/> ACM_12BPP <br/> } as_colormap_type ; /* there can only be 64 or 4096 entries <br/> * so far ( 6 or 12 bpp) */ <br/> unsigned long *as_colormap; /* array of preallocated colors for <br/> * PseudoColor mode */ <br/> union /* reverse color lookup tables : */ <br/> { <br/> ARGB32 *xref; <br/> struct ASHashTable *hash; <br/> }as_colormap_reverse ;</p>
<p> <br/> /* different useful callbacks : */ <br/> CARD32 (*color2pixel_func) ( struct ASVisual *asv, <br/> CARD32 encoded_color, <br/> unsigned long *pixel); <br/> void (*pixel2color_func) ( struct ASVisual *asv, <br/> unsigned long pixel, <br/> CARD32 *red, CARD32 *green, <br/> CARD32 *blue); <br/> void (*ximage2scanline_func)( struct ASVisual *asv, <br/> XImage *xim, <br/> struct ASScanline *sl, int y, <br/> unsigned char *xim_data ); <br/> void (*scanline2ximage_func)( struct ASVisual *asv, <br/> XImage *xim, <br/> struct ASScanline *sl, int y, <br/> unsigned char *xim_data );</p>
<p>#define ASGLX_Unavailable 0 #define ASGLX_Available (0x01&lt;&lt;0) #define ASGLX_DoubleBuffer (0x01&lt;&lt;1) #define ASGLX_RGBA (0x01&lt;&lt;2) #define ASGLX_UseForImageTx (0x01&lt;&lt;3) <br/> ASFlagType glx_support ; /* one of the above flags */</p>
<p> <br/> void *glx_scratch_gc_indirect ; /* (GLXContext) */ <br/> void *glx_scratch_gc_direct ; /* (GLXContext) */</p>
<p> <br/> Window scratch_window;</p>
<p>#ifndef X_DISPLAY_MISSING #define ARGB2PIXEL(asv,argb,pixel) \ <br/> (asv)-&gt;color2pixel_func((asv),(argb),(pixel)) #define GET_SCANLINE(asv,xim,sl,y,xim_data) \ <br/> (asv)-&gt;ximage2scanline_func((asv),(xim),(sl),(y),(xim_data)) #define PUT_SCANLINE(asv,xim,sl,y,xim_data) \ <br/> (asv)-&gt;scanline2ximage_func((asv),(xim),(sl),(y),(xim_data)) #else #define ARGB2PIXEL(asv,argb,pixel) \ <br/> do{ break; }while(0) #define GET_SCANLINE(asv,xim,sl,y,xim_data) \ <br/> do{ break; }while(0) #define PUT_SCANLINE(asv,xim,sl,y,xim_data) \ <br/> do{ break; }while(0) #endif }ASVisual; <br/>
</p>
<p> <br/> libAfterImage/query_screen_visual()</p> <h2>NAMEquery_screen_visual_id()</h2>
<p>query_screen_visual()</p>

 <h2>SYNOPSIS</h2><p>Bool query_screen_visual_id( ASVisual *asv, Display *dpy, int screen, <br/> Window root, int default_depth, <br/> VisualID visual_id, Colormap cmap ); Bool query_screen_visual( ASVisual *asv, Display *dpy, int screen, <br/> Window root, int default_depth ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- preallocated ASVisual structure.</dd> 
<dt>dpy</dt> 
<dd>- valid pointer to opened X display.</dd> 
<dt>screen</dt> 
<dd>- screen number on which to query visuals.</dd> 
<dt>root</dt> 
<dd>- root window on that screen.</dd> 
<dt>default_depth-</dt> 
<dd>default colordepth of the screen.</dd> 
<dt>visual_id</dt> 
<dd>- optional ID of preferred Visual.</dd> 
<dt>cmap</dt> 
<dd>- optional colormap to be used.  </dd>
</dl> <h2>RETURN VALUE</h2><p>True on success, False on failure ASVisual structure pointed by asv will have the following data members set on success : dpy, visual_info, colormap, own_colormap, black_pixel, white_pixel. <br/>
</p>
 <h2>DESCRIPTION</h2><p>query_screen_visual_id() will go though prioritized list of possible Visuals and attempt to match those to what is available on the specified screen. If all items from list fail, then it goes about querying default visual. query_screen_visual is identical to query_screen_visual_id with visual_id and cmap set to 0. Once X Visual has been identified, we create X colormap and allocate white and black pixels from it. <br/> libAfterImage/setup_truecolor_visual()</p>  <h2>SYNOPSIS</h2><p>Bool setup_truecolor_visual( ASVisual *asv ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- preallocated ASVisual structure.  </dd>
</dl> <h2>RETURN VALUE</h2><p>True on success, False if visual is not TrueColor. <br/>
</p>
 <h2>DESCRIPTION</h2><p>setup_truecolor_visual() checks if Visual is indeed TrueColor and if so it goes about querying color masks, deducing real XImage colordepth, and whether we work in BGR mode. It then goes about setting up correct hooks to X IO functions. <br/> libAfterImage/setup_pseudo_visual()</p>  <h2>SYNOPSIS</h2><p>void setup_pseudo_visual( ASVisual *asv ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- preallocated ASVisual structure.  </dd>
</dl> <h2>DESCRIPTION</h2><p>setup_pseudo_visual() assumes that Visual is PseudoColor. It then tries to decide as to how many colors preallocate, and goes about setting up correct X IO hooks and possibly initialization of reverse colormap in case ASVisual already has colormap preallocated. <br/> libAfterImage/setup_as_colormap()</p>  <h2>SYNOPSIS</h2><p>void setup_as_colormap( ASVisual *asv ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- preallocated ASVisual structure.  </dd>
</dl> <h2>DESCRIPTION</h2><p>That has to be called in order to pre-allocate sufficient number of colors. It uses colormap size identification supplied in ASVisual structure. If colors where preallocated successfully - it will also create reverse lookup colormap. <br/> libAfterImage/create_asvisual_for_id()</p>  <h2>SYNOPSIS</h2><p>ASVisual *create_asvisual_for_id( Display *dpy, int screen, <br/> int default_depth, <br/> VisualID visual_id, Colormap cmap, <br/> ASVisual *reusable_memory ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>dpy</dt> 
<dd>- valid pointer to opened X display.</dd> 
<dt>screen</dt> 
<dd>- screen number on which to query visuals.</dd> 
<dt>root</dt> 
<dd>- root window on that screen.</dd> 
<dt>default_depth-</dt> 
<dd>default colordepth of the screen.</dd> 
<dt>visual_id</dt> 
<dd>- ID of X visual to use.</dd> 
<dt>cmap</dt> 
<dd>- optional ID of the colormap to be used.</dd> 
<dt>reusable_memory</dt> 
<dd>- pointer to preallocated ASVisual structure.  </dd>
</dl> <h2>RETURN VALUE</h2><p>Pointer to ASVisual structure initialized with enough information to be able to deal with current X Visual. <br/>
</p>
 <h2>DESCRIPTION</h2><p>This function calls all the needed functions in order to setup new ASVisual structure for the specified screen and visual. If reusable_memory is not null - it will not allocate new ASVisual structure, but instead will use supplied one. Useful for allocating ASVisual on stack. This particular function will not do any autodetection and will use Visual ID supplied. That is useful when libAfterImage is used with an app that has its own approach to Visual handling, and since Visuals on all Windows, Pixmaps and colormaps must match, there is a need to synchronise visuals used by an app and libAfterImage. <br/> libAfterImage/create_asvisual()</p>  <h2>SYNOPSIS</h2><p>ASVisual *create_asvisual( Display *dpy, int screen, <br/> int default_depth, <br/> ASVisual *reusable_memory ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>dpy</dt> 
<dd>- valid pointer to opened X display.</dd> 
<dt>screen</dt> 
<dd>- screen number on which to query visuals.</dd> 
<dt>root</dt> 
<dd>- root window on that screen.</dd> 
<dt>default_depth-</dt> 
<dd>default colordepth of the screen.</dd> 
<dt>reusable_memory</dt> 
<dd>- pointer to preallocated ASVisual structure.  </dd>
</dl> <h2>RETURN VALUE</h2><p>Pointer to ASVisual structure initialized with enough information to be able to deal with current X Visual. <br/>
</p>
 <h2>DESCRIPTION</h2><p>This function calls all the needed functions in order to setup new ASVisual structure for the specified screen. If reusable_memory is not null - it will not allocate new ASVisual structure, but instead will use supplied one. Useful for allocating ASVisual on stack. It is different from create_asvisualfor_id() in that it will attempt to autodetect best possible visual for the screen. For example on some SUN Solaris X servers there will be both 8bpp pseudocolor and 24bpp truecolor, and default will be 8bpp. In this scenario libAfterImage will detect and use 24bpp true color visual, thus producing much better results. <br/> libAfterImage/destroy_asvisual()</p>  <h2>SYNOPSIS</h2><p>void destroy_asvisual( ASVisual *asv, Bool reusable ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- valid ASVisual structure.</dd> 
<dt>reusable</dt> 
<dd>- if True it will cause function to not free object itself.  </dd>
</dl> <h2>DESCRIPTION</h2><p>Cleanup function. Frees all the memory and deallocates all the resources. If reusable is False it will also free the object, pointed to by asv. <br/>
</p>
 <h2>EXAMPLE</h2><p>asview.c: ASView.2 <br/> libAfterImage/visual2visual_prop()</p>  <h2>SYNOPSIS</h2><p>Bool visual2visual_prop( ASVisual *asv, size_t *size, <br/> unsigned long *version, unsigned long **data ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- valid ASVisual structure.  </dd>
</dl> <h2>RETURN VALUE</h2><p>size - size of the encoded memory block. version - version of the encoding data - actual encoded memory block True on success, False on failure <br/>
</p>
 <h2>DESCRIPTION</h2><p>This function will encode ASVisual structure into memory block of 32 bit values, suitable for storing in X property. <br/> libAfterImage/visual_prop2visual()</p>  <h2>SYNOPSIS</h2><p>Bool visual_prop2visual( ASVisual *asv, Display *dpy, int screen, <br/> size_t size, <br/> unsigned long version, unsigned long *data ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- valid ASVisual structure.</dd> 
<dt>dpy</dt> 
<dd>- valid pointer to open X display.</dd> 
<dt>screen</dt> 
<dd>- screen number.</dd> 
<dt>size</dt> 
<dd>- encoded memory block's size.</dd> 
<dt>version</dt> 
<dd>- version of encoding.</dd> 
<dt>data</dt> 
<dd>- actual encoded memory block.  </dd>
</dl> <h2>RETURN VALUE</h2><p>True on success, False on failure <br/>
</p>
 <h2>DESCRIPTION</h2><p>visual_prop2visual() will read ASVisual data from the memory block encoded by visual2visual_prop(). It could be used to read data from X property and convert it into usable information - such as colormap, visual info, etc. Note: setup_truecolor_visual() or setup_pseudo_visual() has to be invoked in order to complete ASVisual setup. <br/> libAfterImage/create_visual_window()</p>  <h2>SYNOPSIS</h2><p>Window create_visual_window( ASVisual *asv, Window parent, <br/> int x, int y, <br/> unsigned int width, unsigned int height, <br/> unsigned int border_width, <br/> unsigned int wclass, <br/> unsigned long mask, <br/> XSetWindowAttributes *attributes ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to the valid ASVisual structure.</dd> 
<dt>parent</dt> 
<dd>- Window ID of the parent the window.</dd> 
<dt>x,</dt> 
<dd>y - initial position of the new window.</dd> 
<dt>width,</dt> 
<dd>height - initial size of the new window.</dd> 
<dt>border_width</dt> 
<dd>- initial border width of the new window.</dd> 
<dt>wclass</dt> 
<dd>- Window class - InputOnly or InputOutput.</dd> 
<dt>mask</dt> 
<dd>- defines what attributes are set.</dd> 
<dt>attributes</dt> 
<dd>- different window attributes.  </dd>
</dl> <h2>RETURN VALUE</h2><p>ID of the newly created window on success. None on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>create_visual_window() will do sanity checks on passed parameters, it will then add mandatory attributes if needed, and attempt to create window for the specified ASVisual. <br/> libAfterImage/create_visual_gc()</p>  <h2>SYNOPSIS</h2><p>GC create_visual_gc( ASVisual *asv, Window root, <br/> unsigned long mask, XGCValues *gcvalues ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to the valid ASVisual structure.</dd> 
<dt>root</dt> 
<dd>- Window ID of the root window of destination screen</dd> 
<dt>mask,</dt> 
<dd>gcvalues - values for creation of new GC - see XCreateGC() for details.  </dd>
</dl> <h2>RETURN VALUE</h2><p>New GC created for regular window on success. NULL on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>create_visual_gc() will create temporary window for the ASVisual specific depth and Visual and it will then create GC for such window. Obtained GC should be good to be used for manipulation of windows and Pixmaps created for the same ASVisual. <br/> libAfterImage/create_visual_pixmap()</p>  <h2>SYNOPSIS</h2><p>Pixmap create_visual_pixmap( ASVisual *asv, Window root, <br/> unsigned int width, unsigned int height, <br/> unsigned int depth ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to the valid ASVisual structure.</dd> 
<dt>root</dt> 
<dd>- Window ID of the root window of destination screen</dd> 
<dt>width,</dt> 
<dd>height - size of the pixmap to create.</dd> 
<dt>depth</dt> 
<dd>- depth of the pixmap to create. If 0 asv-&gt;true_depth will be used.  </dd>
</dl> <h2>RETURN VALUE</h2><p>ID of the newly created pixmap on success. None on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>create_visual_pixmap() will perform sanity checks on passed parameters, and attempt to create pixmap for the specified ASVisual, root and depth. <br/> libAfterImage/create_visual_ximage()</p>  <h2>SYNOPSIS</h2><p>XImage* create_visual_ximage( ASVisual *asv, <br/> unsigned int width, unsigned int height, <br/> unsigned int depth ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to the valid ASVisual structure.</dd> 
<dt>width,</dt> 
<dd>height - size of the XImage to create.</dd> 
<dt>depth</dt> 
<dd>- depth of the XImage to create. If 0 asv-&gt;true_depth will be used.  </dd>
</dl> <h2>RETURN VALUE</h2><p>pointer to newly created XImage on success. NULL on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>create_visual_ximage() will perform sanity checks on passed parameters, and it will attempt to create XImage of sufficient size, and specified colordepth. It will also setup hooks for XImage deallocation to be handled by custom function. <br/>
</p>
