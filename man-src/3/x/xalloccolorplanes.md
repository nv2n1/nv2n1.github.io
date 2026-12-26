---
title: "xalloccolorplanes(3)"
name: "xalloccolorplanes"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xalloccolorplanes/"
description: "XAllocColor, XAllocNamedColor, XAllocColorCells, XAllocColorPlanes, XFreeColors – allocate and free colors"
---

<p>XAllocColor, XAllocNamedColor, XAllocColorCells, XAllocColorPlanes, XFreeColors – allocate and free colors</p> <h2>SYNTAX</h2>
<p>Status XAllocColor(Display *<i>display</i>, Colormap <i>colormap</i>, XColor *<i>screen_in_out</i>);</p>
<p>Status XAllocNamedColor(Display *<i>display</i>, Colormap <i>colormap</i>, _Xconst char *<i>color_name</i>, XColor *<i>screen_def_return</i>, XColor *<i>exact_def_return</i>);</p>
<p>Status XAllocColorCells(Display *<i>display</i>, Colormap <i>colormap</i>, Bool <i>contig</i>, unsigned long <i>plane_masks_return</i>[], unsigned int <i>nplanes</i>, unsigned long <i>pixels_return</i>[], unsigned int <i>npixels</i>);</p>
<p>Status XAllocColorPlanes(Display *<i>display</i>, Colormap <i>colormap</i>, Bool <i>contig</i>, unsigned long <i>pixels_return</i>[], int <i>ncolors</i>, int <i>nreds</i>, int <i>ngreens</i>, int <i>nblues</i>, unsigned long *<i>rmask_return</i>, unsigned long *<i>gmask_return</i>, unsigned long *<i>bmask_return</i>);</p>
<p>int XFreeColors(Display *<i>display</i>, Colormap <i>colormap</i>, unsigned long <i>pixels</i>[], int <i>npixels</i>, unsigned long <i>planes</i>);</p>
<dl> 
<dt><i>color_name</i></dt> 
<dd>Specifies the color name string (for example, red) whose color definition structure you want returned.</dd> 
<dt><i>colormap</i></dt> 
<dd>Specifies the colormap.</dd> 
<dt><i>contig</i></dt> 
<dd>Specifies a Boolean value that indicates whether the planes must be contiguous.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>exact_def_return</i></dt> 
<dd>Returns the exact RGB values.</dd> 
<dt><i>ncolors</i></dt> 
<dd>Specifies the number of pixel values that are to be returned in the pixels_return array.</dd> 
<dt><i>npixels</i></dt> 
<dd>Specifies the number of pixels.</dd> 
<dt><i>nplanes</i></dt> 
<dd>Specifies the number of plane masks that are to be returned in the plane masks array.</dd> 
<dt><i>nreds</i></dt> 
<dd></dd> 
<dt><i>ngreens</i></dt> 
<dd></dd> 
<dt><i>nblues</i></dt> 
<dd>Specify the number of red, green, and blue planes. The value you pass must be nonnegative.</dd> 
<dt><i>pixels</i></dt> 
<dd>Specifies an array of pixel values.</dd> 
<dt><i>pixels_return</i></dt> 
<dd>Returns an array of pixel values.</dd> 
<dt><i>plane_mask_return</i></dt> 
<dd>Returns an array of plane masks.</dd> 
<dt><i>planes</i></dt> 
<dd>Specifies the planes you want to free.</dd> 
<dt><i>rmask_return</i></dt> 
<dd></dd> 
<dt><i>gmask_return</i></dt> 
<dd></dd> 
<dt><i>bmask_return</i></dt> 
<dd>Return bit masks for the red, green, and blue planes.</dd> 
<dt><i>screen_def_return</i></dt> 
<dd>Returns the closest RGB values provided by the hardware.</dd> 
<dt><i>screen_in_out</i></dt> 
<dd>Specifies and returns the values actually used in the colormap.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XAllocColor</b> function allocates a read-only colormap entry corresponding to the closest RGB value supported by the hardware. <b>XAllocColor</b> returns the pixel value of the color closest to the specified RGB elements supported by the hardware and returns the RGB value actually used. The corresponding colormap cell is read-only. In addition, <b>XAllocColor</b> returns nonzero if it succeeded or zero if it failed. Multiple clients that request the same effective RGB value can be assigned the same read-only entry, thus allowing entries to be shared. When the last client deallocates a shared cell, it is deallocated. <b>XAllocColor</b> does not use or affect the flags in the <b>XColor</b> structure.</p>
<p><b>XAllocColor</b> can generate a <b>BadColor</b> error.</p>
<p>The <b>XAllocNamedColor</b> function looks up the named color with respect to the screen that is associated with the specified colormap. It returns both the exact database definition and the closest color supported by the screen. The allocated color cell is read-only. The pixel value is returned in screen_def_return. If the color name is not in the Host Portable Character Encoding, the result is implementation-dependent. Use of uppercase or lowercase does not matter. If screen_def_return and exact_def_return point to the same structure, the pixel field will be set correctly, but the color values are undefined. <b>XAllocNamedColor</b> returns nonzero if a cell is allocated; otherwise, it returns zero.</p>
<p><b>XAllocNamedColor</b> can generate a <b>BadColor</b> error.</p>
<p>The <b>XAllocColorCells</b> function allocates read/write color cells. The number of colors must be positive and the number of planes nonnegative, or a <b>BadValue</b> error results. If ncolors and nplanes are requested, then ncolors pixels and nplane plane masks are returned. No mask will have any bits set to 1 in common with any other mask or with any of the pixels. By ORing together each pixel with zero or more masks, ncolors * <math> <mrow><msup><mn>2</mn><mi fontstyle="italic">nplanes</mi></msup></mrow> </math> distinct pixels can be produced. All of these are allocated writable by the request. For <b>GrayScale</b> or <b>PseudoColor</b>, each mask has exactly one bit set to 1. For <b>DirectColor</b>, each has exactly three bits set to 1. If contig is <b>True</b> and if all masks are ORed together, a single contiguous set of bits set to 1 will be formed for <b>GrayScale</b> or <b>PseudoColor</b> and three contiguous sets of bits set to 1 (one within each pixel subfield) for <b>DirectColor</b>. The RGB values of the allocated entries are undefined. <b>XAllocColorCells</b> returns nonzero if it succeeded or zero if it failed.</p>
<p><b>XAllocColorCells</b> can generate <b>BadColor</b> and <b>BadValue</b> errors.</p>
<p>The specified ncolors must be positive; and nreds, ngreens, and nblues must be nonnegative, or a <b>BadValue</b> error results. If ncolors colors, nreds reds, ngreens greens, and nblues blues are requested, ncolors pixels are returned; and the masks have nreds, ngreens, and nblues bits set to 1, respectively. If contig is <b>True</b>, each mask will have a contiguous set of bits set to 1. No mask will have any bits set to 1 in common with any other mask or with any of the pixels. For <b>DirectColor</b>, each mask will lie within the corresponding pixel subfield. By ORing together subsets of masks with each pixel value, ncolors * <math> <mrow><msup><mn>2</mn><mrow><mo>(</mo><mi fontstyle="italic">nreds</mi><mo>+</mo><mi fontstyle="italic">ngreens</mi><mo>+</mo><mi fontstyle="italic">nblues</mi><mo>)</mo></mrow></msup></mrow> </math> distinct pixel values can be produced. All of these are allocated by the request. However, in the colormap, there are only ncolors * <math> <mrow><msup><mn>2</mn><mi fontstyle="italic">nreds</mi></msup></mrow> </math> independent red entries, ncolors * <math> <mrow><msup><mn>2</mn><mi fontstyle="italic">ngreens</mi></msup></mrow> </math> independent green entries, and ncolors * <math> <mrow><msup><mn>2</mn><mi fontstyle="italic">nblues</mi></msup></mrow> </math> independent blue entries. This is true even for <b>PseudoColor</b>. When the colormap entry of a pixel value is changed (using <b>XStoreColors</b>, <b>XStoreColor</b>, or <b>XStoreNamedColor</b>), the pixel is decomposed according to the masks, and the corresponding independent entries are updated. <b>XAllocColorPlanes</b> returns nonzero if it succeeded or zero if it failed.</p>
<p><b>XAllocColorPlanes</b> can generate <b>BadColor</b> and <b>BadValue</b> errors.</p>
<p>The <b>XFreeColors</b> function frees the cells represented by pixels whose values are in the pixels array. The planes argument should not have any bits set to 1 in common with any of the pixels. The set of all pixels is produced by ORing together subsets of the planes argument with the pixels. The request frees all of these pixels that were allocated by the client (using <b>XAllocColor</b>, <b>XAllocNamedColor</b>, <b>XAllocColorCells</b>, and <b>XAllocColorPlanes</b>). Note that freeing an individual pixel obtained from <b>XAllocColorPlanes</b> may not actually allow it to be reused until all of its related pixels are also freed. Similarly, a read-only entry is not actually freed until it has been freed by all clients, and if a client allocates the same read-only entry multiple times, it must free the entry that many times before the entry is actually freed.</p>
<p>All specified pixels that are allocated by the client in the colormap are freed, even if one or more pixels produce an error. If a specified pixel is not a valid index into the colormap, a <b>BadValue</b> error results. If a specified pixel is not allocated by the client (that is, is unallocated or is only allocated by another client) or if the colormap was created with all entries writable (by passing <b>AllocAll</b> to <b>XCreateColormap</b>), a <b>BadAccess</b> error results. If more than one pixel is in error, the one that gets reported is arbitrary.</p>
<p><b>XFreeColors</b> can generate <b>BadAccess</b>, <b>BadColor</b>, and <b>BadValue</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAccess</b></dt> 
<dd>A client attempted to free a color map entry that it did not already allocate.</dd> 
<dt><b>BadAccess</b></dt> 
<dd>A client attempted to store into a read-only color map entry.</dd> 
<dt><b>BadColor</b></dt> 
<dd>A value for a Colormap argument does not name a defined Colormap.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreatecolormap/">XCreateColormap</a></b>(3), <b><a href="/docs/linux/man/3-xquerycolor/">XQueryColor</a></b>(3), <b><a href="/docs/linux/man/3-xstorecolors/">XStoreColors</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
