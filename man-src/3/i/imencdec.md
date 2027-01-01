---
title: "imencdec(3)"
name: "imencdec"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imencdec/"
description: "imencdec – encoding/decoding ASImage data from/to usable data structures libAfterImage/imencdec.h"
---

<p><b>imencdec</b> - encoding/decoding ASImage data from/to usable data structures libAfterImage/imencdec.h</p> <h2>NAMEimencdec</h2>
<p>defines main structures and function for image storing, extraction and conversion to/from usable formats.</p>
 <h2>DESCRIPTION</h2><p>this header defines structures and functions to be used by outside applications for reading and writing into ASImages. ASImage pixel data maybe stored in sevral different formats, and should not be accessed directly, but only through encoder/decoder facility. <br/>
</p>
 <h2>SEE ALSO</h2><p>Structures : <br/> ASImageBevel <br/> ASImageDecoder <br/> ASImageOutput</p>
<p>Functions : <br/> Encoding : <br/> asimage_add_line(), asimage_add_line_mono(), <br/> asimage_print_line(), get_asimage_chanmask(), <br/> move_asimage_channel(), copy_asimage_channel(), <br/> copy_asimage_lines()</p>
<p> <br/> Decoding <br/> start_image_decoding(), stop_image_decoding(), <br/> asimage_decode_line (), set_decoder_shift(), <br/> set_decoder_back_color()</p>
<p> <br/> Output : <br/> start_image_output(), set_image_output_back_color(), <br/> toggle_image_output_direction(), stop_image_output()</p>
<p>Other libAfterImage modules : <br/> ascmap.h asfont.h asimage.h asvisual.h blender.h export.h <br/> import.h transform.h ximage.h <br/>
</p>
 <h2>AUTHOR</h2><p>Sasha Vasko &lt;sasha at aftercode dot net&gt; <br/> libAfterImage/ASImageBevel</p> <h2>NAMEASImageBevel</h2>
<p>describes bevel to be drawn around the image.</p>
 <h2>DESCRIPTION</h2><p>Bevel is used to create 3D effect while drawing buttons, or any other image that needs to be framed. Bevel is drawn using 2 primary colors: one for top and left sides - hi color, and another for bottom and right sides - low color. There are additionally 3 auxiliary colors: hihi is used for the edge of top-left corner, hilo is used for the edge of top-right and bottom-left corners, and lolo is used for the edge of bottom-right corner. Colors are specified as ARGB and contain alpha component, thus allowing for semitransparent bevels.</p>
<p>Bevel consists of outline and inline. Outline is drawn outside of the image boundaries and its size adds to image size as the result. Alpha component of the outline is constant. Inline is drawn on top of the image and its alpha component is fading towards the center of the image, thus creating illusion of smooth disappearing edge. <br/>
</p>
 <h2>SOURCE</h2><p> <br/> typedef struct ASImageBevel { #define BEVEL_SOLID_INLINE (0x01&lt;&lt;0) <br/> ASFlagType type ; /* reserved for future use */</p>
<p> <br/> /* primary bevel colors */ <br/> ARGB32 hi_color ; /* top and left side color */ <br/> ARGB32 lo_color ; /* bottom and right side color */</p>
<p> <br/> /* these will be placed in the corners */ <br/> ARGB32 hihi_color ; /* color of the top-left corner */ <br/> ARGB32 hilo_color ; /* color of the top-right and <br/> * bottom-left corners */ <br/> ARGB32 lolo_color ; /* color of the bottom-right corner */</p>
<p> <br/> /* outlines define size of the line drawn around the image */ <br/> unsigned short left_outline ; <br/> unsigned short top_outline ; <br/> unsigned short right_outline ; <br/> unsigned short bottom_outline ; <br/> /* inlines define size of the semitransparent line drawn <br/> * inside the image */ <br/> unsigned short left_inline ; <br/> unsigned short top_inline ; <br/> unsigned short right_inline ; <br/> unsigned short bottom_inline ; }ASImageBevel; <br/>
</p>
<p> <br/> libAfterImage/ASImageDecoder</p> <h2>NAMEASImageDecoder</h2>
<p>describes the status of reading any particular ASImage, as well as providing detail on how it should be done.</p>
 <h2>DESCRIPTION</h2><p>ASImageDecoder works as an abstraction layer and as the way to automate several operations. Most of the transformations in libAfterImage are performed as operations on ASScanline data structure, that holds all or some of the channels of single image scanline. In order to automate data extraction from ASImage into ASScanline ASImageDecoder has been designed.</p>
<p>It has following features : 1) All missing scanlines, or channels of scanlines will be filled with supplied back_color 2) It is possible to leave out some channels of the image, extracting only subset of channels. It is done by setting only needed flags in filter member. 3) It is possible to extract sub-image of the image by setting offset_x and offset_y to top-left corner of sub-image, out_width - to width of the sub-image and calling decode_image_scanline method as many times as height of the sub-image. 4) It is possible to apply bevel to extracted sub-image, by setting bevel member to specific ASImageBevel structure.</p>
<p>Extracted Scanlines will be stored in buffer and it will be updated after each call to decode_image_scanline(). <br/>
</p>
 <h2>SOURCE</h2><p> <br/> /* low level driver (what data to use - native, XImage or ARGB): */ typedef void (*decode_asscanline_func)( struct ASImageDecoder *imdec, <br/> unsigned int skip, int y ); /* high level driver (bevel or not bevel): */ typedef void (*decode_image_scanline_func) <br/> (struct ASImageDecoder *imdec);</p>
<p>typedef struct ASImageDecoder { <br/> struct ASVisual *asv; <br/> struct ASImage *im ; <br/> ASFlagType filter; /* flags that mask set of <br/> * channels to be extracted <br/> * from the image */</p>
<p> <br/> ARGB32 back_color; /* we fill missing scanlines <br/> * with this default - black*/ <br/> unsigned int offset_x, /* left margin on source image <br/> * before which we skip everything */ <br/> out_width; /* actual length of the output <br/> * scanline */ <br/> unsigned int offset_y, /* top margin */ <br/> out_height; <br/> ASImageBevel *bevel; /* bevel to wrap everything <br/> * around with */</p>
<p> <br/> /* offsets of the drawn bevel baseline on resulting image : */ <br/> int bevel_left, bevel_top, <br/> bevel_right, bevel_bottom ;</p>
<p> <br/> /* scanline buffer containing current scanline */ <br/> struct ASScanline buffer; /* matches the out_width */</p>
<p> <br/> /* internal data : */ <br/> unsigned short bevel_h_addon, bevel_v_addon ; <br/> int next_line ;</p>
<p> <br/> struct ASScanline *xim_buffer; /* matches the size of the <br/> * original XImage */</p>
<p> <br/> decode_asscanline_func decode_asscanline ; <br/> decode_image_scanline_func decode_image_scanline ; }ASImageDecoder; <br/>
</p>
<p> <br/> libAfterImage/asimage/quality</p> <h2>FUNCTION</h2><p>Defines level of output quality/speed ratio <br/>
</p>
 <h2>NAMEASIMAGE_QUALITY_POOR</h2>
<p>there will be no dithering and interpolation used while transforming ASIMAGE_QUALITY_FAST there will be no dithering and used while transforming but interpolation will be used. ASIMAGE_QUALITY_GOOD simplified dithering is performed in addition to interpolation. ASIMAGE_QUALITY_TOP full dithering and interpolation. ASIMAGE_QUALITY_DEFAULT requests current default setting - typically same as ASIMAGE_QUALITY_GOOD. MAX_GRADIENT_DITHER_LINES defines number of lines to use for dithering, while rendering gradients, in order to create smooth effect. Higher number will slow things down, but will create better gradients.</p>
 <h2>SOURCE</h2><p> <br/> #define ASIMAGE_QUALITY_POOR 0 #define ASIMAGE_QUALITY_FAST 1 #define ASIMAGE_QUALITY_GOOD 2 #define ASIMAGE_QUALITY_TOP 3 #define ASIMAGE_QUALITY_DEFAULT -1</p>
<p>#define MAX_GRADIENT_DITHER_LINES ASIMAGE_QUALITY_TOP+1 <br/>
</p>
<p> <br/> libAfterImage/asimage/ASImageOutput</p> <h2>NAMEASImageOutput</h2>
<p>describes the output state of the transformation result. It is used to transparently write results into ASImage or XImage with different levels of quality.</p>
 <h2>DESCRIPTION</h2><p>libAfterImage allows for transformation result to be stored in both ASImage ( useful for long term storage and subsequent processing ) and XImage ( useful for transfer of the result onto the X Server). At the same time there are 4 different quality levels of output implemented. They differ in the way special technics, like error diffusion and interpolation are applyed, and allow for fine grained selection of quality/speed ratio. ASIMAGE_QUALITY_GOOD should be good enough for most applications. The following additional output features are implemented : 1) Filling of the missing channels with supplied values. 2) Error diffusion to improve quality while converting from internal <br/> 24.8 format to 8 bit format. 3) Tiling of the output. If tiling_step is greater then 0, then each <br/> scanlines will be copied into lines found tiling_step one from <br/> another, up to the edge of the image. 4) Reverse order of output. Output image will be mirrored along y <br/> axis if bottom_to_top is set to True. <br/>
</p>
 <h2>NOTES</h2><p>The output_image_scanline method should be called for each scanline to be stored. Convenience functions listed below should be used to safely alter state of the output instead of direct manipulation of the data members. (makes you pity you don't write in C++ doesn't it ?)</p>
<p>Also There is a trick in the way how output_image_scanline handles empty scanlines while writing ASImage. If back_color of empty scanline matches back_color of ASImageOutput - then particular line is erased! If back_colors are same - then particular line of ASImage gets filled with the back_color of ASScanline. First approach is useful when resulting image will be used in subsequent call to merge_layers - in such case knowing back_color of image is good enough and we don't need to store lines with the same color. In case where ASImage will be converted into Pixmap/XImage - second approach is preferable, since that conversion does not take into consideration image's back color - we may want to change it in the future. <br/>
</p>
 <h2>SEE ALSO</h2><p>start_image_output() set_image_output_back_color() toggle_image_output_direction() stop_image_output() <br/>
</p>
 <h2>SOURCE</h2><p> <br/> typedef void (*encode_image_scanline_func)( struct ASImageOutput *imout, <br/> struct ASScanline *to_store ); typedef void (*output_image_scanline_func)( struct ASImageOutput *, <br/> struct ASScanline *, int );</p>
<p>typedef struct ASImageOutput { <br/> struct ASVisual *asv; <br/> struct ASImage *im ; <br/> ASAltImFormats out_format ; <br/> CARD32 chan_fill[4]; <br/> int buffer_shift; /* -1 means - buffer is empty, <br/> * 0 - no shift, <br/> * 8 - use 8 bit precision */ <br/> int next_line ; /* next scanline to be written */ <br/> unsigned int tiling_step; /* each line written will be <br/> * repeated with this step until <br/> * we exceed image size */ <br/> unsigned int tiling_range; /* Limits region in which we need <br/> * to tile. If set to 0 then image <br/> * height is used */ <br/> int bottom_to_top; /* -1 if we should output in <br/> * bottom to top order, <br/> * +1 otherwise*/</p>
<p> <br/> int quality ; /* see above */</p>
<p> <br/> output_image_scanline_func <br/> output_image_scanline ; /* high level interface - division, <br/> * error diffusion as well <br/> * as encoding */ <br/> encode_image_scanline_func <br/> encode_image_scanline ; /* low level interface - <br/> * encoding only */</p>
<p> <br/> /* internal data members : */ <br/> struct ASScanline buffer[2], *used, *available; }ASImageOutput; <br/>
</p>
<p> <br/> libAfterImage/asimage/start_image_decoding()</p> <h2>NAMEstart_image_decoding()</h2>
<p>- allocates and initializes decoder structure.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ASImageDecoder *start_image_decoding( ASVisual *asv,ASImage *im,
ASFlagType filter,
int offset_x, int offset_y,
unsigned int out_width,
unsigned int out_height,
ASImageBevel *bevel );</code></pre><h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to valid ASVisual structure ( needed mostly to see if we are in BGR mode or not );</dd> 
<dt>im</dt> 
<dd>- ASImage we are going to decode;</dd> 
<dt>filter</dt> 
<dd>- bitmask where set bits mark channels that has to be decoded.</dd> 
<dt>offset_x</dt> 
<dd>- left margin inside im, from which we should start reading pixel data, effectively clipping source image.</dd> 
<dt>offset_y</dt> 
<dd>- top margin inside im, from which we should start reading scanlines, effectively clipping source image. Note that when edge of the image is reached, subsequent requests for scanlines will wrap around to the top of the image, and not offset_y.</dd> 
<dt>out_width-</dt> 
<dd>width of the scanline needed. If it is larger then source image - then image data will be tiled in it. If it is smaller - then image data will be clipped.</dd> 
<dt>out_height</dt> 
<dd>- height of the output drawable. -1 means that same as image height. if out_height is greater then image height, then image will be tiled.</dd> 
<dt>bevel</dt> 
<dd>- NULL or pointer to valid ASImageBevel structure if decoded data should be overlayed with bevel at the time of decoding.  </dd>
</dl> <h2>RETURN VALUE</h2><p>start_image_decoding() returns pointer to newly allocated ASImageDecoder structure on success, NULL on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>Normal process of reading image data from ASImage consists of 3 steps : 1) start decoding by calling start_image_decoding. 2) call decode_image_scanline() method of returned structure, for each scanline up to desired height of the target image. Decoded data will be returned in buffer member of the ASImageDecoder structure. 3) finish decoding and deallocated all the used memory by calling stop_image_decoding() <br/> libAfterImage/asimage/set_decoder_bevel_geom()</p> <h2>NAMEset_decoder_bevel_geom()</h2>
<p>- changes default placement of the bevel on decoded image.</p>
 <h2>SYNOPSIS</h2><p>void set_decoder_bevel_geom( ASImageDecoder *imdec, int x, int y, <br/> unsigned int width, unsigned int height ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>imdec</dt> 
<dd>- pointer to pointer to structure, previously created by start_image_decoding.</dd> 
<dt>x,y</dt> 
<dd>- left top position of the inner border of the Bevel outline as related to the origin of subimage being decoded.</dd> 
<dt>width,</dt> 
 
<dt>height</dt> 
<dd>- widtha and height of the inner border of the bevel outline.  </dd>
</dl> <h2>DESCRIPTION</h2><p>For example if you only need to render small part of the button, that is being rendered from transparency image. NOTE This call modifies bevel_h_addon and bevel_v_addon of ASImageDecoder structure. <br/> libAfterImage/asimage/set_decoder_shift()</p> <h2>NAMEset_decoder_shift()</h2>
<p>- changes the shift value of decoder - 8 or 0.</p>
 <h2>SYNOPSIS</h2><p>void set_decoder_shift( ASImageDecoder *imdec, int shift ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>imdec</dt> 
<dd>- pointer to pointer to structure, previously created by start_image_decoding.</dd> 
<dt>shift</dt> 
<dd>- new value to be used as the shift while decoding image. valid values are 8 and 0.  </dd>
</dl> <h2>DESCRIPTION</h2><p>This function should be used instead of directly modifyeing value of shift member of ASImageDecoder structure. <br/> libAfterImage/asimage/set_decoder_back_color()</p> <h2>NAMEset_decoder_back_color()</h2>
<p>- changes the back color to be used while decoding the image.</p>
 <h2>SYNOPSIS</h2><p>void set_decoder_back_color( ASImageDecoder *imdec, ARGB32 back_color ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>imdec</dt> 
<dd>- pointer to pointer to structure, previously created by start_image_decoding.</dd> 
<dt>back_color</dt> 
<dd>- ARGB32 color value to be used as the background color to fill empty spaces in decoded ASImage.  </dd>
</dl> <h2>DESCRIPTION</h2><p>This function should be used instead of directly modifyeing value of back_color member of ASImageDecoder structure. <br/> libAfterImage/asimage/stop_image_decoding()</p> <h2>NAMEstop_image_decoding()</h2>
<p>- finishes decoding, frees all allocated memory.</p>
 <h2>SYNOPSIS</h2><p>void stop_image_decoding( ASImageDecoder **pimdec ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>pimdec</dt> 
<dd>- pointer to pointer to structure, previously created by start_image_decoding.  </dd>
</dl> <h2>RETURN VALUE</h2><p>pimdec - pointer to ASImageDecoder will be reset to NULL. <br/>
</p>
 <h2>SEE ALSO</h2><p>start_image_decoding() <br/> libAfterImage/asimage/start_image_output()</p> <h2>NAMEstart_image_output()</h2>
<p>- initializes output structure</p>
 <h2>SYNOPSIS</h2><p>ASImageOutput *start_image_output ( struct ASVisual *asv, <br/> ASImage *im, <br/> ASAltImFormats format, <br/> int shift, int quality ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>asv</dt> 
<dd>- pointer to valid ASVisual structure</dd> 
<dt>im</dt> 
<dd>- destination ASImage</dd> 
<dt>format</dt> 
<dd>- indicates that output should be written into alternative format, such as supplied XImage, ARGB32 array etc.</dd> 
<dt>shift</dt> 
<dd>- precision of scanline data. Supported values are 0 - no precision, and 8 - 24.8 precision. Value of that argument defines by how much scanline data is shifted rightwards.</dd> 
<dt>quality</dt> 
<dd>- what algorithms should be used while writing data out, i.e. full error diffusion, fast error diffusion, no error diffusion.  </dd>
</dl> <h2>DESCRIPTION</h2><p>start_image_output() creates and initializes new ASImageOutput structure based on supplied parameters. Created structure can be subsequently used to write scanlines into destination image. It is effectively hiding differences of XImage and ASImage and other available output formats. outpt_image_scanline() method of the structure can be used to write out single scanline. Each written scanlines moves internal pointer to the next image line, and possibly writes several scanlines at once if tiling_step member is not 0. <br/> libAfterImage/asimage/set_image_output_back_color()</p> <h2>NAMEset_image_output_back_color()</h2>
<p>- changes background color of output</p>
 <h2>SYNOPSIS</h2><p>void set_image_output_back_color ( ASImageOutput *imout, <br/> ARGB32 back_color ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>imout</dt> 
<dd>- ASImageOutput structure, previously created with start_image_output();</dd> 
<dt>back_color</dt> 
<dd>- new background color value in ARGB format. This color will be used to fill empty parts of outgoing scanlines. libAfterImage/asimage/toggle_image_output_direction()</dd>
</dl> <h2>NAMEtoggle_image_output_direction()</h2>
<p>- reverses vertical direction of output</p>
 <h2>SYNOPSIS</h2><p>void toggle_image_output_direction( ASImageOutput *imout ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>imout</dt> 
<dd>- ASImageOutput structure, previously created with start_image_output();  </dd>
</dl> <h2>DESCRIPTION</h2><p>reverses vertical direction output. If previously scanlines has been written from top to bottom, for example, after this function is called they will be written in opposite direction. Current line does not change, unless it points to the very first or the very last image line. In this last case it will be moved to the opposing end of the image. <br/> libAfterImage/asimage/stop_image_output()</p> <h2>NAMEstop_image_output()</h2>
<p>- finishes output, frees all the allocated memory.</p>
 <h2>SYNOPSIS</h2><p>void stop_image_output( ASImageOutput **pimout ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>pimout</dt> 
<dd>- pointer to pointer to ASImageOutput structure, previously created with call to start_image_output().  </dd>
</dl> <h2>RETURN VALUE</h2><p>pimout - pointer to ASImageOutput will be reset to NULL. <br/>
</p>
 <h2>DESCRIPTION</h2><p>Completes image output process. Flushes all the internal buffers. Deallocates all the allocated memory. Resets pointer to NULL to avoid dereferencing invalid pointers. <br/>
</p>
