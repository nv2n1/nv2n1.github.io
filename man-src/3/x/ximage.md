---
title: "ximage(3)"
name: "ximage"
section: "3"
letter: "x"
url: "/docs/linux/man/3-ximage/"
description: "ximage – functionality for displaying ASImages on X display libAfterImage/ximage.h"
---

<p><b>ximage</b> - functionality for displaying ASImages on X display libAfterImage/ximage.h</p> <h2>NAMEximage</h2>
<p>- Defines conversion to and from XImages and Pixmaps.</p>
 <h2>DESCRIPTION</h2><p>ximage2asimage() - convert XImage structure into ASImage pixmap2asimage() - convert X11 pixmap into ASImage asimage2ximage() - convert ASImage into XImage asimage2mask_ximage() - convert alpha channel of ASImage into XImage asimage2pixmap() - convert ASImage into Pixmap ( possibly using <br/> precreated XImage ) asimage2mask() - convert alpha channel of ASImage into 1 bit <br/> mask Pixmap. <br/>
</p>
 <h2>SEE ALSO</h2><p>Other libAfterImage modules : <br/> ascmap.h asfont.h asimage.h asvisual.h blender.h export.h <br/> import.h transform.h ximage.h <br/>
</p>
 <h2>AUTHOR</h2><p>Sasha Vasko &lt;sasha at aftercode dot net&gt; <br/> libAfterImage/picture_ximage2asimage()</p>  <h2>SYNOPSIS</h2>
<pre><code>ASImage *picture_ximage2asimage ( struct ASVisual *asv,
XImage * xim, XImage *alpha_xim,
unsigned int compression );</code></pre><h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to valid ASVisual structure</dd> 
<dt>xim</dt> 
<dd>- source XImage</dd> 
<dt>alpha_xim</dt> 
<dd>- source XImage for Alpha channel</dd> 
<dt>compression</dt> 
<dd>- degree of compression of resulting ASImage.  </dd>
</dl> <h2>RETURN VALUE</h2><p>pointer to newly allocated ASImage, containing encoded data, on success. NULL on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>picture_ximage2asimage will attempt to create new ASImage with the same dimensions as supplied XImage. If both XImages are supplied - they must have same dimensions. XImage will be decoded based on supplied ASVisual, and resulting scanlines will be encoded into ASImage. <br/> libAfterImage/ximage2asimage()</p> <h2>NAMEximage2asimage()</h2>
<p>- same as picture_ximage2asimage with alpha_ximage set to NULL. Supplied for compatibility with older versions and for convenience.</p>
 <h2>SYNOPSIS</h2><p>ASImage *ximage2asimage ( struct ASVisual *asv, XImage * xim, <br/> unsigned int compression ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to valid ASVisual structure</dd> 
<dt>xim</dt> 
<dd>- source XImage</dd> 
<dt>compression</dt> 
<dd>- degree of compression of resulting ASImage.  </dd>
</dl> <h2>RETURN VALUE</h2><p>pointer to newly allocated ASImage, containing encoded data, on success. NULL on failure. <br/>
</p>
   <h2>SYNOPSIS</h2><p>ASImage *pixmap2ximage( ASVisual *asv, Pixmap p, int x, int y, <br/> unsigned int width, unsigned int height, <br/> unsigned long plane_mask, <br/> unsigned int compression); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to valid ASVisual structure</dd> 
<dt>p</dt> 
<dd>- source Pixmap</dd> 
<dt>x,</dt> 
<dd>y,</dd> 
<dt>width,</dt> 
<dd>height- rectangle on Pixmap to be encoded into ASImage.</dd> 
<dt>plane_mask</dt> 
<dd>- limits color planes to be copied from Pixmap.</dd> 
<dt>keep_cache</dt> 
<dd>- indicates if we should keep XImage, used to copy image data from the X server, and attached it to ximage member of resulting ASImage.</dd> 
<dt>compression</dt> 
<dd>- degree of compression of resulting ASImage.  </dd>
</dl> <h2>RETURN VALUE</h2><p>pointer to newly allocated ASImage, containing data in XImage format, on success. NULL on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>pixmap2ximage will obtain XImage of the requested area of the X Pixmap, and it will attach it to newly created ASImage using alt.ximage member. After that newly created ASImage could be used in any transformations. <br/> libAfterImage/pixmap2asimage()</p>  <h2>SYNOPSIS</h2><p>ASImage *pixmap2asimage ( struct ASVisual *asv, Pixmap p, <br/> int x, int y, <br/> unsigned int width, <br/> unsigned int height, <br/> unsigned long plane_mask, <br/> Bool keep_cache, <br/> unsigned int compression ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to valid ASVisual structure</dd> 
<dt>p</dt> 
<dd>- source Pixmap</dd> 
<dt>x,</dt> 
<dd>y,</dd> 
<dt>width,</dt> 
<dd>height- rectangle on Pixmap to be encoded into ASImage.</dd> 
<dt>plane_mask</dt> 
<dd>- limits color planes to be copied from Pixmap.</dd> 
<dt>keep_cache</dt> 
<dd>- indicates if we should keep XImage, used to copy image data from the X server, and attached it to ximage member of resulting ASImage.</dd> 
<dt>compression</dt> 
<dd>- degree of compression of resulting ASImage.  </dd>
</dl> <h2>RETURN VALUE</h2><p>pointer to newly allocated ASImage, containing encoded data, on success. NULL on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>same as picture2asimage() with alpha pixmap set to None. Supplied for compatibility and convenience. <br/> libAfterImage/picture2asimage()</p>  <h2>SYNOPSIS</h2><p>ASImage *picture2asimage (struct ASVisual *asv, <br/> Pixmap rgb, Pixmap a, <br/> int x, int y, <br/> unsigned int width, <br/> unsigned int height, <br/> unsigned long plane_mask, <br/> Bool keep_cache, <br/> unsigned int compression ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to valid ASVisual structure</dd> 
<dt>rgb</dt> 
<dd>- source Pixmap for red, green and blue channels</dd> 
<dt>a</dt> 
<dd>- source Pixmap for the alpha channel</dd> 
<dt>x,</dt> 
<dd>y,</dd> 
<dt>width,</dt> 
<dd>height- rectangle on Pixmap to be encoded into ASImage.</dd> 
<dt>plane_mask</dt> 
<dd>- limits color planes to be copied from Pixmap.</dd> 
<dt>keep_cache</dt> 
<dd>- indicates if we should keep XImage, used to copy image data from the X server, and attached it to ximage member of resulting ASImage.</dd> 
<dt>compression</dt> 
<dd>- degree of compression of resulting ASImage.  </dd>
</dl> <h2>RETURN VALUE</h2><p>pointer to newly allocated ASImage, containing encoded data, on success. NULL on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>picture2asimage will obtain XImage of the requested area of the X Pixmap, If alpha channel pixmap is supplied - it will be used to encode ASImage's alpha channel. Alpha channel pixmap must be either 8 or 1 bit deep, and it must have the same dimensions as main Pixmap. <br/> libAfterImage/asimage2ximage()</p>  <h2>SYNOPSIS</h2><p>XImage *asimage2ximage (struct ASVisual *asv, ASImage *im); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to valid ASVisual structure</dd> 
<dt>im</dt> 
<dd>- source ASImage  </dd>
</dl> <h2>RETURN VALUE</h2><p>On success returns newly created and encoded XImage of the same colordepth as the supplied ASVisual. NULL on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>asimage2ximage() creates new XImage of the exact same size as supplied ASImage, and depth of supplied ASVisual. REd, Green and Blue channels of ASImage then gets decoded, and encoded into XImage. Missing scanlines get filled with black color. <br/>
</p>
 <h2>NOTES</h2><p>Returned pointer to XImage will also be stored in im-&gt;alt.ximage, and It will be destroyed when XImage is destroyed, or reused in any subsequent calls to asimage2ximage(). If any other behaviour is desired - make sure you set im-&gt;alt.ximage to NULL, to dissociate XImage object from ASImage. <br/>
</p>
 <h2>SEE ALSO</h2><p>create_visual_ximage() <br/> libAfterImage/asimage2alpha_ximage()</p>  <h2>SYNOPSIS</h2><p>XImage *asimage2alpha_ximage (struct ASVisual *asv, <br/> ASImage *im, Bool bitmap); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to valid ASVisual structure</dd> 
<dt>im</dt> 
<dd>- source ASImage</dd> 
<dt>bitmap</dt> 
<dd>- if True resulting XImage will have depth of 1 bit - traditional X mask; otherwise it will have depth of 8 (useful for XFree86 RENDER extension)  </dd>
</dl> <h2>RETURN VALUE</h2><p>On success returns newly created and encoded XImage of the depth 1 or 8. NULL on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>asimage2alpha_ximage() creates new XImage of the exact same size as supplied ASImage, and depth 1 or 8. Alpha channels of ASImage then gets decoded, and encoded into XImage. In case requested depth is 1 then alpha channel is interpreted like so: 127 or greater is encoded as 1, otherwise as 0. Missing scanlines get filled with 1s as they signify absence of mask. <br/>
</p>
 <h2>NOTES</h2><p>Returned pointer to XImage will also be stored in im-&gt;alt.mask_ximage, and It will be destroyed when XImage is destroyed, or reused in any subsequent calls to asimage2mask_ximage(). If any other behaviour is desired - make sure you set im-&gt;alt.mask_ximage to NULL, to dissociate XImage object from ASImage. <br/> libAfterImage/asimage2mask_ximage()</p> <h2>NAMEasimage2mask_ximage()</h2>
<p>- same as asimage2alpha_ximage(). Supplied for convenience and compatibility with older versions.</p>
 <h2>SYNOPSIS</h2><p>XImage *asimage2mask_ximage (struct ASVisual *asv, ASImage *im); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to valid ASVisual structure</dd> 
<dt>im</dt> 
<dd>- source ASImage  </dd>
</dl> <h2>RETURN VALUE</h2><p>On success returns newly created and encoded XImage of the depth 1. NULL on failure. <br/> libAfterImage/asimage2pixmap()</p>  <h2>SYNOPSIS</h2><p>Bool asimage2drawable( struct ASVisual *asv, Drawable d, ASImage *im, <br/> GC gc, <br/> int src_x, int src_y, int dest_x, int dest_y, <br/> unsigned int width, unsigned int height, <br/> Bool use_cached); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to valid ASVisual structure</dd> 
<dt>d</dt> 
<dd>- destination drawable - Pixmap or Window</dd> 
<dt>im</dt> 
<dd>- source ASImage</dd> 
<dt>gc</dt> 
<dd>- precreated GC to use for XImage transfer. If NULL, asimage2drawable() will use DefaultGC.</dd> 
<dt>src_x</dt> 
<dd>- Specifies the offset in X from the left edge of the image defined by the ASImage structure.</dd> 
<dt>src_y</dt> 
<dd>- Specifies the offset in Y from the top edge of the image defined by the ASImage structure.</dd> 
<dt>dest_x,dest_y-</dt> 
<dd>Specify the x and y coordinates, which are relative to the origin of the drawable and are the coordinates of the subimage.</dd> 
<dt>width,height</dt> 
<dd>- Specify the width and height of the subimage, which define the dimensions of the rectangle.</dd> 
<dt>use_cached</dt> 
<dd>- If True will make asimage2pixmap() to use XImage attached to ASImage, instead of creating new one. Only works if ASImage-&gt;ximage data member is not NULL.  </dd>
</dl> <h2>RETURN VALUE</h2><p>On success returns True. <br/>
</p>
 <h2>DESCRIPTION</h2><p>asimage2drawable() creates will copy portion of ASImage onto the X Drawable. It checks if it needs to encode XImage from ASImage data, and calls asimage2ximage() if yes, it has to. It then supplied gc or DefaultGC of the screen to transfer XImage to the server. Missing scanlines get filled with black color. <br/>
</p>
 <h2>SEE ALSO</h2><p>asimage2ximage() asimage2pixmap() create_visual_pixmap() <br/> libAfterImage/asimage2pixmap()</p>  <h2>SYNOPSIS</h2><p>Pixmap asimage2pixmap ( struct ASVisual *asv, Window root, <br/> ASImage *im, GC gc, Bool use_cached); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to valid ASVisual structure</dd> 
<dt>root</dt> 
<dd>- root window of destination screen</dd> 
<dt>im</dt> 
<dd>- source ASImage</dd> 
<dt>gc</dt> 
<dd>- precreated GC to use for XImage transfer. If NULL, asimage2pixmap() will use DefaultGC.</dd> 
<dt>use_cached</dt> 
<dd>- If True will make asimage2pixmap() to use XImage attached to ASImage, instead of creating new one. Only works if ASImage-&gt;ximage data member is not NULL.  </dd>
</dl> <h2>RETURN VALUE</h2><p>On success returns newly pixmap of the same colordepth as ASVisual. None on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>asimage2pixmap() creates new pixmap of exactly same size as supplied ASImage. It then calls asimage2drawable to copy entire content of the ASImage onto that created pixmap. <br/>
</p>
 <h2>EXAMPLE</h2><p>asview.c: ASView.5 <br/>
</p>
 <h2>SEE ALSO</h2><p>asimage2ximage() asimage2drawable() create_visual_pixmap() <br/> libAfterImage/asimage2mask()</p>  <h2>SYNOPSIS</h2><p>Pixmap asimage2mask ( struct ASVisual *asv, Window root, <br/> ASImage *im, GC gc, Bool use_cached); asv - pointer to valid ASVisual structure root - root window of destination screen im - source ASImage gc - precreated GC for 1 bit deep drawables to use for <br/> XImage transfer. If NULL, asimage2mask() will create one. use_cached - If True will make asimage2mask() to use mask XImage <br/> attached to ASImage, instead of creating new one. Only <br/> works if ASImage-&gt;alt.mask_ximage data member is not NULL. <br/>
</p>
 <h2>RETURN VALUE</h2><p>On success returns newly created pixmap of the colordepth 1. None on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>asimage2mask() creates new pixmap of exactly same size as supplied ASImage. It then calls asimage2mask_ximage(). It then uses supplied gc, or creates new gc, to transfer XImage to the server and put it on Pixmap. Missing scanlines get filled with 1s. <br/>
</p>
 <h2>SEE ALSO</h2><p>asimage2mask_ximage() <br/>
</p>
