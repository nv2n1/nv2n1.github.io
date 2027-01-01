---
title: "ascmap(3)"
name: "ascmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ascmap/"
description: "ascmap – defines main structures and function for image quantization libAfterImage/ascmap.h"
---

<p><b>ascmap</b> - defines main structures and function for image quantization libAfterImage/ascmap.h</p> <h2>NAMEascmap</h2>
<p>- Defines main structures and function for image quantization.</p>
 <h2>DESCRIPTION</h2><p>Image quantization is needed primarily in order to be able to export images into file, with colormap format, such as GIF and XPM. libAfterImage attempts to allocate colorcells to the most used colors, and then approximate remaining colors with the closest colorcell.</p>
<p>Since quality of quantization is in reverse proportion to the number of colors in original image, libAfterImage allows one to set arbitrary level of downsampling of the color spectrum in the range of 8 bit per channel to 1 bit per channel. Downsampling is performed by simple dropping of less significant bits off of color values.</p>
<p>In order to be able to determine closeness of colors, 3-channel RGB values are converted into flat 24bit (or less if downsampling is used) index. That is done by intermixing bits from different channels, like so : R8G8B8R7G7B7...R1G1B1. That flat index is used to arrange colors in ascending order, and later on to be able to find closest mapped color. Simple hashing technique is used to speed up the sorting/searching, as it allows one to limit linked lists traversals. <br/>
</p>
 <h2>SEE ALSO</h2><p>Structures : <br/> ASColormapEntry <br/> ASColormap</p>
<p>Functions : <br/> colormap_asimage(), destroy_colormap()</p>
<p>Other libAfterImage modules : <br/> ascmap.h asfont.h asimage.h asvisual.h blender.h export.h <br/> import.h transform.h ximage.h <br/>
</p>
 <h2>AUTHOR</h2><p>Sasha Vasko &lt;sasha at aftercode dot net&gt; <br/> libAfterImage/ASColormapEntry</p> <h2>NAMEASColormapEntry</h2>
<p>- ASColormapEntry represents single colorcell in the colormap.</p>
 <h2>SOURCE</h2><p> <br/> typedef struct ASColormapEntry { <br/> CARD8 red, green, blue; }ASColormapEntry; <br/>
</p>
<p> <br/> libAfterImage/ASColormap</p> <h2>NAMEASColormap</h2>
<p>- ASColormap represents entire colormap generated for the image.</p>
 <h2>SOURCE</h2><p> <br/> typedef struct ASColormap { <br/> ASColormapEntry *entries ; /* array of colorcells */ <br/> unsigned int count ; /* number of used colorcells */ <br/> ASSortedColorHash *hash ; /* internal data */ <br/> Bool has_opaque ; /* If True then Image has opaque pixels */ }ASColormap; <br/>
</p>
<p> <br/> libAfterImage/colormap_asimage()</p>  <h2>SYNOPSIS</h2>
<pre><code>int *colormap_asimage( ASImage *im, ASColormap *cmap,
unsigned int max_colors, unsigned int dither,
int opaque_threshold );</code></pre><h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>- pointer to valid ASImage structure.</dd> 
<dt>cmap</dt> 
<dd>- preallocated structure to store colormap in.</dd> 
<dt>max_colors</dt> 
<dd>- maximum size of the colormap.</dd> 
<dt>dither</dt> 
<dd>- number of bits to strip off the color data ( 0...7 )</dd> 
<dt>opaque_threshold</dt> 
<dd>- alpha channel threshold at which pixel should be treated as opaque  </dd>
</dl> <h2>RETURN VALUE</h2><p>pointer to the array of indexes representing pixel's colorcells. This array has size of WIDTHxHEIGHT where WIDTH and HEIGHT are size of the source image. <br/>
</p>
 <h2>DESCRIPTION</h2><p>This function is all that is needed to quantize the ASImage. In order to obtain colorcell of the pixel at (x,y) from result, the following code could be used : cmap-&gt;entries[res[y*width+x]] where res is returned pointer. Recommended value for dither parameter is 4 while quantizing photos to 256 colors, and it could be less , if original has limited number of colors. <br/> libAfterImage/destroy_colormap()</p>  <h2>SYNOPSIS</h2><p>void destroy_colormap( ASColormap *cmap, Bool reusable ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>cmap</dt> 
<dd>- pointer to valid ASColormap structure.</dd> 
<dt>reusable</dt> 
<dd>- if True, then the memory pointed to by cmap will not be deallocated, as if it was allocated on stack  </dd>
</dl> <h2>DESCRIPTION</h2><p>Destroys ASColormap object created using colormap_asimage. <br/>
</p>
