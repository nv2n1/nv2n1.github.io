---
title: "Imager::interface(3)"
name: "imager-interface"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-interface/"
description: "Imager::interface.pod – describes the C level virtual image interface"
---

<p>Imager::interface.pod – describes the C level virtual image interface</p>  <h2>DESCRIPTION</h2>
<p>The Imager virtual interface aims to allow image types to be created for special purposes, both to allow consistent access to images with different sample sizes, and organizations, but also to allow creation of synthesized or virtual images.</p>
<p>This is a C level interface rather than Perl.</p> <h3>Existing Images</h3>
<p>As of this writing we have the following concrete image types:</p>
<ul> <li>8-bit/sample direct images</li> <li>16-bit/sample direct images</li> <li>double/sample direct images</li> <li>8-bit/sample 8-bit/index paletted images</li>
</ul>
<p>Currently there is only one virtual image type:</p>
<dl> 
<dt>•</dt> 
<dd>masked images, where a mask image can control write access to an underlying image.</dd>
</dl>
<p>Other possible concrete images include:</p>
<ul> <li>&quot;bitmaps&quot;, 1 bit/sample images (perhaps limited to a single channel)</li> <li>16-bit/index paletted images</li>
</ul>
<p>Some other possible virtual images:</p>
<dl> 
<dt>•</dt> 
<dd>image alpha combining, where the combining function can be specified (see the layer modes in graphical editors like the GIMP or Photoshop.</dd>
</dl> <h2>THE INTERFACE</h2>
<p>Each image type needs to define a number of functions which implement the image operations.</p>
<p>The image structure includes information describes the image, which can be used to determine the structure of the image:</p>
<ul> <li>&quot;channels&quot; - the number of samples kept for each pixel in the image. For paletted images the samples are kept for each entry in the palette.</li> <li>&quot;xsize&quot;, &quot;ysize&quot; - the dimensions of the image in pixels.</li> <li>&quot;bytes&quot; - the number of bytes of data kept for the image. Zero for virtual images. Does not include the space required for the palette for paletted images.</li> <li>&quot;ch_mask&quot; - controls which samples will be written to for direct images.</li> <li>&quot;bits&quot; - the number of bits kept for each sample. There are enum values i_8_bits, i_16_bits and i_double_bits (64).</li> <li>&quot;type&quot; - the type of image, either i_direct_type or i_palette_type. Direct images keep the samples for every pixel image, while i_palette_type images keep an index into a color table for each pixel.</li> <li>&quot;virtual&quot; - whether the image keeps any pixel data. If this is non-zero then &quot;idata&quot; points to image data, otherwise it points to implementation defined data, though &quot;ext_data&quot; is more likely to be used for that.</li> <li>&quot;idata&quot; - image data. If the image is 8-bit direct, non-virtual, then this consists of each sample of the image stored one after another, otherwise it is implementation defined.</li> <li>&quot;tags&quot; - will be used to store meta-data for an image, eg. tags from a TIFF file, or animation information from a GIF file. This should be initialized with a call to <b>i_tags_new()</b> in your image constructor if creating a new image type.</li> <li>&quot;ext_data&quot; - for internal use of image types. This is not released by the standard <b>i_img_exorcise()</b> function. If you create a new image type and want to store a pointer to allocated memory here you should point i_f_destroy at a function that will release the data.</li>
</ul>
<p>If a caller has no knowledge of the internal format of an image, the caller must call the appropriate image function pointer. Imager provides macros that wrap these functions, so it isn't necessary to call them directly.</p>
<p>Many functions have a similar function with an 'f' suffix, these take or return samples specified with floating point values rather than 8-bit integers (unsigned char). Floating point samples are returned in the range 0 to 1 inclusive.</p>
<dl> 
<dt>i_f_ppix(im,x,y,color)</dt> 
 
<dt>i_f_ppixf(im,x,y,fcolor)</dt> 
<dd>stores the specified color at pixel (x,y) in the image. If the pixel can be stored return 0, otherwise -1. An image type may choose to return 0 under some circumstances, eg. writing to a masked area of an image. The &quot;color&quot; or &quot;fcolor&quot; always contains the actual samples to be written, rather than a palette index.</dd> 
<dt>i_f_plin(im,l,r,y,colors)</dt> 
 
<dt>i_f_plinf(im,l,r,y,fcolors)</dt> 
<dd>stores (r-l) pixels at positions (l,y) ... (r-1, y) from the array specified by &quot;colors&quot; (or &quot;fcolors&quot;). Returns the number of pixels written to. If l is negative it will return 0. If &quot;r &gt; im-&gt;xsize&quot; then only &quot;(im-&gt;xsize - l)&quot; will be written.</dd> 
<dt>i_f_gpix(im,x,y,color)</dt> 
 
<dt>i_f_gpixf(im,x,y,fcolor)</dt> 
<dd>retrieves a single pixel from position (x,y). This returns the samples rather than the index for paletted images.</dd> 
<dt>i_f_glin(im,l,r,y,colors)</dt> 
 
<dt>i_f_glinf(im,l,r,y,fcolors)</dt> 
<dd>retrieves (r-l) pixels from positions (l, y) through (r-1, y) into the array specified by colors. Returns the number of pixels retrieved. If l &lt; 0 no pixels are retrieved. If &quot;r &gt; im-&gt;xsize&quot; then pixels &quot;(l, y)&quot; ... &quot;(im-&gt;xsize-1, y)&quot; are retrieved. Retrieves the samples rather than the color indexes for paletted images.</dd> 
<dt>i_f_gsamp(im,l,r,y,samples,chans,chan_count)</dt> 
 
<dt>i_f_gsampf(im,l,r,y,fsamples,chans,chan_count)</dt> 
<dd>Retrieves samples from channels specified by &quot;chans&quot; (for length &quot;chan_count&quot;) from pixels at positions (l,y) ... (r-1, y). If &quot;chans&quot; is NULL then samples from channels 0 ... &quot;chan_count-1&quot; will be retrieved. Returns the number of sample retrieved (<i>not</i> the number of channels). If a channel in &quot;chans&quot; is not present in the image or l &lt; 0, returns 0. If &quot;r &gt; im-&gt;xsize&quot;, then the samples from &quot;(l,y)&quot; ... &quot;(im-&gt;xsize-1, y)&quot; are returned.</dd>
</dl>
<p>The following are for images where type == i_palette_type only.</p>
<dl> 
<dt>i_f_gpal(im,l,r,y,vals)</dt> 
<dd>Retrieves color indexes from the image for pixels (l, y) ... (r-1, y) into &quot;vals&quot;. Returns the number of indexes retrieved.</dd> 
<dt>i_f_ppal(im,l,r,y,vals)</dt> 
<dd>Stores color indexes into the image for pixels (l, y) ... (r-1, y) from &quot;vals&quot;. Returns the number of indexes retrieved. If indexes are outside the range of the images palette, then you may have problems reading those pixels with <b>i_gpix()</b> or <b>i_glin()</b>.</dd> 
<dt>i_f_addcolors(im,colors,count)</dt> 
<dd>Adds the count colors to the image's palette. Returns the index of the first color added, or -1 if there is not enough space for count colors.</dd> 
<dt>i_f_getcolors(im,index,colors,count)</dt> 
<dd>Retrieves count colors from the image's palette starting from entry index in the palette. Returns non-zero on success.</dd> 
<dt>i_f_colorcount(im)</dt> 
<dd>Returns the number of colors in the image's palette. Returns -1 if this is not a paletted image.</dd> 
<dt>i_f_maxcolors(im)</dt> 
<dd>Returns the maximum number of colors that can fit in the image's palette. Returns -1 if this is not a paletted image.</dd> 
<dt>i_f_findcolor(im,color,entry)</dt> 
<dd>Searches the image's palette for the specified color, setting *entry to the index and returning non-zero. Returns zero if the color is not found.</dd> 
<dt>i_f_setcolors_t(im,index,colors,count)</dt> 
<dd>Sets count colors starting from index in the image from the array colors. The colors to be set must already have entries in the image's palette. Returns non-zero on success.</dd>
</dl>
<p>Finally, the i_f_destroy function pointer can be set which is called when the image is destroyed. This can be used to release memory pointed to by ext_data or release any other resources.</p>
<p>When writing to a paletted image with <b>i_ppix()</b> or <b>i_plin()</b> and the color you are writing doesn't exist in the image, then it's possible that the image will be internally converted to a direct image with the same number of channels.</p> <h2>TOOLS</h2>
<p>Several functions have been written to simplify creating new image types.</p>
<p>These tools are available by including <i>imagei.h</i>.</p> <h3>Floating point wrappers</h3>
<p>These functions implement the floating point sample versions of each interface function in terms of the integer sample version.</p>
<p>These are:</p>
<dl> 
<dt>i_ppixf_fp</dt> 
 
<dt>i_gpixf_fp</dt> 
 
<dt>i_plinf_fp</dt> 
 
<dt>i_glinf_fp</dt> 
 
<dt>i_gsampf_fp</dt> 

</dl> <h3>Forwarding functions</h3>
<p>These functions are used in virtual images where the call should simply be forwarded to the underlying image. The underlying image is assumed to be the first pointer in a structure pointed at by ext_data.</p>
<p>If this is not the case then these functions will just crash :)</p>
<dl> 
<dt>i_addcolors_forward</dt> 
 
<dt>i_getcolors_forward</dt> 
 
<dt>i_colorcount_forward</dt> 
 
<dt>i_maxcolors_forward</dt> 
 
<dt>i_findcolor_forward</dt> 
 
<dt>i_setcolors_forward</dt> 

</dl> <h3>Sample macros</h3>
<p>&quot;imagei.h&quot; defines several macros for converting samples between different sizes.</p>
<p>Each macro is of the form &quot;Sample&quot;<i>size</i>&quot;To&quot;<i>size</i> where <i>size</i> is one of 8, 16, or F (for floating-point samples).</p>
<dl> 
<dt>SampleFTo16(sample)</dt> 
 
<dt>Sample16ToF(sample)</dt> 
 
<dt>SampleFTo8(sample)</dt> 
 
<dt>Sample8ToF(sample)</dt> 
 
<dt>Sample16To8(num)</dt> 
 
<dt>Sample8To16(num)</dt> 

</dl> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;, Arnar M. Hrafnkelsson</p>
