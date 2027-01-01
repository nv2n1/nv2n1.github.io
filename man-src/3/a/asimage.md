---
title: "asimage(3)"
name: "asimage"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asimage/"
description: "asimage – internal structures and methods used for image manipulation in libAfterImage libAfterImage/asimage.h"
---

<p><b>asimage</b> - internal structures and methods used for image manipulation in libAfterImage libAfterImage/asimage.h</p> <h2>NAMEasimage</h2>
<p>defines main structures and function for image manipulation.</p>
 <h2>DESCRIPTION</h2><p>libAfterImage provides powerful functionality to load, store and transform images. It allows for smaller memory utilization by utilizing run-length encoding of the image data. There could be different levels of compression selected, allowing to choose best speed/memory ratio. <br/>
</p>
 <h2>SEE ALSO</h2><p>Structures : <br/> ASImage <br/> ASImageManager <br/> ASImageBevel <br/> ASImageDecoder <br/> ASImageOutput <br/> ASImageLayer <br/> ASGradient</p>
<p>Functions : <br/> asimage_init(), asimage_start(), create_asimage(), <br/> clone_asimage(), destroy_asimage()</p>
<p> <br/> ImageManager Reference counting and managing : <br/> create_image_manager(), destroy_image_manager(), <br/> store_asimage(), fetch_asimage(), query_asimage(), <br/> dup_asimage(), release_asimage(), <br/> release_asimage_by_name(), forget_asimage(), <br/> safe_asimage_destroy()</p>
<p> <br/> Gradients helper functions : <br/> flip_gradient(), destroy_asgradient()</p>
<p> <br/> Layers helper functions : <br/> init_image_layers(), create_image_layers(), <br/> destroy_image_layers()</p>
<p> <br/> Encoding : <br/> asimage_add_line(), asimage_add_line_mono(), <br/> asimage_print_line(), get_asimage_chanmask(), <br/> move_asimage_channel(), copy_asimage_channel(), <br/> copy_asimage_lines()</p>
<p> <br/> Decoding <br/> start_image_decoding(), stop_image_decoding(), <br/> asimage_decode_line (), set_decoder_shift(), <br/> set_decoder_back_color()</p>
<p> <br/> Output : <br/> start_image_output(), set_image_output_back_color(), <br/> toggle_image_output_direction(), stop_image_output()</p>
<p>Other libAfterImage modules : <br/> ascmap.h asfont.h asimage.h asvisual.h blender.h export.h <br/> import.h transform.h ximage.h <br/>
</p>
 <h2>AUTHOR</h2><p>Sasha Vasko &lt;sasha at aftercode dot net&gt; <br/> libAfterImage/ASAltImFormats</p> <h2>NAMEASAltImFormats</h2>
<p>identifies what output format should be used for storing the transformation result. Also identifies what data is currently stored in alt member of ASImage structure.</p>
 <h2>SOURCE</h2><p> <br/> typedef enum { <br/> ASA_ASImage = 0, <br/> ASA_XImage, <br/> ASA_MaskXImage, <br/> /* temporary XImages to be allocated from static pool of memory :*/ <br/> ASA_ScratchXImage, <br/> ASA_ScratchMaskXImage,</p>
<p> <br/> ASA_ScratchXImageAndAlpha,</p>
<p> <br/> ASA_ARGB32, <br/> ASA_Vector, /* This cannot be used for transformation's result <br/> * format */ <br/> ASA_Formats }ASAltImFormats; <br/>
</p>
<p> <br/> libAfterImage/ASImage</p> <h2>NAMEASImage</h2>
<p>is the main structure to hold image data.</p>
 <h2>DESCRIPTION</h2><p>Images are stored internally split into ARGB channels, each split into scanline. Actuall data is stored using ASStorage container. Inside ASImage data structure we only store IDs pointing to data in ASStorage ASStorage implements reference counting, data compression, automatic memory defragmentation and other nice things. <br/>
</p>
 <h2>SEE ALSO</h2><p> asimage_init() <br/> asimage_start() <br/> create_asimage() <br/> destroy_asimage() <br/>
</p>
 <h2>SOURCE</h2><p> <br/> struct ASImageAlternative; struct ASImageManager;</p>
<p>/* magic number identifying ASFont data structure */ #define MAGIC_ASIMAGE 0xA3A314AE</p>
<p>typedef struct ASImage {</p>
<p> <br/> unsigned long magic ;</p>
<p> <br/> unsigned int width, height; /* size of the image in pixels */</p>
<p> <br/> /* arrays of storage ids of stored scanlines of particular channel: */ <br/> ASStorageID *alpha, <br/> *red, <br/> *green, <br/> *blue;</p>
<p> <br/> ASStorageID *channels[IC_NUM_CHANNELS]; <br/> /* merely a shortcut so we can <br/> * somewhat simplify code in loops */</p>
<p> <br/> ARGB32 back_color ; /* background color of the image, so <br/> * we could discard everything that <br/> * matches it, and then restore it <br/> * back. */</p>
<p> <br/> struct ASImageAlternative <br/> { /* alternative forms of ASImage storage : */ <br/> XImage *ximage ; /* pointer to XImage created as the <br/> * result of transformations whenever <br/> * we request it to output into <br/> * XImage ( see to_xim parameter ) */ <br/> XImage *mask_ximage ; /* XImage of depth 1 that could be <br/> * used to store mask of the image */ <br/> ARGB32 *argb32 ; /* array of widthxheight ARGB32 <br/> * values */ <br/> double *vector ; /* scientific data that should be used <br/> * in conjunction with <br/> * ASScientificPalette to produce <br/> * actuall ARGB data */ <br/> }alt;</p>
<p> <br/> struct ASImageManager *imageman; /* if not null - then image could be <br/> * referenced by some other code */ <br/> int ref_count ;/* this will tell us what us how many <br/> * times */</p>

<p> <br/> char *name ; /* readonly copy of image name <br/> * this name is a hash value used to <br/> * store image in the image-man's hash, <br/> * and gets freed automagically on image <br/> * removal from hash */</p>
<p>#define ASIM_DATA_NOT_USEFUL (0x01&lt;&lt;0) #define ASIM_VECTOR_TOP2BOTTOM (0x01&lt;&lt;1) #define ASIM_XIMAGE_8BIT_MASK (0x01&lt;&lt;2) #define ASIM_NO_COMPRESSION (0x01&lt;&lt;3) /* Do not use compression to <br/> * save some computation time <br/> */ #define ASIM_ALPHA_IS_BITMAP (0x01&lt;&lt;4) #define ASIM_RGB_IS_BITMAP (0x01&lt;&lt;5) #define ASIM_XIMAGE_NOT_USEFUL (0x01&lt;&lt;6) #define ASIM_NAME_IS_FILENAME (0x01&lt;&lt;7)</p>
<p> <br/> ASFlagType flags ; /* combination of the above flags */</p>
<p>} ASImage; <br/>
</p>
<p> <br/> libAfterImage/ASImageManager</p> <h2>NAMEASImageManager</h2>
<p>structure to be used to maintain list of loaded images for given set of search paths and gamma. Images are named and reference counted.</p>
 <h2>SOURCE</h2><p> <br/> typedef struct ASImageManager { <br/> ASHashTable *image_hash ; <br/> /* misc stuff that may come handy : */ <br/> char *search_path[MAX_SEARCH_PATHS+1]; <br/> double gamma ; }ASImageManager; <br/>
</p>
<p> <br/> libAfterImage/LIMITS</p> <h2>NAMEMAX_IMPORT_IMAGE_SIZE</h2>
<p>effectively limits size of the allowed images to be loaded from files. That is needed to be able to filter out corrupt files. MAX_BEVEL_OUTLINE Limit on bevel outline to be drawn around the image. MAX_SEARCH_PATHS Number of search paths to be used while loading images from files.</p>

<p> <br/> #define MAX_IMPORT_IMAGE_SIZE 8000 #define MAX_BEVEL_OUTLINE 100 #define MAX_SEARCH_PATHS 8 /* prudently limiting ourselfs */ <br/>
</p>
<p> <br/> libAfterImage/ASVectorPalette</p> <h2>NAMEASVectorPalette</h2>
<p>contains palette allowing us to map double values in vector image data into actuall ARGB values.</p>
 <h2>SOURCE</h2><p> <br/> typedef struct ASVectorPalette { <br/> unsigned int npoints ; <br/> double *points ; <br/> CARD16 *channels[IC_NUM_CHANNELS] ; /* ARGB data for key points. */ <br/> ARGB32 default_color; }ASVectorPalette; <br/>
</p>
<p> <br/> libAfterImage/asimage/ASImageLayer</p> <h2>NAMEASImageLayer</h2>
<p>specifies parameters of the image superimposition.</p>
 <h2>DESCRIPTION</h2><p>libAfterImage allows for simultaneous superimposition (overlaying) of arbitrary number of images. To facilitate this ASImageLayer structure has been created in order to specify parameters of each image participating in overlaying operation. Images need not to be exact same size. For each image its position on destination is specified via dst_x and dst_y data members. Each image maybe tiled and clipped to fit into rectangle specified by clip_x, clip_y, clip_width, clip_height ( in image coordinates - not destination ). If image is missing, then area specified by dst_x, dst_y, clip_width, clip_height will be filled with solid_color. Entire image will be tinted using tint parameter prior to overlaying. Bevel specified by bevel member will be drawn over image prior to overlaying. Specific overlay method has to be specified. merge_scanlines method is pointer to a function, that accepts 2 ASScanlines as arguments and performs overlaying of first one with the second one. There are 15 different merge_scanline methods implemented in libAfterImage, including alpha-blending, tinting, averaging, HSV and HSL colorspace operations, etc. <br/>
</p>
 <h2>NOTES</h2><p>ASImageLayer s could be organized into chains using next pointers. Since there could be a need to rearrange layers and maybe bypass some layers - we need to provide for flexibility, while at the same time allowing for simplicity of arrays. As the result next pointers could be used to link together continuous arrays of layer, like so : array1: [layer1(next==NULL)][layer2(next!=NULL)] <br/> ____________________________| <br/> V array2: [layer3(next==NULL)][layer4(next==NULL)][layer5(next!=NULL)] <br/> ________________________________________________| <br/> V array3: [layer6(next==NULL)][layer7(next==layer7)] <br/> ^______|</p>
<p>While iterating through such a list we check for two conditions - exceeding count of layers and layer pointing to self. When any of that is met - we stopping iteration. <br/>
</p>
 <h2>SEE ALSO</h2><p>merge_layers() blender.h <br/>
</p>
 <h2>SOURCE</h2><p> <br/> typedef struct ASImageLayer { <br/> ASImage *im; <br/> ARGB32 solid_color ; /* If im == NULL, then fill <br/> * the area with this color. */</p>
<p> <br/> int dst_x, dst_y; /* placement in overall <br/> * composition */</p>
<p> <br/> /* clip area could be partially outside of the image - <br/> * image gets tiled in it */ <br/> int clip_x, clip_y; <br/> unsigned int clip_width, clip_height;</p>
<p> <br/> ARGB32 tint ; /* if 0 - no tint */ <br/> struct ASImageBevel *bevel ; /* border to wrap layer with <br/> * (for buttons, etc.)*/</p>
<p> <br/> /* if image is clipped then we need to specify offsets of bevel as <br/> * related to clipped rectangle. Normally it should be : <br/> * 0, 0, im-&gt;width, im-&gt;height. And if width/height left 0 - it will <br/> * default to this values. Note that clipped image MUST be entirely <br/> * inside the bevel rectangle. !!!*/ <br/> int bevel_x, bevel_y; <br/> unsigned int bevel_width, bevel_height;</p>
<p> <br/> int merge_mode ; /* reserved for future use */ <br/> merge_scanlines_func merge_scanlines ; /* overlay method */ <br/> struct ASImageLayer *next; /* optional pointer to next <br/> * layer. If it points to <br/> * itself - then end of the <br/> * chain.*/ <br/> void *data; /* hook to hung data on */ }ASImageLayer; <br/>
</p>
<p> <br/> libAfterImage/asimage/GRADIENT_TYPE_flags</p> <h2>FUNCTION</h2><p>Combination of this flags defines the way gradient is rendered. <br/>
</p>
 <h2>NAMEGRADIENT_TYPE_DIAG</h2>
<p>when set it will cause gradient's direction to be rotated by 45 degrees GRADIENT_TYPE_ORIENTATION will cause gradient direction to be rotated by 90 degrees. When combined with GRADIENT_TYPE_DIAG - rotates gradient direction by 135 degrees.</p>
 <h2>SOURCE</h2><p> <br/> #define GRADIENT_TYPE_DIAG (0x01&lt;&lt;0) #define GRADIENT_TYPE_ORIENTATION (0x01&lt;&lt;1) #define GRADIENT_TYPE_MASK (GRADIENT_TYPE_ORIENTATION| \ <br/> GRADIENT_TYPE_DIAG) <br/>
</p>
<p> <br/> libAfterImage/asimage/GRADIENT_TYPE</p> <h2>FUNCTION</h2><p>This are named combinations of above flags to define type of gradient. <br/>
</p>
 <h2>NAMEGRADIENT_Left2Right</h2>
<p>normal left-to-right gradient. GRADIENT_TopLeft2BottomRight diagonal top-left to bottom-right. GRADIENT_Top2Bottom vertical top to bottom gradient. GRADIENT_BottomLeft2TopRight diagonal bottom-left to top-right.</p>
 <h2>SOURCE</h2><p> <br/> #define GRADIENT_Left2Right 0 #define GRADIENT_TopLeft2BottomRight GRADIENT_TYPE_DIAG #define GRADIENT_Top2Bottom GRADIENT_TYPE_ORIENTATION #define GRADIENT_BottomLeft2TopRight (GRADIENT_TYPE_DIAG| \ <br/> GRADIENT_TYPE_ORIENTATION) <br/>
</p>
<p> <br/> libAfterImage/ASGradient</p> <h2>NAMEASGradient</h2>
<p>describes how gradient is to be drawn.</p>
 <h2>DESCRIPTION</h2><p>libAfterImage includes functionality to draw multipoint gradients in 4 different directions left-&gt;right, top-&gt;bottom and diagonal lefttop-&gt;rightbottom and bottomleft-&gt;topright. Each gradient described by type, number of colors (or anchor points), ARGB values for each color and offsets of each point from the beginning of gradient in fractions of entire length. There should be at least 2 anchor points. very first point should have offset of 0. and last point should have offset of 1. Gradients are drawn in ARGB colorspace, so it is possible to have semitransparent gradients. <br/>
</p>
 <h2>SEE ALSO</h2><p>make_gradient() <br/>
</p>
 <h2>SOURCE</h2><p> <br/> typedef struct ASGradient { <br/> int type; /* see GRADIENT_TYPE above */</p>
<p> <br/> int npoints; /* number of anchor points */ <br/> ARGB32 *color; /* ARGB color values for each anchor point*/ <br/> double *offset; /* offset of each point from the beginning in <br/> * fractions of entire length */ }ASGradient; <br/>
</p>
<p> <br/> libAfterImage/asimage/flip</p> <h2>FUNCTION</h2><p>This are flags that define rotation angle. <br/>
</p>
 <h2>NAMEFLIP_VERTICAL</h2>
<p>defines rotation of 90 degrees counterclockwise. FLIP_UPSIDEDOWN defines rotation of 180 degrees counterclockwise. combined they define rotation of 270 degrees counterclockwise.</p>
 <h2>SOURCE</h2><p> <br/> #define FLIP_VERTICAL (0x01&lt;&lt;0) #define FLIP_UPSIDEDOWN (0x01&lt;&lt;1) #define FLIP_MASK (FLIP_UPSIDEDOWN|FLIP_VERTICAL) <br/>
</p>
<p> <br/> libAfterImage/asimage/flip_gradient()</p> <h2>NAMEflip_gradient()</h2>
<p>- rotates gradient in 90 degree increments.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ASGradient *flip_gradient( ASGradient *orig, int flip );</code></pre><h2>INPUTS</h2>
<dl> 
<dt>orig</dt> 
<dd>- pointer to original ASGradient structure to be rotated.</dd> 
<dt>flip</dt> 
<dd>- value defining desired rotation.  </dd>
</dl> <h2>RETURN VALUE</h2><p>Same as original gradient if flip is 0. New gradient structure in any other case. <br/>
</p>
 <h2>DESCRIPTION</h2><p>Rotates ( flips ) gradient data in 90 degree increments. When needed order of points is reversed. <br/> libAfterImage/asimage/tint</p> <h2>FUNCTION</h2><p>We use 32 bit ARGB values to define how tinting should be done. The formula for tinting particular channel data goes like that: tinted_data = (image_data * tint)/128 So if tint channel value is greater then 127 - same channel will be brighter in destination image; if it is lower then 127 - same channel will be darker in destination image. Tint channel value of 127 ( or 0x7F hex ) does not change anything. Alpha channel is tinted as well, allowing for creation of semitransparent images. Calculations are performed in 24.8 format - with 8 bit precision. Result is saturated to avoid overflow, and precision is carried over to next pixel ( error diffusion ), when con verting 24.8 to 8 bit format. <br/>
</p>
 <h2>NAMETINT_NONE</h2>
<p>special value that disables tinting TINT_LEAVE_SAME also disables tinting.</p>
 <h2>SOURCE</h2><p> <br/> #define TINT_NONE 0 #define TINT_LEAVE_SAME (0x7F7F7F7F) #define TINT_HALF_DARKER (0x3F3F3F3F) #define TINT_HALF_BRIGHTER (0xCFCFCFCF) #define TINT_RED (0x7F7F0000) #define TINT_GREEN (0x7F007F00) #define TINT_BLUE (0x7F00007F) <br/>
</p>
<p> <br/> libAfterImage/asimage/compression</p> <h2>FUNCTION</h2><p>Defines the level of compression to attempt on ASImage scanlines. <br/>
</p>
 <h2>NAMEASIM_COMPRESSION_NONE</h2>
<p>defined as 0 - disables compression. ASIM_COMPRESSION_FULL defined as 100 - highest compression level. Anything in between 0 and 100 will cause only part of the scanline to be compressed. This is obsolete. Now all images are compressed if possible. libAfterImage/asimage/asimage_init()</p> <h2>NAMEasimage_init()</h2>
<p>frees datamembers of the supplied ASImage structure, and initializes it to all 0.</p>
 <h2>SYNOPSIS</h2><p>void asimage_init (ASImage * im, Bool free_resources); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>- pointer to valid ASImage structure</dd> 
<dt>free_resources</dt> 
<dd>- if True will make function attempt to free all non-NULL pointers. libAfterImage/asimage/flush_asimage_cache()</dd>
</dl> <h2>NAMEflush_asimage_cache()</h2>
<p>destroys XImage and mask XImage kept from previous conversions to/from X Pixmap.</p>
 <h2>SYNOPSIS</h2><p>void flush_asimage_cache (ASImage * im ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>- pointer to valid ASImage structure libAfterImage/asimage/asimage_start()</dd>
</dl> <h2>NAMEasimage_start()</h2>
<p>Allocates memory needed to store scanline of the image of supplied size. Assigns all the data members valid values. Makes sure that ASImage structure is ready to store image data.</p>
 <h2>SYNOPSIS</h2><p>void asimage_start (ASImage * im, unsigned int width, <br/> unsigned int height, <br/> unsigned int compression); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>- pointer to valid ASImage structure</dd> 
<dt>width</dt> 
<dd>- width of the image</dd> 
<dt>height</dt> 
<dd>- height of the image</dd> 
<dt>compression</dt> 
<dd>- level of compression to perform on image data. compression has to be in range of 0-100 with 100 signifying highest level of compression.  </dd>
</dl> <h2>NOTES</h2><p>In order to resize ASImage structure after asimage_start() has been called, asimage_init() must be invoked to free all the memory, and then asimage_start() has to be called with new dimensions. <br/> libAfterImage/asimage/create_asimage()</p> <h2>NAMEcreate_asimage()</h2>
<p>Performs memory allocation for the new ASImage structure, as well as initialization of allocated structure based on supplied parameters.</p>
 <h2>SYNOPSIS</h2><p>ASImage *create_asimage( unsigned int width, <br/> unsigned int height, <br/> unsigned int compression); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>width</dt> 
<dd>- desired image width</dd> 
<dt>height</dt> 
<dd>- desired image height</dd> 
<dt>compression</dt> 
<dd>- compression level in new ASImage( see asimage_start() for more ).  </dd>
</dl> <h2>RETURN VALUE</h2><p>Pointer to newly allocated and initialized ASImage structure on Success. NULL in case of any kind of error - that should never happen. <br/> libAfterImage/asimage/clone_asimage()</p>  <h2>SYNOPSIS</h2><p>ASImage *clone_asimage(ASImage *src, ASFlagType filter ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>src</dt> 
<dd>- original ASImage.</dd> 
<dt>filter</dt> 
<dd>- bitmask of channels to be copied from one image to another.  </dd>
</dl> <h2>RETURN VALUE</h2><p>New ASImage, as a copy of original image. <br/>
</p>
 <h2>DESCRIPTION</h2><p>Creates exact clone of the original ASImage, with same compression, back_color and rest of the attributes. Only ASImage data will be carried over. Any attached alternative forms of images (XImages, etc.) will not be copied. Any channel with unset bit in filter will not be copied. Image name, ASImageManager and ref_count will not be copied - use store_asimage() afterwards and make sure you use different name, to avoid clashes with original image. <br/> libAfterImage/asimage/destroy_asimage()</p> <h2>NAMEdestroy_asimage()</h2>
<p>frees all the memory allocated for specified ASImage.</p>
 <h2>SYNOPSIS</h2><p>void destroy_asimage( ASImage **im ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>- pointer to valid ASImage structure.  </dd>
</dl> <h2>NOTES</h2><p>If there was XImage attached to it - it will be deallocated as well. <br/>
</p>
 <h2>EXAMPLE</h2><p>asview.c: ASView.5 <br/> libAfterImage/asimage/asimage_replace()</p> <h2>NAMEasimage_replace()</h2>
<p>will replace ASImage's data using data from another ASImage</p>
 <h2>SYNOPSIS</h2><p>Bool asimage_replace (ASImage *im, ASImage *from); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>- pointer to valid ASImage structure.</dd> 
<dt>from</dt> 
<dd>- pointer to ASImage from which to take the data.  </dd>
</dl> <h2>NOTES</h2><p>this function updates image without reallocating structure itself, which means that all pointers to it will still be valid. If that function succeeds - [from] ASImage will become unusable and should be deallocated using free() call. <br/> libAfterImage/asimage/set_asimage_vector()</p> <h2>NAMEset_asimage_vector()</h2>
<p>This function replaces contents of the vector member of ASImage structure with new double precision data.</p>
 <h2>SYNOPSIS</h2><p>set_asimage_vector( ASImage *im, register double *vector ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>- pointer to valid ASImage structure.</dd> 
<dt>vector</dt> 
<dd>- scientific data to attach to the image.  </dd>
</dl> <h2>NOTES</h2><p>Data must have size of width*height ahere width and height are size of the ASImage. <br/> libAfterImage/asimage/vectorize_asimage()</p> <h2>NAMEvectorize_asimage()</h2>
<p>This function replaces contents of the vector member of ASImage structure with new double precision data, generated from native ARGB32 image contents. Color palette is generated by indexing color values using max_colors, dither and opaque_threshold parameters.</p>
 <h2>SYNOPSIS</h2><p>ASVectorPalette* vectorize_asimage( ASImage *im, <br/> unsigned int max_colors, <br/> unsigned int dither, <br/> int opaque_threshold ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>- pointer to valid ASImage structure.</dd> 
<dt>max_colors</dt> 
<dd>- maximum size of the colormap.</dd> 
<dt>dither</dt> 
<dd>- number of bits to strip off the color data ( 0...7 )</dd> 
<dt>opaque_threshold</dt> 
<dd>- alpha channel threshold at which pixel should be treated as opaque  </dd>
</dl> <h2>RETURN VALUE</h2><p>pointer to the ASVectorPalette structure that could be used for reverse conversion from double values to ARGB32. <br/>
</p>
 <h2>NOTES</h2><p>alt.vector member of the supplied ASImage will be replaced and will contain WIDTHxHEIGHT double values representing generated scientific data. <br/> libAfterImage/asimage/create_image_manager()</p> <h2>NAMEcreate_image_manager()</h2>
<p>create ASImage management and reference counting object.</p>
 <h2>SYNOPSIS</h2><p>ASImageManager *create_image_manager( ASImageManager *reusable_memory, <br/> double gamma, ... ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>reusable_memory</dt> 
<dd>- optional pointer to a block of memory to be used to store ASImageManager object.</dd> 
<dt>double</dt> 
<dd>gamma - value of gamma correction to be used while loading images from files.</dd> 
<dt>...</dt> 
<dd>- NULL terminated list of up to 8 PATH strings to list locations at which images could be found.  </dd>
</dl> <h2>DESCRIPTION</h2><p>Creates ASImageManager object in memory and initializes it with requested gamma value and PATH list. This Object will contain a hash table referencing all the loaded images. When such object is used while loading images from the file - gamma and PATH values will be used, so that all the loaded and referenced images will have same parameters. File name will be used as the image name, and if same file is attempted to be loaded again - instead reference will be incremented, and previously loaded image will be retyrned. All the images stored in ASImageManager's table will contain a back pointer to it, and they must be deallocated only by calling release_asimage(). destroy_asimage() will refuse to deallocate such an image. <br/> libAfterImage/asimage/destroy_image_manager()</p> <h2>NAMEdestroy_image_manager()</h2>
<p>destroy management obejct.</p>
 <h2>SYNOPSIS</h2><p>void destroy_image_manager( struct ASImageManager *imman, <br/> Bool reusable ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>imman</dt> 
<dd>- pointer to ASImageManager object to be deallocated</dd> 
<dt>reusable</dt> 
<dd>- if True, then memory that holds object itself will not be deallocated. Useful when object is created on stack.  </dd>
</dl> <h2>DESCRIPTION</h2><p>Destroys all the referenced images, PATH values and if reusable is False, also deallocates object's memory. <br/> libAfterImage/asimage/store_asimage()</p> <h2>NAMEstore_asimage()</h2>
<p>add ASImage to the reference.</p>
 <h2>SYNOPSIS</h2><p>Bool store_asimage( ASImageManager* imageman, ASImage *im, <br/> const char *name ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>imageman</dt> 
<dd>- pointer to valid ASImageManager object.</dd> 
<dt>im</dt> 
<dd>- pointer to the image to be stored.</dd> 
<dt>name</dt> 
<dd>- unique name of the image.  </dd>
</dl> <h2>DESCRIPTION</h2><p>Adds specifyed image to the ASImageManager's list of referenced images. Stored ASImage could be deallocated only by release_asimage(), or when ASImageManager object itself is destroyed. <br/> libAfterImage/asimage/relocate_asimage()</p> <h2>NAMErelocate_asimage()</h2>
<p>relocate ASImage into a different image manager.</p>
 <h2>SYNOPSIS</h2><p>void relocate_asimage( ASImageManager* to_imageman, ASImage *im ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>to_imageman</dt> 
<dd>- pointer to valid ASImageManager object.</dd> 
<dt>im</dt> 
<dd>- pointer to the image to be stored.  </dd>
</dl> <h2>DESCRIPTION</h2><p>Moves image from one ASImageManager's list of referenced images into another ASImageManager. Reference count will be kept the same. <br/> libAfterImage/asimage/fetch_asimage()</p> <h2>NAMEfetch_asimage()</h2>
<p>query_asimage()</p>

 <h2>SYNOPSIS</h2><p>ASImage *fetch_asimage( ASImageManager* imageman, const char *name ); ASImage *query_asimage( ASImageManager* imageman, const char *name ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>imageman</dt> 
<dd>- pointer to valid ASImageManager object.</dd> 
<dt>name</dt> 
<dd>- unique name of the image.  </dd>
</dl> <h2>DESCRIPTION</h2><p>Looks for image with the name in ASImageManager's list and if found, returns pointer to it. Note that query_asimage() does not increment reference count, while fetch_asimage() does. Therefore if fetch_asimage() is used - release_asimage() should be called , when image is no longer in use. <br/> libAfterImage/asimage/dup_asimage()</p> <h2>NAMEdup_asimage()</h2>
<p>increment reference count of stored ASImage.</p>
 <h2>SYNOPSIS</h2><p>ASImage *dup_asimage( ASImage* im ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>- pointer to already referenced image. libAfterImage/asimage/release_asimage()</dd>
</dl> <h2>NAMErelease_asimage()</h2>
<p>decrement reference count for given ASImage. release_asimage_by_name() decrement reference count for ASImage identifyed by its name.</p>
 <h2>SYNOPSIS</h2><p>int release_asimage( ASImage *im ); int release_asimage_by_name( ASImageManager *imman, char *name ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>- pointer to already referenced image.</dd> 
<dt>imageman</dt> 
<dd>- pointer to valid ASImageManager object.</dd> 
<dt>name</dt> 
<dd>- unique name of the image.  </dd>
</dl> <h2>DESCRIPTION</h2><p>Decrements reference count on the ASImage object and destroys it if reference count is below zero. <br/> libAfterImage/asimage/forget_asimage()</p> <h2>NAMEforget_asimage()</h2>
<p>remove ASImage from ASImageManager's hash by pointer. forget_asimage_name() remove ASImage from ASImageManager's hash by its name.</p>
 <h2>SYNOPSIS</h2><p>void forget_asimage( ASImage *im ); void forget_asimage_name( ASImageManager *imman, const char *name ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>pointer to already referenced image.</dd> 
<dt>imageman</dt> 
<dd>pointer to valid ASImageManager object.</dd> 
<dt>name</dt> 
<dd>unique name of the image. libAfterImage/safe_asimage_destroy()</dd>
</dl> <h2>NAMEsafe_asimage_destroy()</h2>
<p>either release or destroy asimage, checking if it is attached to ASImageManager.</p>
 <h2>SYNOPSIS</h2><p>int safe_asimage_destroy( ASImage *im ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>pointer to and ASImage structure. libAfterImage/print_asimage_manager()</dd>
</dl> <h2>NAMEprint_asimage_manager()</h2>
<p>prints list of images referenced in given ASImageManager structure. libAfterImage/asimage/destroy_asgradient()</p> <h2>NAMEdestroy_asgradient()</h2>
<p>- destroy ASGradient structure, deallocating all associated memory libAfterImage/asimage/init_image_layers()</p> <h2>NAMEinit_image_layers()</h2>
<p>- initialize set of ASImageLayer structures.</p>
 <h2>SYNOPSIS</h2><p>void init_image_layers( register ASImageLayer *l, int count ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>l</dt> 
<dd>- pointer to valid ASImageLayer structure.</dd> 
<dt>count</dt> 
<dd>- number of elements to initialize.  </dd>
</dl> <h2>DESCRIPTION</h2><p>Initializes array on ASImageLayer structures to sensible defaults. Basically - all zeros and merge_scanlines == alphablend_scanlines. <br/> libAfterImage/asimage/create_image_layers()</p> <h2>NAMEcreate_image_layers()</h2>
<p>- allocate and initialize set of ASImageLayer's.</p>
 <h2>SYNOPSIS</h2><p>ASImageLayer *create_image_layers( int count ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>count</dt> 
<dd>- number of ASImageLayer structures in allocated array.  </dd>
</dl> <h2>RETURN VALUE</h2><p>Pointer to newly allocated and initialized array of ASImageLayer structures on Success. NULL in case of any kind of error - that should never happen. <br/>
</p>
 <h2>DESCRIPTION</h2><p>Performs memory allocation for the new array of ASImageLayer structures, as well as initialization of allocated structure to sensible defaults - merge_func will be set to alphablend_scanlines. <br/> libAfterImage/asimage/destroy_image_layers()</p> <h2>NAMEdestroy_image_layers()</h2>
<p>- destroy set of ASImageLayer structures.</p>
 <h2>SYNOPSIS</h2><p>void destroy_image_layers( register ASImageLayer *l, <br/> int count, <br/> Bool reusable ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>l</dt> 
<dd>- pointer to pointer to valid array of ASImageLayer structures.</dd> 
<dt>count</dt> 
<dd>- number of structures in array.</dd> 
<dt>reusable</dt> 
<dd>- if True - then array itself will not be deallocates - which is usable when it was allocated on stack.  </dd>
</dl> <h2>DESCRIPTION</h2><p>frees all the memory allocated for specified array of ASImageLayer s. If there was ASImage and/or ASImageBevel attached to it - it will be deallocated as well. <br/> libAfterImage/asimage/asimage_add_line()</p>  <h2>SYNOPSIS</h2><p>size_t asimage_add_line ( ASImage * im, ColorPart color, <br/> CARD32 * data, unsigned int y); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>- pointer to valid ASImage structure</dd> 
<dt>color</dt> 
<dd>- color channel's number</dd> 
<dt>data</dt> 
<dd>- raw channel data of 32 bits per pixel - only lowest 8 bits gets encoded.</dd> 
<dt>y</dt> 
<dd>- image row starting with 0  </dd>
</dl> <h2>RETURN VALUE</h2><p>asimage_add_line() return size of the encoded channel scanline in bytes. On failure it will return 0. <br/>
</p>
 <h2>DESCRIPTION</h2><p>Encodes raw data of the single channel into ASImage channel scanline. based on compression level selected for this ASImage all or part of the scanline will be RLE encoded. <br/> libAfterImage/asimage/asimage_add_line_mono()</p>  <h2>SYNOPSIS</h2><p>size_t asimage_add_line_mono ( ASImage * im, ColorPart color, <br/> CARD8 value, unsigned int y); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>- pointer to valid ASImage structure</dd> 
<dt>color</dt> 
<dd>- color channel's number</dd> 
<dt>value</dt> 
<dd>- value for the channel</dd> 
<dt>y</dt> 
<dd>- image row starting with 0  </dd>
</dl> <h2>RETURN VALUE</h2><p>asimage_add_line_mono() return size of the encoded channel scanline in bytes. On failure it will return 0. <br/>
</p>
 <h2>DESCRIPTION</h2><p>encodes ASImage channel scanline to have same color components value in every pixel. Useful for vertical gradients for example. <br/> libAfterImage/asimage/get_asimage_chanmask()</p>  <h2>SYNOPSIS</h2><p>ASFlagType get_asimage_chanmask( ASImage *im); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>- valid ASImage object.  </dd>
</dl> <h2>DESCRIPTION</h2><p>goes throu all the scanlines of the ASImage and toggles bits representing those components that have at least some data. <br/> libAfterImage/asimage/move_asimage_channel()</p>  <h2>SYNOPSIS</h2><p>void move_asimage_channel( ASImage *dst, int channel_dst, <br/> ASImage *src, int channel_src ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>dst</dt> 
<dd>- ASImage which will have its channel substituted;</dd> 
<dt>channel_dst</dt> 
<dd>- what channel to move data to;</dd> 
<dt>src</dt> 
<dd>- ASImage which will donate its channel to dst;</dd> 
<dt>channel_src</dt> 
<dd>- what source image channel to move data from.  </dd>
</dl> <h2>DESCRIPTION</h2><p>MOves channel data from one ASImage to another, while discarding what was already in destination's channel. <br/>
</p>
 <h2>NOTES</h2><p>Source image (donor) will loose its channel data, as it will be moved to destination ASImage. Also there is a condition that both images must be of the same width - otherwise function returns without doing anything. If height is different - the minimum of two will be used. <br/> libAfterImage/asimage/copy_asimage_channel()</p>  <h2>SYNOPSIS</h2><p>void copy_asimage_channel( ASImage *dst, int channel_dst, <br/> ASImage *src, int channel_src ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>dst</dt> 
<dd>- ASImage which will have its channel substituted;</dd> 
<dt>channel_dst</dt> 
<dd>- what channel to copy data to;</dd> 
<dt>src</dt> 
<dd>- ASImage which will donate its channel to dst;</dd> 
<dt>channel_src</dt> 
<dd>- what source image channel to copy data from.  </dd>
</dl> <h2>DESCRIPTION</h2><p>Same as move_asimage_channel() but makes copy of channel's data instead of simply moving it from one image to another. <br/> libAfterImage/asimage/copy_asimage_lines()</p>  <h2>SYNOPSIS</h2><p>void copy_asimage_lines( ASImage *dst, unsigned int offset_dst, <br/> ASImage *src, unsigned int offset_src, <br/> unsigned int nlines, ASFlagType filter ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>dst</dt> 
<dd>- ASImage which will have its channel substituted;</dd> 
<dt>offset_dst</dt> 
<dd>- scanline in destination image to copy to;</dd> 
<dt>src</dt> 
<dd>- ASImage which will donate its channel to dst;</dd> 
<dt>offset_src</dt> 
<dd>- scanline in source image to copy data from;</dd> 
<dt>nlines</dt> 
<dd>- number of scanlines to be copied;</dd> 
<dt>filter</dt> 
<dd>- specifies what channels should be copied.  </dd>
</dl> <h2>DESCRIPTION</h2><p>Makes copy of scanline data for continuos set of scanlines, affecting only those channels marked in filter. NOTE Images must be of the same width. <br/> libAfterImage/asimage/verbosity</p> <h2>FUNCTION</h2><p>This are flags that define what should be printed by asimage_print_line(): <br/> VRB_LINE_SUMMARY - print only summary for each scanline <br/> VRB_LINE_CONTENT - print summary and data for each scanline <br/> VRB_CTRL_EXPLAIN - print summary, data and control codes for each <br/> scanline <br/>
</p>
 <h2>SOURCE</h2><p> <br/> #define VRB_LINE_SUMMARY (0x01&lt;&lt;0) #define VRB_LINE_CONTENT (0x01&lt;&lt;1) #define VRB_CTRL_EXPLAIN (0x01&lt;&lt;2) #define VRB_EVERYTHING (VRB_LINE_SUMMARY|VRB_CTRL_EXPLAIN| \ <br/> VRB_LINE_CONTENT) <br/>
</p>
<p> <br/> libAfterImage/asimage/asimage_print_line()</p>  <h2>SYNOPSIS</h2><p> unsigned int asimage_print_line ( ASImage * im, ColorPart color, <br/> unsigned int y, <br/> unsigned long verbosity); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>im</dt> 
<dd>- pointer to valid ASImage structure</dd> 
<dt>color</dt> 
<dd>- color channel's number</dd> 
<dt>y</dt> 
<dd>- image row starting with 0</dd> 
<dt>verbosity</dt> 
<dd>- verbosity level - any combination of flags is allowed  </dd>
</dl> <h2>RETURN VALUE</h2><p>amount of memory used by this particular channel of specified scanline. <br/>
</p>
 <h2>DESCRIPTION</h2><p>asimage_print_line() prints data stored in specified image scanline channel. That may include simple summary of how much memory is used, actual visible data, and/or RLE control codes. That helps one to see how effectively data is encoded.</p>
<p>Useful mostly for debugging purposes. <br/> libAfterImage/asimage/get_asimage_channel_rects()</p> <h2>NAMEget_asimage_channel_rects()</h2>
<p>- translate image into a list of rectangles.</p>
 <h2>SYNOPSIS</h2><p>XRectangle* <br/> get_asimage_channel_rects( ASImage *src, int channel, <br/> unsigned int threshold, <br/> unsigned int *rects_count_ret ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>src</dt> 
<dd>- ASImage which will donate its channel to dst;</dd> 
<dt>channel</dt> 
<dd>- what source image channel to copy data from;</dd> 
<dt>threshold</dt> 
<dd>- threshold to compare channel values against;</dd> 
<dt>rects_count_ret</dt> 
<dd>- returns count of generated rectangles.  </dd>
</dl> <h2>DESCRIPTION</h2><p>This function will translate contents of selected channel (usually alpha) into a list of rectangles, ecompasing regions with values above the threshold. This is useful to generate shape of the window to be used with X Shape extension. <br/>
</p>
