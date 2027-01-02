---
title: "Imager::APIRef(3)"
name: "imager-apiref"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-apiref/"
description: "Imager::APIRef – Imager's C API - reference."
---

<p>Imager::APIRef – Imager's C API - reference.</p> <h2>SYNOPSIS</h2>
<pre><code>  i_color color;
  color.rgba.r = 255; color.rgba.g = 0; color.rgba.b = 255;
  double x[] = { ... };
  double y[] = { ... };
  i_polygon_t poly;
  poly.count = sizeof(x) / sizeof(*x);
  poly.x = x;
  poly.y = y;
  # Blit tools
  # Data Types
  i_img *img;
  i_color black;
  black.rgba.r = black.rgba.g = black.rgba.b = black.rgba.a = 0;
  i_fill_t *fill;
  i_img_dim x, y;
  i_img_dim_u limit;
  printf("left %" i_DF "\n", i_DFc(x));
  printf("point (" i_DFp ")\n", i_DFcp(x, y));
  # Drawing
  i_arc(im, 50, 50, 20, 45, 135, &amp;color);
  i_arc_cfill(im, 50, 50, 35, 90, 135, fill);
  i_arc_aa(im, 50, 50, 35, 90, 135, &amp;color);
  i_arc_aa_cfill(im, 50, 50, 35, 90, 135, fill);
  i_circle_aa(im, 50, 50, 45, &amp;color);
  i_box(im, 0, 0, im-&gt;xsize-1, im-&gt;ysize-1, &amp;color).
  i_box_filled(im, 0, 0, im-&gt;xsize-1, im-&gt;ysize-1, &amp;color);
  i_box_cfill(im, 0, 0, im-&gt;xsize-1, im-&gt;ysize-1, fill);
  i_flood_fill(im, 50, 50, &amp;color);
  i_flood_cfill(im, 50, 50, fill);
  i_flood_fill_border(im, 50, 50, &amp;color, &amp;border);
  i_flood_cfill_border(im, 50, 50, fill, border);
  i_poly_poly_aa(im, 1, &amp;poly, mode, color);
  i_poly_aa_m(im, count, x, y, mode, color);
  i_poly_poly_aa_cfill(im, 1, &amp;poly, mode, fill);
  i_poly_aa_cfill(im, count, x, y, mode, fill);
  # Error handling
  im_clear_error(aIMCTX);
  i_clear_error();
  i_push_error(0, "Yep, it's broken");
  i_push_error(errno, "Error writing");
  im_push_error(aIMCTX, 0, "Something is wrong");
  va_args args;
  va_start(args, lastarg);
  im_push_errorvf(ctx, code, format, args);
  i_push_errorf(errno, "Cannot open file %s: %d", filename, errno);
  im_push_errorf(aIMCTX, errno, "Cannot open file %s: %d", filename, errno);
  # Files
  im_set_image_file_limits(aIMCTX, 500, 500, 1000000);
  i_set_image_file_limits(500, 500, 1000000);
  im_get_image_file_limits(aIMCTX, &amp;width, &amp;height, &amp;bytes)
  i_get_image_file_limits(&amp;width, &amp;height, &amp;bytes)
  im_int_check_image_file_limits(aIMCTX, width, height, channels, sizeof(i_sample_t))
  i_int_check_image_file_limits(width, height, channels, sizeof(i_sample_t))
  # Fills
  i_fill_t *fill = i_new_fill_solidf(&amp;fcolor, combine);
  i_fill_t *fill = i_new_fill_solid(&amp;color, combine);
  i_fill_t *fill = i_new_fill_hatch(&amp;fg_color, &amp;bg_color, combine, hatch, custom_hatch, dx, dy);
  i_fill_t *fill = i_new_fill_hatchf(&amp;fg_fcolor, &amp;bg_fcolor, combine, hatch, custom_hatch, dx, dy);
  i_fill_t *fill = i_new_fill_image(src_img, matrix, x_offset, y_offset, combine);
  fill = i_new_fill_fount(0, 0, 100, 100, i_ft_linear, i_ft_linear, 
                          i_fr_triangle, 0, i_fts_grid, 9, 1, segs);
  i_fill_destroy(fill);
  # I/O Layers
  ssize_t count = i_io_peekn(ig, buffer, sizeof(buffer));
  ssize_t result = i_io_write(io, buffer, size)
  char buffer[BUFSIZ]
  ssize_t len = i_io_gets(buffer, sizeof(buffer), '\n');
  io_glue_destroy(ig);
  # Image
  # Image creation/destruction
  i_img *img = i_sametype(src, width, height);
  i_img *img = i_sametype_chans(src, width, height, channels);
  i_img *img = im_img_16_new(aIMCTX, width, height, channels);
  i_img *img = i_img_16_new(width, height, channels);
  i_img *img = im_img_8_new(aIMCTX, width, height, channels);
  i_img *img = i_img_8_new(width, height, channels);
  i_img *img = im_img_double_new(aIMCTX, width, height, channels);
  i_img *img = i_img_double_new(width, height, channels);
  i_img *img = im_img_pal_new(aIMCTX, width, height, channels, max_palette_size)
  i_img *img = i_img_pal_new(width, height, channels, max_palette_size)
  i_img_destroy(img)
  # Image Implementation
  i_img *im = im_img_alloc(aIMCTX);
  i_img *im = i_img_alloc();
  im_img_init(aIMCTX, im);
  i_img_init(im);
  # Image Information
  // only channel 0 writable 
  i_img_setmask(img, 0x01);
  int mask = i_img_getmask(img);
  int channels = i_img_getchannels(img);
  i_img_dim width = i_img_get_width(im);
  i_img_dim height = i_img_get_height(im);
  i_color_model_t cm = i_img_color_model(im);
  int alpha_channel;
  int has_alpha = i_img_alpha_channel(im, &amp;alpha_channel);
  int color_channels = i_img_color_channels(im);
  # Image quantization
  # Logging
  # mutex
  i_mutex_t mutex;
  # Mutex functions
  i_mutex_t m = i_mutex_new();
  i_mutex_destroy(m);
  i_mutex_lock(m);
  i_mutex_unlock(m);
  # Paletted images
  # Tags
  i_tags_set(&amp;img-&gt;tags, "i_comment", -1);
  i_tags_setn(&amp;img-&gt;tags, "i_xres", 204);
  i_tags_setn(&amp;img-&gt;tags, "i_yres", 196);</code></pre><h2>DESCRIPTION</h2> <h3>Blit tools</h3>
<dl> 
<dt>i_render_color(r, x, y, width, source, color)</dt> 
<dd>Render the given color with the coverage specified by &quot;source[0]&quot; to &quot;source[width-1]&quot;. <p>Renders in normal combine mode.</p> </dd> 
<dt>i_render_delete(r)</dt> 
<dd>Release an &quot;i_render&quot; object.</dd> 
<dt>i_render_fill(r, x, y, width, source, fill)</dt> 
<dd>Render the given fill with the coverage in &quot;source[0]&quot; through &quot;source[width-1]&quot;.</dd> 
<dt>i_render_line(r, x, y, width, source, fill)</dt> 
<dd>Render the given fill with the coverage in &quot;source[0]&quot; through &quot;source[width-1]&quot;.</dd> 
<dt>i_render_linef(r, x, y, width, source, fill)</dt> 
<dd>Render the given fill with the coverage in &quot;source[0]&quot; through &quot;source[width-1]&quot;.</dd> 
<dt>i_render_new(im, width)</dt> 
<dd>Allocate a new &quot;i_render&quot; object and initialize it.</dd>
</dl> <h3>Data Types</h3>
<dl> 
<dt>i_img</dt> 
<dd> <pre>  i_img *img;
    </pre> <p>This is Imager's image type.</p> <p>It contains the following members:</p> </dd>
</dl> <ul> <li>&quot;channels&quot; - the number of channels in the image</li> <li>&quot;xsize&quot;, &quot;ysize&quot; - the width and height of the image in pixels</li> <li>&quot;bytes&quot; - the number of bytes used to store the image data. Undefined where virtual is non-zero.</li> <li>&quot;ch_mask&quot; - a mask of writable channels. eg. if this is 6 then only channels 1 and 2 are writable. There may be bits set for which there are no channels in the image.</li> <li>&quot;bits&quot; - the number of bits stored per sample. Should be one of i_8_bits, i_16_bits, i_double_bits.</li> <li>&quot;type&quot; - either i_direct_type for direct color images, or i_palette_type for paletted images.</li> <li>&quot;isvirtual&quot; - if zero then this image is-self contained. If non-zero then this image could be an interface to some other implementation.</li> <li>&quot;idata&quot; - the image data. This should not be directly accessed. A new image implementation can use this to store its image data. <b>i_img_destroy()</b> will <b>myfree()</b> this pointer if it's non-null.</li> <li>&quot;tags&quot; - a structure storing the image's tags. This should only be accessed via the i_tags_*() functions.</li> <li>&quot;ext_data&quot; - a pointer for use internal to an image implementation. This should be freed by the image's destroy handler.</li> <li>&quot;im_data&quot; - data internal to Imager. This is initialized by <b>i_img_init()</b>.</li> <li>i_f_ppix, i_f_ppixf, i_f_plin, i_f_plinf, i_f_gpix, i_f_gpixf, i_f_glin, i_f_glinf, i_f_gsamp, i_f_gampf - implementations for each of the required image functions. An image implementation should initialize these between calling <b>i_img_alloc()</b> and <b>i_img_init()</b>.</li> <li>i_f_gpal, i_f_ppal, i_f_addcolors, i_f_getcolors, i_f_colorcount, i_f_maxcolors, i_f_findcolor, i_f_setcolors - implementations for each paletted image function.</li> <li>i_f_destroy - custom image destruction function. This should be used to release memory if necessary.</li> <li>i_f_gsamp_bits - implements <b>i_gsamp_bits()</b> for this image.</li> <li>i_f_psamp_bits - implements <b>i_psamp_bits()</b> for this image.</li> <li>i_f_psamp - implements <b>psamp()</b> for this image.</li> <li>i_f_psampf - implements <b>psamp()</b> for this image.</li> <li>&quot;im_data&quot; - image specific data internal to Imager.</li> <li>&quot;context&quot; - the Imager API context this image belongs to.</li>
</ul> 
<dl> 
<dt>i_color</dt> 
<dd> <pre>  i_color black;
  black.rgba.r = black.rgba.g = black.rgba.b = black.rgba.a = 0;
    </pre> <p>Type for 8-bit/sample color.</p> <p>Samples as per;</p>  <pre>  i_color c;
    </pre> <p>i_color is a union of:</p> </dd>
</dl> <ul> <li>gray - contains a single element gray_color, eg. &quot;c.gray.gray_color&quot;</li> <li>&quot;rgb&quot; - contains three elements &quot;r&quot;, &quot;g&quot;, &quot;b&quot;, eg. &quot;c.rgb.r&quot;</li> <li>&quot;rgba&quot; - contains four elements &quot;r&quot;, &quot;g&quot;, &quot;b&quot;, &quot;a&quot;, eg. &quot;c.rgba.a&quot;</li> <li>&quot;cmyk&quot; - contains four elements &quot;c&quot;, &quot;m&quot;, &quot;y&quot;, &quot;k&quot;, eg. &quot;c.cmyk.y&quot;. Note that Imager never uses CMYK colors except when reading/writing files.</li> <li>channels - an array of four channels, eg &quot;c.channels[2]&quot;.</li>
</ul> 
<dl> 
<dt>i_fcolor</dt> 
<dd>This is the double/sample color type. <p>Its layout exactly corresponds to i_color.</p> </dd> 
<dt>i_fill_t</dt> 
<dd> <pre>  i_fill_t *fill;
    </pre> <p>This is the &quot;abstract&quot; base type for Imager's fill types.</p> <p>Unless you're implementing a new fill type you'll typically treat this as an opaque type.</p> </dd> 
<dt>i_poly_fill_mode_t</dt> 
<dd>Control how polygons are filled. Has the following values:</dd>
</dl> <ul> <li>&quot;i_pfm_evenodd&quot; - simple even-odd fills.</li> <li>&quot;i_pfm_nonzero&quot; - non-zero winding rule fills.</li>
</ul> 
<dl> 
<dt>i_polygon_t</dt> 
<dd>Represents a polygon. Has the following members:</dd>
</dl> <ul> <li>&quot;x&quot;, &quot;y&quot; - arrays of x and y locations of vertices.</li> <li>&quot;count&quot; - the number of entries in the &quot;x&quot; and &quot;y&quot; arrays.</li>
</ul> 
<dl> 
<dt>im_context_t</dt> 
<dd>Imager's per-thread context.</dd> 
<dt>im_slot_t</dt> 
<dd>Represents a slot in the context object.</dd> 
<dt>i_img_dim</dt> 
<dd> <pre>  i_img_dim x, y;
    </pre> <p>A signed integer type that represents an image dimension or ordinate.</p> <p>May be larger than int on some platforms.</p> </dd> 
<dt>i_img_dim_u</dt> 
<dd> <pre>  i_img_dim_u limit;
    </pre> <p>An unsigned variant of &quot;i_img_dim&quot;.</p> </dd> 
<dt>i_color_model_t</dt> 
<dd>Returned by &quot;i_img_color_model(im)&quot; to indicate the color model of the image. <p>An enumerated type with the following possible values:</p> </dd>
</dl> <ul> <li>&quot;icm_unknown&quot; - the image has no usable color data. In future versions of Imager this will be returned in a few limited cases, eg. when the source image is CMYK and the user has requested no color translation is done.</li> <li>&quot;icm_gray&quot; - gray scale with no alpha channel.</li> <li>&quot;icm_gray_alpha&quot; - gray scale with an alpha channel.</li> <li>&quot;icm_rgb&quot; - RGB</li> <li>&quot;icm_rgb_alpha&quot; - RGB with an alpha channel.</li>
</ul> 
<dl> 
<dt>i_DF</dt> 
<dd> <pre>  printf(&quot;left %&quot; i_DF &quot;\n&quot;, i_DFc(x));
    </pre> <p>This is a constant string that can be used with functions like <b>printf()</b> to format i_img_dim values after they're been cast with <b>i_DFc()</b>.</p> <p>Does not include the leading &quot;%&quot;.</p> </dd> 
<dt>i_DFc</dt> 
<dd>Cast an &quot;i_img_dim&quot; value to a type for use with the i_DF format string.</dd> 
<dt>i_DFcp</dt> 
<dd>Casts two &quot;i_img_dim&quot; values for use with the i_DF (or i_DFp) format.</dd> 
<dt>i_DFp</dt> 
<dd> <pre>  printf(&quot;point (&quot; i_DFp &quot;)\n&quot;, i_DFcp(x, y));
    </pre> <p>Format a pair of &quot;i_img_dim&quot; values. This format string <i>does</i> include the leading &quot;%&quot;.</p> </dd>
</dl> <h3>Drawing</h3>
<dl> 
<dt>i_arc(im, x, y, rad, d1, d2, color)</dt> 
<dd> <pre>  i_arc(im, 50, 50, 20, 45, 135, &amp;color);
    </pre> <p>Fills an arc centered at (x,y) with radius <i>rad</i> covering the range of angles in degrees from d1 to d2, with the color.</p> </dd> 
<dt>i_arc_aa(im, x, y, rad, d1, d2, color)</dt> 
<dd> <pre>  i_arc_aa(im, 50, 50, 35, 90, 135, &amp;color);
    </pre> <p>Anti-alias fills an arc centered at (x,y) with radius <i>rad</i> covering the range of angles in degrees from d1 to d2, with the color.</p> </dd> 
<dt>i_arc_aa_cfill(im, x, y, rad, d1, d2, fill)</dt> 
<dd> <pre>  i_arc_aa_cfill(im, 50, 50, 35, 90, 135, fill);
    </pre> <p>Anti-alias fills an arc centered at (x,y) with radius <i>rad</i> covering the range of angles in degrees from d1 to d2, with the fill object.</p> </dd> 
<dt>i_arc_cfill(im, x, y, rad, d1, d2, fill)</dt> 
<dd> <pre>  i_arc_cfill(im, 50, 50, 35, 90, 135, fill);
    </pre> <p>Fills an arc centered at (x,y) with radius <i>rad</i> covering the range of angles in degrees from d1 to d2, with the fill object.</p> </dd> 
<dt>i_box(im, x1, y1, x2, y2, color)</dt> 
<dd> <pre>  i_box(im, 0, 0, im-&gt;xsize-1, im-&gt;ysize-1, &amp;color).
    </pre> <p>Outlines the box from (x1,y1) to (x2,y2) inclusive with <i>color</i>.</p> </dd> 
<dt>i_box_cfill(im, x1, y1, x2, y2, fill)</dt> 
<dd> <pre>  i_box_cfill(im, 0, 0, im-&gt;xsize-1, im-&gt;ysize-1, fill);
    </pre> <p>Fills the box from (x1,y1) to (x2,y2) inclusive with fill.</p> </dd> 
<dt>i_box_filled(im, x1, y1, x2, y2, color)</dt> 
<dd> <pre>  i_box_filled(im, 0, 0, im-&gt;xsize-1, im-&gt;ysize-1, &amp;color);
    </pre> <p>Fills the box from (x1,y1) to (x2,y2) inclusive with color.</p> </dd> 
<dt>i_circle_aa(im, x, y, rad, color)</dt> 
<dd> <pre>  i_circle_aa(im, 50, 50, 45, &amp;color);
    </pre> <p>Anti-alias fills a circle centered at (x,y) for radius <i>rad</i> with color.</p> </dd> 
<dt>i_flood_cfill(&quot;im&quot;, &quot;seedx&quot;, &quot;seedy&quot;, &quot;fill&quot;)</dt> 
<dd> <pre>  i_flood_cfill(im, 50, 50, fill);
    </pre> <p>Flood fills the 4-connected region starting from the point (&quot;seedx&quot;, &quot;seedy&quot;) with &quot;fill&quot;.</p> <p>Returns false if (&quot;seedx&quot;, &quot;seedy&quot;) are outside the image.</p> </dd> 
<dt>i_flood_cfill_border(&quot;im&quot;, &quot;seedx&quot;, &quot;seedy&quot;, &quot;fill&quot;, &quot;border&quot;)</dt> 
<dd> <pre>  i_flood_cfill_border(im, 50, 50, fill, border);
    </pre> <p>Flood fills the 4-connected region starting from the point (&quot;seedx&quot;, &quot;seedy&quot;) with &quot;fill&quot;, the fill stops when it reaches pixels of color &quot;border&quot;.</p> <p>Returns false if (&quot;seedx&quot;, &quot;seedy&quot;) are outside the image.</p> </dd> 
<dt>i_flood_fill(&quot;im&quot;, &quot;seedx&quot;, &quot;seedy&quot;, &quot;color&quot;)</dt> 
<dd> <pre>  i_flood_fill(im, 50, 50, &amp;color);
    </pre> <p>Flood fills the 4-connected region starting from the point (&quot;seedx&quot;, &quot;seedy&quot;) with <i>color</i>.</p> <p>Returns false if (&quot;seedx&quot;, &quot;seedy&quot;) are outside the image.</p> </dd> 
<dt>i_flood_fill_border(&quot;im&quot;, &quot;seedx&quot;, &quot;seedy&quot;, &quot;color&quot;, &quot;border&quot;)</dt> 
<dd> <pre>  i_flood_fill_border(im, 50, 50, &amp;color, &amp;border);
    </pre> <p>Flood fills the 4-connected region starting from the point (&quot;seedx&quot;, &quot;seedy&quot;) with &quot;color&quot;, fill stops when the fill reaches a pixels with color &quot;border&quot;.</p> <p>Returns false if (&quot;seedx&quot;, &quot;seedy&quot;) are outside the image.</p> </dd> 
<dt>i_glin(im, l, r, y, colors)</dt> 
<dd>Retrieves (r-l) pixels starting from (l,y) into <i>colors</i>. <p>Returns the number of pixels retrieved.</p> </dd> 
<dt>i_glinf(im, l, r, y, colors)</dt> 
<dd>Retrieves (r-l) pixels starting from (l,y) into <i>colors</i> as floating point colors. <p>Returns the number of pixels retrieved.</p> </dd> 
<dt>i_gpal(im, left, right, y, indexes)</dt> 
<dd>Reads palette indexes for the horizontal line (left, y) to (right-1, y) into &quot;indexes&quot;. <p>Returns the number of indexes read.</p> <p>Always returns 0 for direct color images.</p> </dd> 
<dt>i_gpix(im, &quot;x&quot;, &quot;y&quot;, &quot;color&quot;)</dt> 
<dd>Retrieves the &quot;color&quot; of the pixel (x,y). <p>Returns 0 if the pixel was retrieved, or -1 if not.</p> </dd> 
<dt>i_gpixf(im, &quot;x&quot;, &quot;y&quot;, &quot;fcolor&quot;)</dt> 
<dd>Retrieves the color of the pixel (x,y) as a floating point color into &quot;fcolor&quot;. <p>Returns 0 if the pixel was retrieved, or -1 if not.</p> </dd> 
<dt>i_gsamp(im, left, right, y, samples, channels, channel_count)</dt> 
<dd>Reads sample values from &quot;im&quot; for the horizontal line (left, y) to (right-1,y) for the channels specified by &quot;channels&quot;, an array of int with &quot;channel_count&quot; elements. <p>If channels is NULL then the first channels_count channels are retrieved for each pixel.</p> <p>Returns the number of samples read (which should be (right-left) * channel_count)</p> </dd> 
<dt>i_gsamp_bg(im, l, r, y, samples, out_channels, background)</dt> 
<dd>Like i_gsampf() but applies the source image color over a supplied background color. <p>This is intended for output to image formats that don't support alpha channels.</p> </dd> 
<dt>i_gsamp_bits(im, left, right, y, samples, channels, channel_count, bits)</dt> 
<dd>Reads integer samples scaled to &quot;bits&quot; bits of precision into the &quot;unsigned int&quot; array &quot;samples&quot;. <p>Expect this to be slow unless &quot;bits == im-&gt;bits&quot;.</p> <p>Returns the number of samples copied, or -1 on error.</p> <p>Not all image types implement this method.</p> <p>Pushes errors, but does not call i_clear_error().</p> </dd> 
<dt>i_gsampf(im, left, right, y, samples, channels, channel_count)</dt> 
<dd>Reads floating point sample values from &quot;im&quot; for the horizontal line (left, y) to (right-1,y) for the channels specified by &quot;channels&quot;, an array of int with channel_count elements. <p>If &quot;channels&quot; is NULL then the first &quot;channel_count&quot; channels are retrieved for each pixel.</p> <p>Returns the number of samples read (which should be (&quot;right&quot;-&quot;left&quot;) * &quot;channel_count&quot;)</p> </dd> 
<dt>i_gsampf_bg(im, l, r, y, samples, out_channels, background)</dt> 
<dd>Like i_gsampf() but applies the source image color over a supplied background color. <p>This is intended for output to image formats that don't support alpha channels.</p> </dd> 
<dt>i_line(&quot;im&quot;, &quot;x1&quot;, &quot;y1&quot;, &quot;x2&quot;, &quot;y2&quot;, &quot;color&quot;, &quot;endp&quot;)</dt> 
<dd>Draw a line to image using Bresenham's line drawing algorithm  <pre>   im    - image to draw to
   x1    - starting x coordinate
   y1    - starting x coordinate
   x2    - starting x coordinate
   y2    - starting x coordinate
   color - color to write to image
   endp  - endpoint flag (boolean)
    </pre> </dd> 
<dt>i_line_aa(&quot;im&quot;, &quot;x1&quot;, &quot;x2&quot;, &quot;y1&quot;, &quot;y2&quot;, &quot;color&quot;, &quot;endp&quot;)</dt> 
<dd>Anti-alias draws a line from (x1,y1) to (x2, y2) in color. <p>The point (x2, y2) is drawn only if &quot;endp&quot; is set.</p> </dd> 
<dt>i_plin(im, l, r, y, colors)</dt> 
<dd>Sets (r-l) pixels starting from (l,y) using (r-l) values from <i>colors</i>. <p>Returns the number of pixels set.</p> </dd> 
<dt>i_plinf(im, &quot;left&quot;, &quot;right&quot;, &quot;fcolors&quot;)</dt> 
<dd>Sets (right-left) pixels starting from (left,y) using (right-left) floating point colors from &quot;fcolors&quot;. <p>Returns the number of pixels set.</p> </dd> 
<dt>i_poly_aa_cfill_m(im, count, x, y, mode, fill)</dt> 
<dd> <pre>  i_poly_aa_cfill(im, count, x, y, mode, fill);
    </pre> <p>Fill a polygon defined by the points specified by the x and y arrays with the fill specified by &quot;fill&quot;.</p> </dd> 
<dt>i_poly_aa_m(im, count, x, y, mode, color)</dt> 
<dd> <pre>  i_poly_aa_m(im, count, x, y, mode, color);
    </pre> <p>Fill a polygon defined by the points specified by the x and y arrays with the color specified by &quot;color&quot;.</p> </dd> 
<dt>i_poly_poly_aa(im, count, polys, mode, color)</dt> 
<dd> <pre>  i_poly_poly_aa(im, 1, &amp;poly, mode, color);
    </pre> <p>Fill the &quot;count&quot; polygons defined by &quot;polys&quot; the color specified by &quot;color&quot;.</p> <p>At least one polygon must be supplied.</p> <p>All polygons must have at least 3 points.</p> </dd> 
<dt>i_poly_poly_aa_cfill(im, count, polys, mode, fill)</dt> 
<dd> <pre>  i_poly_poly_aa_cfill(im, 1, &amp;poly, mode, fill);
    </pre> <p>Fill the &quot;count&quot; polygons defined by &quot;polys&quot; the fill specified by &quot;fill&quot;.</p> <p>At least one polygon must be supplied.</p> <p>All polygons must have at least 3 points.</p> </dd> 
<dt>i_ppal(im, left, right, y, indexes)</dt> 
<dd>Writes palette indexes for the horizontal line (left, y) to (right-1, y) from &quot;indexes&quot;. <p>Returns the number of indexes written.</p> <p>Always returns 0 for direct color images.</p> </dd> 
<dt>i_ppix(im, x, y, color)</dt> 
<dd>Sets the pixel at (x,y) to <i>color</i>. <p>Returns 0 if the pixel was drawn, or -1 if not.</p> <p>Does no alpha blending, just copies the channels from the supplied color to the image.</p> </dd> 
<dt>i_ppixf(im, &quot;x&quot;, &quot;y&quot;, &quot;fcolor&quot;)</dt> 
<dd>Sets the pixel at (&quot;x&quot;,&quot;y&quot;) to the floating point color &quot;fcolor&quot;. <p>Returns 0 if the pixel was drawn, or -1 if not.</p> <p>Does no alpha blending, just copies the channels from the supplied color to the image.</p> </dd> 
<dt>i_psamp(im, left, right, y, samples, channels, channel_count)</dt> 
<dd>Writes sample values from &quot;samples&quot; to &quot;im&quot; for the horizontal line (left, y) to (right-1, y) inclusive for the channels specified by &quot;channels&quot;, an array of &quot;int&quot; with &quot;channel_count&quot; elements. <p>If &quot;channels&quot; is &quot;NULL&quot; then the first &quot;channels_count&quot; channels are written to for each pixel.</p> <p>Returns the number of samples written, which should be (right - left) * channel_count. If a channel not in the image is in channels, left is negative, left is outside the image or y is outside the image, returns -1 and pushes an error.</p> </dd> 
<dt>i_psamp_bits(im, left, right, y, samples, channels, channel_count, bits)</dt> 
<dd>Writes integer samples scaled to &quot;bits&quot; bits of precision from the &quot;unsigned int&quot; array &quot;samples&quot;. <p>Expect this to be slow unless &quot;bits == im-&gt;bits&quot;.</p> <p>Returns the number of samples copied, or -1 on error.</p> <p>Not all image types implement this method.</p> <p>Pushes errors, but does not call i_clear_error().</p> </dd> 
<dt>i_psampf(im, left, right, y, samples, channels, channel_count)</dt> 
<dd>Writes floating point sample values from &quot;samples&quot; to &quot;im&quot; for the horizontal line (left, y) to (right-1, y) inclusive for the channels specified by &quot;channels&quot;, an array of &quot;int&quot; with &quot;channel_count&quot; elements. <p>If &quot;channels&quot; is &quot;NULL&quot; then the first &quot;channels_count&quot; channels are written to for each pixel.</p> <p>Returns the number of samples written, which should be (right - left) * channel_count. If a channel not in the image is in channels, left is negative, left is outside the image or y is outside the image, returns -1 and pushes an error.</p> </dd>
</dl> <h3>Error handling</h3>
<dl> 
<dt>i_push_errorf(int code, char const *fmt, ...)</dt> 
<dd> <pre>  i_push_errorf(errno, &quot;Cannot open file %s: %d&quot;, filename, errno);
    </pre> <p>A version of <b>i_push_error()</b> that does <b>printf()</b> like formatting.</p> <p>Does not support perl specific format codes.</p> </dd> 
<dt>im_clear_error(ctx)</dt> 
<dd> <pre>  im_clear_error(aIMCTX);
  i_clear_error();
    </pre> <p>Clears the error stack.</p> <p>Called by any Imager function before doing any other processing.</p> <p>Also callable as i_clear_error().</p> </dd> 
<dt>im_push_error(ctx, code, message)</dt> 
<dd> <pre>  i_push_error(0, &quot;Yep, it's broken&quot;);
  i_push_error(errno, &quot;Error writing&quot;);
  im_push_error(aIMCTX, 0, &quot;Something is wrong&quot;);
    </pre> <p>Called by an Imager function to push an error message onto the stack.</p> <p>No message is pushed if the stack is full (since this means someone forgot to call <b>i_clear_error()</b>, or that a function that doesn't do error handling is calling function that does.).</p> </dd> 
<dt>im_push_errorf(ctx, code, char const *fmt, ...)</dt> 
<dd> <pre>  im_push_errorf(aIMCTX, errno, &quot;Cannot open file %s: %d&quot;, filename, errno);
    </pre> <p>A version of <b>im_push_error()</b> that does <b>printf()</b> like formatting.</p> <p>Does not support perl specific format codes.</p> </dd> 
<dt>im_push_errorvf(ctx, code, format, args)</dt> 
<dd> <pre>  va_args args;
  va_start(args, lastarg);
  im_push_errorvf(ctx, code, format, args);
    </pre> <p>Intended for use by higher level functions, takes a varargs pointer and a format to produce the finally pushed error message.</p> <p>Does not support perl specific format codes.</p> <p>Also callable as &quot;i_push_errorvf(code, format, args)&quot;</p> </dd>
</dl> <h3>Files</h3>
<dl> 
<dt>i_get_file_background(im, &amp;bg)</dt> 
<dd>Retrieve the file write background color tag from the image. <p>If not present, &quot;bg&quot; is set to black.</p> <p>Returns 1 if the &quot;i_background&quot; tag was found and valid.</p> </dd> 
<dt>i_get_file_backgroundf(im, &amp;bg)</dt> 
<dd>Retrieve the file write background color tag from the image as a floating point color. <p>Implemented in terms of <b>i_get_file_background()</b>.</p> <p>If not present, &quot;bg&quot; is set to black.</p> <p>Returns 1 if the &quot;i_background&quot; tag was found and valid.</p> </dd> 
<dt>im_get_image_file_limits(ctx, &amp;width, &amp;height, &amp;bytes)</dt> 
<dd> <pre>  im_get_image_file_limits(aIMCTX, &amp;width, &amp;height, &amp;bytes)
  i_get_image_file_limits(&amp;width, &amp;height, &amp;bytes)
    </pre> <p>Retrieves the file limits set by <b>i_set_image_file_limits()</b>.</p> </dd>
</dl> <ul> <li>i_img_dim *width, *height - the maximum width and height of the image.</li> <li>size_t *bytes - size in memory of the image in bytes.</li>
</ul> <p>Also callable as &quot;i_get_image_file_limits(&amp;width, &amp;height, &amp;bytes)&quot;.</p> <dl> 
<dt>im_int_check_image_file_limits(width, height, channels, sample_size)</dt> 
<dd> <pre>  im_int_check_image_file_limits(aIMCTX, width, height, channels, sizeof(i_sample_t))
  i_int_check_image_file_limits(width, height, channels, sizeof(i_sample_t))
    </pre> <p>Checks the size of a file in memory against the configured image file limits.</p> <p>This also range checks the values to those permitted by Imager and checks for overflows in calculating the size.</p> <p>Returns non-zero if the file is within limits.</p> <p>This function is intended to be called by image file read functions.</p> <p>Also callable as &quot;i_int_check_image_file_limits(width, height, channels, sizeof(i_sample_t)&quot;.</p> </dd> 
<dt>im_set_image_file_limits(ctx, width, height, bytes)</dt> 
<dd> <pre>  im_set_image_file_limits(aIMCTX, 500, 500, 1000000);
  i_set_image_file_limits(500, 500, 1000000);
    </pre> <p>Set limits on the sizes of images read by Imager.</p> <p>Setting a limit to 0 means that limit is ignored.</p> <p>Negative limits result in failure.</p> <p>Parameters:</p> </dd>
</dl> <ul> <li>i_img_dim width, height - maximum width and height.</li> <li>size_t bytes - maximum size in memory in bytes. A value of zero sets this limit to one gigabyte.</li>
</ul> <p>Returns non-zero on success.</p>
<p>Also callable as &quot;i_set_image_file_limits(width, height, bytes)&quot;.</p> <h3>Fills</h3>
<dl> 
<dt>i_new_fill_fount(&quot;xa&quot;, &quot;ya&quot;, &quot;xb&quot;, &quot;yb&quot;, &quot;type&quot;, &quot;repeat&quot;, &quot;combine&quot;, &quot;super_sample&quot;, &quot;ssample_param&quot;, &quot;count&quot;, &quot;segs&quot;)</dt> 
<dd> <pre>  fill = i_new_fill_fount(0, 0, 100, 100, i_ft_linear, i_ft_linear, 
                          i_fr_triangle, 0, i_fts_grid, 9, 1, segs);
    </pre> <p>Creates a new general fill which fills with a fountain fill.</p> </dd> 
<dt>i_new_fill_hatch(&quot;fg&quot;, &quot;bg&quot;, &quot;combine&quot;, &quot;hatch&quot;, &quot;cust_hatch&quot;, &quot;dx&quot;, &quot;dy&quot;)</dt> 
<dd> <pre>  i_fill_t *fill = i_new_fill_hatch(&amp;fg_color, &amp;bg_color, combine, hatch, custom_hatch, dx, dy);
    </pre> <p>Creates a new hatched fill with the &quot;fg&quot; color used for the 1 bits in the hatch and &quot;bg&quot; for the 0 bits. If &quot;combine&quot; is non-zero alpha values will be combined.</p> <p>If &quot;cust_hatch&quot; is non-NULL it should be a pointer to 8 bytes of the hash definition, with the high-bits to the left.</p> <p>If &quot;cust_hatch&quot; is NULL then one of the standard hatches is used.</p> <p>(&quot;dx&quot;, &quot;dy&quot;) are an offset into the hatch which can be used to hatch adjoining areas out of alignment, or to align the origin of a hatch with the side of a filled area.</p> </dd> 
<dt>i_new_fill_hatchf(&quot;fg&quot;, &quot;bg&quot;, &quot;combine&quot;, &quot;hatch&quot;, &quot;cust_hatch&quot;, &quot;dx&quot;, &quot;dy&quot;)</dt> 
<dd> <pre>  i_fill_t *fill = i_new_fill_hatchf(&amp;fg_fcolor, &amp;bg_fcolor, combine, hatch, custom_hatch, dx, dy);
    </pre> <p>Creates a new hatched fill with the &quot;fg&quot; color used for the 1 bits in the hatch and &quot;bg&quot; for the 0 bits. If &quot;combine&quot; is non-zero alpha values will be combined.</p> <p>If &quot;cust_hatch&quot; is non-NULL it should be a pointer to 8 bytes of the hash definition, with the high-bits to the left.</p> <p>If &quot;cust_hatch&quot; is NULL then one of the standard hatches is used.</p> <p>(&quot;dx&quot;, &quot;dy&quot;) are an offset into the hatch which can be used to hatch adjoining areas out of alignment, or to align the origin of a hatch with the side of a filled area.</p> </dd> 
<dt>i_new_fill_image(&quot;im&quot;, &quot;matrix&quot;, &quot;xoff&quot;, &quot;yoff&quot;, &quot;combine&quot;)</dt> 
<dd> <pre>  i_fill_t *fill = i_new_fill_image(src_img, matrix, x_offset, y_offset, combine);
    </pre> <p>Create an image based fill.</p> <p>matrix is an array of 9 doubles representing a transformation matrix.</p> <p>&quot;xoff&quot; and &quot;yoff&quot; are the offset into the image to start filling from.</p> </dd> 
<dt>i_new_fill_solid(color, combine)</dt> 
<dd> <pre>  i_fill_t *fill = i_new_fill_solid(&amp;color, combine);
    </pre> <p>Create a solid fill based on an 8-bit color.</p> <p>If combine is non-zero then alpha values will be combined.</p> </dd> 
<dt>i_new_fill_solidf(color, combine)</dt> 
<dd> <pre>  i_fill_t *fill = i_new_fill_solidf(&amp;fcolor, combine);
    </pre> <p>Create a solid fill based on a float color.</p> <p>If combine is non-zero then alpha values will be combined.</p> </dd> 
<dt>i_fill_destroy(fill)</dt> 
<dd> <pre>  i_fill_destroy(fill);
    </pre> <p>Call to destroy any fill object.</p> </dd>
</dl> <h3>I/O Layers</h3>
<dl> 
<dt>im_io_new_bufchain(ctx)</dt> 
<dd>Returns a new io_glue object that has the 'empty' source and but can be written to and read from later (like a pseudo file). <p>Also callable as io_new_bufchain().</p> </dd> 
<dt>im_io_new_buffer(ctx, data, length)</dt> 
<dd>Returns a new io_glue object that has the source defined as reading from specified buffer. Note that the buffer is not copied.  <pre>   ctx - an Imager context object
   data - buffer to read from
   length - length of buffer
    </pre> <p>Also callable as &quot;io_new_buffer(data, length&quot;.</p> </dd> 
<dt>im_io_new_cb(ctx, p, read_cb, write_cb, seek_cb, close_cb, destroy_cb)</dt> 
<dd>Create a new I/O layer object that calls your supplied callbacks. <p>In general the callbacks should behave like the corresponding POSIX primitives.</p> </dd>
</dl> <ul> <li>&quot;read_cb&quot;(p, buffer, length) should read up to &quot;length&quot; bytes into &quot;buffer&quot; and return the number of bytes read. At end of file, return 0. On error, return -1.</li> <li>&quot;write_cb&quot;(p, buffer, length) should write up to &quot;length&quot; bytes from &quot;buffer&quot; and return the number of bytes written. A return value &lt;= 0 will be treated as an error.</li> <li>&quot;seekcb&quot;(p, offset, whence) should seek and return the new offset.</li> <li>&quot;close_cb&quot;(p) should return 0 on success, -1 on failure.</li> <li>&quot;destroy_cb&quot;(p) should release any memory specific to your callback handlers.</li>
</ul> <p>Also callable as &quot;io_new_cb(p, readcb, writecb, seekcb, closecb, destroycb)&quot;.</p> <dl> 
<dt>im_io_new_fd(ctx, file)</dt> 
<dd>Returns a new io_glue object that has the source defined as reading from specified file descriptor. Note that the interface to receiving data from the io_glue callbacks hasn't been done yet.  <pre>  ctx - and Imager context object
  file - file descriptor to read/write from
    </pre> <p>Also callable as io_new_fd(file).</p> </dd> 
<dt>i_io_close(io)</dt> 
<dd>Flush any pending output and perform the close action for the stream. <p>Returns 0 on success.</p> </dd> 
<dt>i_io_flush(io)</dt> 
<dd>Flush any buffered output. <p>Returns true on success,</p> </dd> 
<dt>i_io_getc(ig)</dt> 
<dd>A macro to read a single byte from a buffered I/O glue object. <p>Returns EOF on failure, or a byte.</p> </dd> 
<dt>i_io_gets(ig, buffer, size, end_of_line)</dt> 
<dd> <pre>  char buffer[BUFSIZ]
  ssize_t len = i_io_gets(buffer, sizeof(buffer), '\n');
    </pre> <p>Read up to &quot;size&quot;-1 bytes from the stream &quot;ig&quot; into &quot;buffer&quot;.</p> <p>If the byte &quot;end_of_line&quot; is seen then no further bytes will be read.</p> <p>Returns the number of bytes read.</p> <p>Always &quot;NUL&quot; terminates the buffer.</p> </dd> 
<dt>i_io_peekc(ig)</dt> 
<dd>Read the next character from the stream without advancing the stream. <p>On error or end of file, return EOF.</p> <p>For unbuffered streams a single character buffer will be setup.</p> </dd> 
<dt>i_io_peekn(ig, buffer, size)</dt> 
<dd> <pre>  ssize_t count = i_io_peekn(ig, buffer, sizeof(buffer));
    </pre> <p>Buffer at least &quot;size&quot; (at most &quot;ig-&gt;buf_size&quot; bytes of data from the stream and return &quot;size&quot; bytes of it to the caller in &quot;buffer&quot;.</p> <p>This ignores the buffered state of the stream, and will always setup buffering if needed.</p> <p>If no &quot;type&quot; parameter is provided to <b>Imager::read()</b> or <b>Imager::read_multi()</b>, Imager will call i_io_peekn() when probing for the file format.</p> <p>Returns -1 on error, 0 if there is no data before EOF, or the number of bytes read into &quot;buffer&quot;.</p> </dd> 
<dt>i_io_putc(ig, c)</dt> 
<dd>Write a single character to the stream. <p>On success return c, on error returns EOF</p> </dd> 
<dt>i_io_read(io, buffer, size)</dt> 
<dd>Read up to &quot;size&quot; bytes from the stream &quot;io&quot; into &quot;buffer&quot;. <p>Returns the number of bytes read. Returns 0 on end of file. Returns -1 on error.</p> </dd> 
<dt>i_io_seek(io, offset, whence)</dt> 
<dd>Seek within the stream. <p>Acts like perl's seek.</p> </dd> 
<dt>i_io_set_buffered(io, buffered)</dt> 
<dd>Set the buffering mode of the stream. <p>If you switch buffering off on a stream with buffering on:</p> </dd>
</dl> <ul> <li>any buffered output will be flushed.</li> <li>any existing buffered input will be consumed before reads become unbuffered.</li>
</ul> <p>Returns true on success. This may fail if any buffered output cannot be flushed.</p> <dl> 
<dt>i_io_write(io, buffer, size)</dt> 
<dd> <pre>  ssize_t result = i_io_write(io, buffer, size)
    </pre> <p>Write to the given I/O stream.</p> <p>Returns the number of bytes written.</p> </dd> 
<dt>io_slurp(ig, c)</dt> 
<dd>Takes the source that the io_glue is bound to and allocates space for a return buffer and returns the entire content in a single buffer. Note: This only works for io_glue objects created by <b>io_new_bufchain()</b>. It is useful for saving to scalars and such.  <pre>   ig - io_glue object
   c  - pointer to a pointer to where data should be copied to
  char *data;
  size_t size = io_slurp(ig, &amp;data);
  ... do something with the data ...
  myfree(data);
    </pre> <p><b>io_slurp()</b> will abort the program if the supplied I/O layer is not from <b>io_new_bufchain()</b>.</p> </dd> 
<dt>io_glue_destroy(ig)</dt> 
<dd> <pre>  io_glue_destroy(ig);
    </pre> <p>Destroy an io_glue objects. Should clean up all related buffers.</p>  <pre>   ig - io_glue object to destroy.
    </pre> </dd>
</dl> <h3>Image</h3>
<dl> 
<dt>i_copy(source)</dt> 
<dd>Creates a new image that is a copy of the image &quot;source&quot;. <p>Tags are not copied, only the image data.</p> <p>Returns: i_img *</p> </dd> 
<dt>i_copyto(&quot;dest&quot;, &quot;src&quot;, &quot;x1&quot;, &quot;y1&quot;, &quot;x2&quot;, &quot;y2&quot;, &quot;tx&quot;, &quot;ty&quot;)</dt> 
<dd>Copies image data from the area (&quot;x1&quot;,&quot;y1&quot;)-[&quot;x2&quot;,&quot;y2&quot;] in the source image to a rectangle the same size with it's top-left corner at (&quot;tx&quot;,&quot;ty&quot;) in the destination image. <p>If &quot;x1&quot; &gt; &quot;x2&quot; or &quot;y1&quot; &gt; &quot;y2&quot; then the corresponding co-ordinates are swapped.</p> </dd> 
<dt>i_copyto_trans(&quot;im&quot;, &quot;src&quot;, &quot;x1&quot;, &quot;y1&quot;, &quot;x2&quot;, &quot;y2&quot;, &quot;tx&quot;, &quot;ty&quot;, &quot;trans&quot;)</dt> 
<dd>(&quot;x1&quot;,&quot;y1&quot;) (&quot;x2&quot;,&quot;y2&quot;) specifies the region to copy (in the source coordinates) (&quot;tx&quot;,&quot;ty&quot;) specifies the upper left corner for the target image. pass NULL in &quot;trans&quot; for non transparent i_colors.</dd> 
<dt>i_img_info(im, info)</dt> 
<dd>Return image information  <pre>   im - Image pointer
   info - pointer to array to return data
    </pre> <p>info is an array of 4 integers with the following values:</p>  <pre> info[0] - width
 info[1] - height
 info[2] - channels
 info[3] - channel mask
    </pre> </dd> 
<dt>i_rubthru(&quot;im&quot;, &quot;src&quot;, &quot;tx&quot;, &quot;ty&quot;, &quot;src_minx&quot;, &quot;src_miny&quot;, &quot;src_maxx&quot;, &quot;src_maxy&quot;)</dt> 
<dd>Takes the sub image &quot;src&quot;[&quot;src_minx&quot;, &quot;src_maxx&quot;)[&quot;src_miny&quot;, &quot;src_maxy&quot;)&gt; and overlays it at (&quot;tx&quot;,&quot;ty&quot;) on the image object. <p>The alpha channel of each pixel in &quot;src&quot; is used to control how much the existing color in &quot;im&quot; is replaced, if it is 255 then the color is completely replaced, if it is 0 then the original color is left unmodified.</p> </dd>
</dl> <h3>Image creation/destruction</h3>
<dl> 
<dt>i_sametype(&quot;im&quot;, &quot;xsize&quot;, &quot;ysize&quot;)</dt> 
<dd> <pre>  i_img *img = i_sametype(src, width, height);
    </pre> <p>Returns an image of the same type (sample size, channels, paletted/direct).</p> <p>For paletted images the palette is copied from the source.</p> </dd> 
<dt>i_sametype_chans(&quot;im&quot;, &quot;xsize&quot;, &quot;ysize&quot;, &quot;channels&quot;)</dt> 
<dd> <pre>  i_img *img = i_sametype_chans(src, width, height, channels);
    </pre> <p>Returns an image of the same type (sample size).</p> <p>For paletted images the equivalent direct type is returned.</p> </dd> 
<dt>im_img_16_new(ctx, x, y, ch)</dt> 
<dd> <pre>  i_img *img = im_img_16_new(aIMCTX, width, height, channels);
  i_img *img = i_img_16_new(width, height, channels);
    </pre> <p>Create a new 16-bit/sample image.</p> <p>Returns the image on success, or NULL on failure.</p> <p>Also callable as &quot;i_img_16_new(x, y, ch)&quot;</p> </dd> 
<dt>im_img_8_new(ctx, x, y, ch)</dt> 
<dd> <pre>  i_img *img = im_img_8_new(aIMCTX, width, height, channels);
  i_img *img = i_img_8_new(width, height, channels);
    </pre> <p>Creates a new image object <i>x</i> pixels wide, and <i>y</i> pixels high with <i>ch</i> channels.</p> </dd> 
<dt>im_img_double_new(ctx, x, y, ch)</dt> 
<dd> <pre>  i_img *img = im_img_double_new(aIMCTX, width, height, channels);
  i_img *img = i_img_double_new(width, height, channels);
    </pre> <p>Creates a new double per sample image.</p> <p>Also callable as &quot;i_img_double_new(width, height, channels)&quot;.</p> </dd> 
<dt>im_img_pal_new(ctx, &quot;x&quot;, &quot;y&quot;, &quot;channels&quot;, &quot;maxpal&quot;)</dt> 
<dd> <pre>  i_img *img = im_img_pal_new(aIMCTX, width, height, channels, max_palette_size)
  i_img *img = i_img_pal_new(width, height, channels, max_palette_size)
    </pre> <p>Creates a new paletted image of the supplied dimensions.</p> <p>&quot;maxpal&quot; is the maximum palette size and should normally be 256.</p> <p>Returns a new image or NULL on failure.</p> <p>Also callable as &quot;i_img_pal_new(width, height, channels, max_palette_size)&quot;.</p> </dd> 
<dt>i_img_destroy(&quot;img&quot;)</dt> 
<dd> <pre>  i_img_destroy(img)
    </pre> <p>Destroy an image object</p> </dd>
</dl> <h3>Image Implementation</h3>
<dl> 
<dt>im_img_alloc(aIMCTX)</dt> 
<dd> <pre>  i_img *im = im_img_alloc(aIMCTX);
  i_img *im = i_img_alloc();
    </pre> <p>Allocates a new i_img structure.</p> <p>When implementing a new image type perform the following steps in your image object creation function:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>allocate the image with <b>i_img_alloc()</b>.</dd> 
<dt>2.</dt> 
<dd>initialize any function pointers or other data as needed, you can overwrite the whole block if you need to.</dd> 
<dt>3.</dt> 
<dd>initialize Imager's internal data by calling <b>i_img_init()</b> on the image object.</dd>
</dl> 
<dl> 
<dt>im_img_init(aIMCTX, image)</dt> 
<dd> <pre>  im_img_init(aIMCTX, im);
  i_img_init(im);
    </pre> <p>Imager internal initialization of images.</p> <p>See &quot;im_img_alloc(aIMCTX)&quot; for more information.</p> </dd>
</dl> <h3>Image Information</h3>
<dl> 
<dt>i_img_alpha_channel(im, &amp;channel)</dt> 
<dd> <pre>  int alpha_channel;
  int has_alpha = i_img_alpha_channel(im, &amp;alpha_channel);
    </pre> <p>Work out the alpha channel for an image.</p> <p>If the image has an alpha channel, sets *channel to the alpha channel index and returns non-zero.</p> <p>If the image has no alpha channel, returns zero and *channel is not modified.</p> <p>&quot;channel&quot; may be &quot;NULL&quot;.</p> </dd> 
<dt>i_img_color_channels(im)</dt> 
<dd> <pre>  int color_channels = i_img_color_channels(im);
    </pre> <p>Returns the number of color channels in the image. For now this is always 1 (for grayscale) or 3 (for RGB) but may be 0 in some special cases in a future release of Imager.</p> </dd> 
<dt>i_img_color_model(im)</dt> 
<dd> <pre>  i_color_model_t cm = i_img_color_model(im);
    </pre> <p>Returns the color model for the image.</p> <p>A future version of Imager will allow for images with extra channels beyond gray/rgb and alpha.</p> </dd> 
<dt>i_img_get_height(&quot;im&quot;)</dt> 
<dd> <pre>  i_img_dim height = i_img_get_height(im);
    </pre> <p>Returns the height in pixels of the image.</p> </dd> 
<dt>i_img_get_width(&quot;im&quot;)</dt> 
<dd> <pre>  i_img_dim width = i_img_get_width(im);
    </pre> <p>Returns the width in pixels of the image.</p> </dd> 
<dt>i_img_getchannels(&quot;im&quot;)</dt> 
<dd> <pre>  int channels = i_img_getchannels(img);
    </pre> <p>Get the number of channels in &quot;im&quot;.</p> </dd> 
<dt>i_img_getmask(&quot;im&quot;)</dt> 
<dd> <pre>  int mask = i_img_getmask(img);
    </pre> <p>Get the image channel mask for &quot;im&quot;.</p> </dd> 
<dt>i_img_has_alpha(&quot;im&quot;)</dt> 
<dd>Return true if the image has an alpha channel.</dd> 
<dt>i_img_is_monochrome(img, &amp;zero_is_white)</dt> 
<dd>Tests an image to check it meets our monochrome tests. <p>The idea is that a file writer can use this to test where it should write the image in whatever bi-level format it uses, eg. &quot;pbm&quot; for &quot;pnm&quot;.</p> <p>For performance of encoders we require monochrome images:</p> </dd>
</dl> <ul> <li>be paletted</li> <li>have a palette of two colors, containing only &quot;(0,0,0)&quot; and &quot;(255,255,255)&quot; in either order.</li>
</ul> <p>&quot;zero_is_white&quot; is set to non-zero if the first palette entry is white.</p> <dl> 
<dt>i_img_setmask(&quot;im&quot;, &quot;ch_mask&quot;)</dt> 
<dd> <pre>  // only channel 0 writable 
  i_img_setmask(img, 0x01);
    </pre> <p>Set the image channel mask for &quot;im&quot; to &quot;ch_mask&quot;.</p> <p>The image channel mask gives some control over which channels can be written to in the image.</p> </dd>
</dl> <h3>Image quantization</h3>
<dl> 
<dt>i_quant_makemap(&quot;quant&quot;, &quot;imgs&quot;, &quot;count&quot;)</dt> 
<dd>Analyzes the &quot;count&quot; images in &quot;imgs&quot; according to the rules in &quot;quant&quot; to build a color map (optimal or not depending on &quot;quant-&gt;make_colors&quot;).</dd> 
<dt>i_quant_translate(&quot;quant&quot;, &quot;img&quot;)</dt> 
<dd>Quantize the image given the palette in &quot;quant&quot;. <p>On success returns a pointer to a memory block of &quot;img-&gt;xsize * img-&gt;ysize&quot; &quot;i_palidx&quot; entries.</p> <p>On failure returns NULL.</p> <p>You should call <b>myfree()</b> on the returned block when you're done with it.</p> <p>This function will fail if the supplied palette contains no colors.</p> </dd> 
<dt>i_quant_transparent(&quot;quant&quot;, &quot;data&quot;, &quot;img&quot;, &quot;trans_index&quot;)</dt> 
<dd>Dither the alpha channel on &quot;img&quot; into the palette indexes in &quot;data&quot;. Pixels to be transparent are replaced with &quot;trans_pixel&quot;. <p>The method used depends on the tr_* members of &quot;quant&quot;.</p> </dd>
</dl> <h3>Logging</h3>
<dl> 
<dt>i_lhead(file, line)</dt> 
<dd>This is an internal function called by the <b>mm_log()</b> macro.</dd> 
<dt>i_loog(level, format, ...)</dt> 
<dd>This is an internal function called by the <b>mm_log()</b> macro.</dd>
</dl> <h3>mutex</h3>
<dl> 
<dt>i_mutex_t</dt> 
<dd> <pre>  i_mutex_t mutex;
    </pre> <p>Opaque type for Imager's mutex API.</p> </dd>
</dl> <h3>Mutex functions</h3>
<dl> 
<dt><b>i_mutex_new()</b></dt> 
<dd> <pre>  i_mutex_t m = i_mutex_new();
    </pre> <p>Create a mutex.</p> <p>If a critical section cannot be created for whatever reason, Imager will abort.</p> </dd> 
<dt>i_mutex_destroy(m)</dt> 
<dd> <pre>  i_mutex_destroy(m);
    </pre> <p>Destroy a mutex.</p> </dd> 
<dt>i_mutex_lock(m)</dt> 
<dd> <pre>  i_mutex_lock(m);
    </pre> <p>Lock the mutex, waiting if another thread has the mutex locked.</p> </dd> 
<dt>i_mutex_unlock(m)</dt> 
<dd> <pre>  i_mutex_unlock(m);
    </pre> <p>Release the mutex.</p> <p>The behavior of releasing a mutex you don't hold is unspecified.</p> </dd>
</dl> <h3>Paletted images</h3>
<dl> 
<dt>i_addcolors(im, colors, count)</dt> 
<dd>Adds colors to the image's palette. <p>On success returns the index of the lowest color added.</p> <p>On failure returns -1.</p> <p>Always fails for direct color images.</p> </dd> 
<dt>i_colorcount(im)</dt> 
<dd>Returns the number of colors in the image's palette. <p>Returns -1 for direct images.</p> </dd> 
<dt>i_findcolor(im, color, &amp;entry)</dt> 
<dd>Searches the images palette for the given color. <p>On success sets *<i>entry</i> to the index of the color, and returns true.</p> <p>On failure returns false.</p> <p>Always fails on direct color images.</p> </dd> 
<dt>i_getcolors(im, index, colors, count)</dt> 
<dd>Retrieves <i>count</i> colors starting from <i>index</i> in the image's palette. <p>On success stores the colors into <i>colors</i> and returns true.</p> <p>On failure returns false.</p> <p>Always fails for direct color images.</p> <p>Fails if there are less than <i>index</i>+<i>count</i> colors in the image's palette.</p> </dd> 
<dt>i_maxcolors(im)</dt> 
<dd>Returns the maximum number of colors the palette can hold for the image. <p>Returns -1 for direct color images.</p> </dd> 
<dt>i_setcolors(im, index, colors, count)</dt> 
<dd>Sets <i>count</i> colors starting from <i>index</i> in the image's palette. <p>On success returns true.</p> <p>On failure returns false.</p> <p>The image must have at least <i>index</i>+<i>count</i> colors in it's palette for this to succeed.</p> <p>Always fails on direct color images.</p> </dd>
</dl> <h3>Tags</h3>
<dl> 
<dt>i_tags_delbycode(tags, code)</dt> 
<dd>Delete any tags with the given code. <p>Returns the number of tags deleted.</p> </dd> 
<dt>i_tags_delbyname(tags, name)</dt> 
<dd>Delete any tags with the given name. <p>Returns the number of tags deleted.</p> </dd> 
<dt>i_tags_delete(tags, index)</dt> 
<dd>Delete a tag by index. <p>Returns true on success.</p> </dd> 
<dt>i_tags_destroy(tags)</dt> 
<dd>Destroys the given tags structure. Called by <b>i_img_destroy()</b>.</dd> 
<dt>i_tags_find(tags, name, start, &amp;entry)</dt> 
<dd>Searches for a tag of the given <i>name</i> starting from index <i>start</i>. <p>On success returns true and sets *<i>entry</i>.</p> <p>On failure returns false.</p> </dd> 
<dt>i_tags_findn(tags, code, start, &amp;entry)</dt> 
<dd>Searches for a tag of the given <i>code</i> starting from index <i>start</i>. <p>On success returns true and sets *<i>entry</i>.</p> <p>On failure returns false.</p> </dd> 
<dt>i_tags_get_color(tags, name, code, &amp;value)</dt> 
<dd>Retrieve a tag specified by name or code as color. <p>On success sets the i_color *<i>value</i> to the color and returns true.</p> <p>On failure returns false.</p> </dd> 
<dt>i_tags_get_float(tags, name, code, value)</dt> 
<dd>Retrieves a tag as a floating point value. <p>If the tag has a string value then that is parsed as a floating point number, otherwise the integer value of the tag is used.</p> <p>On success sets *<i>value</i> and returns true.</p> <p>On failure returns false.</p> </dd> 
<dt>i_tags_get_int(tags, name, code, &amp;value)</dt> 
<dd>Retrieve a tag specified by name or code as an integer. <p>On success sets the int *<i>value</i> to the integer and returns true.</p> <p>On failure returns false.</p> </dd> 
<dt>i_tags_get_string(tags, name, code, value, value_size)</dt> 
<dd>Retrieves a tag by name or code as a string. <p>On success copies the string to value for a max of value_size and returns true.</p> <p>On failure returns false.</p> <p>value_size must be at least large enough for a string representation of an integer.</p> <p>The copied value is always &quot;NUL&quot; terminated.</p> </dd> 
<dt>i_tags_new(i_img_tags *tags)</dt> 
<dd>Initialize a tags structure. Should not be used if the tags structure has been previously used. <p>This should be called tags member of an i_img object on creation (in i_img_*<b>_new()</b> functions).</p> <p>To destroy the contents use <b>i_tags_destroy()</b></p> </dd> 
<dt>i_tags_set(tags, name, data, size)</dt> 
<dd> <pre>  i_tags_set(&amp;img-&gt;tags, &quot;i_comment&quot;, -1);
    </pre> <p>Sets the given tag to the string <i>data</i></p> <p>If size is -1 then the strlen(<i>data</i>) bytes are stored.</p> <p>Even on failure, if an existing tag <i>name</i> exists, it will be removed.</p> </dd> 
<dt>i_tags_set_color(tags, name, code, &amp;value)</dt> 
<dd>Stores the given color as a tag with the given name and code.</dd> 
<dt>i_tags_set_float(tags, name, code, value)</dt> 
<dd>Equivalent to i_tags_set_float2(tags, name, code, value, 30).</dd> 
<dt>i_tags_set_float2(tags, name, code, value, places)</dt> 
<dd>Sets the tag with the given name and code to the given floating point value. <p>Since tags are strings or ints, we convert the value to a string before storage at the precision specified by &quot;places&quot;.</p> </dd> 
<dt>i_tags_setn(&quot;tags&quot;, &quot;name&quot;, &quot;idata&quot;)</dt> 
<dd> <pre>  i_tags_setn(&amp;img-&gt;tags, &quot;i_xres&quot;, 204);
  i_tags_setn(&amp;img-&gt;tags, &quot;i_yres&quot;, 196);
    </pre> <p>Sets the given tag to the integer &quot;idata&quot;</p> <p>Even on failure, if an existing tag &quot;name&quot; exists, it will be removed.</p> </dd>
</dl> <h3>Uncategorized functions</h3>
<dl> 
<dt>i_utf8_advance(char **p, size_t *len)</dt> 
<dd>Retrieve a &quot;UTF-8&quot; character from the stream. <p>Modifies *p and *len to indicate the consumed characters.</p> <p>This doesn't support the extended &quot;UTF-8&quot; encoding used by later versions of Perl. Since this is typically used to implement text output by font drivers, the strings supplied shouldn't have such out of range characters.</p> <p>This doesn't check that the &quot;UTF-8&quot; character is using the shortest possible representation.</p> <p>Returns ~0UL on failure.</p> </dd> 
<dt>im_context_refdec(ctx, where) =section Context objects</dt> 
<dd> <pre>  im_context_refdec(aIMCTX, &quot;a description&quot;);
    </pre> <p>Remove a reference to the context, releasing it if all references have been removed.</p> </dd> 
<dt>im_context_refinc(ctx, where) =section Context objects</dt> 
<dd> <pre>  im_context_refinc(aIMCTX, &quot;a description&quot;);
    </pre> <p>Add a new reference to the context.</p> </dd> 
<dt>im_context_slot_get(ctx, slot)</dt> 
<dd>Retrieve the value previously stored in the given slot of the context object.</dd> 
<dt>im_context_slot_new(destructor)</dt> 
<dd>Allocate a new context-local-storage slot. <p>&quot;desctructor&quot; will be called when the context is destroyed if the corresponding slot is non-NULL.</p> </dd> 
<dt>im_context_slot_set(slot, value)</dt> 
<dd>Set the value of a slot. <p>Returns true on success.</p> <p>Aborts if the slot supplied is invalid.</p> <p>If reallocation of slot storage fails, returns false.</p> </dd> 
<dt>im_decode_exif</dt> 
<dd>im_decode_exif(im, data_base, data_size); <p>The data from &quot;data_base&quot; for &quot;data_size&quot; bytes will be scanned for EXIF data.</p> <p>Any data found will be used to set tags in the supplied image.</p> <p>The intent is that invalid EXIF data will simply fail to set tags, and write to the log. In no case should this code exit when supplied invalid data.</p> <p>Returns true if the EXIF block was valid, this is mostly used for testing, you don't need to test this in a typical file reader unless you have a strict mode.</p> <p>This is a limited version of &quot;validity&quot;, eg. IFDs are meant to be sorted, which this doesn't check.</p> </dd> 
<dt>im_errors(ctx)</dt> 
<dd> <pre>  i_errmsg *errors = im_errors(aIMCTX);
  i_errmsg *errors = i_errors();
    </pre> <p>Returns a pointer to the first element of an array of error messages, terminated by a NULL pointer. The highest level message is first.</p> <p>Also callable as i_errors().</p> </dd> 
<dt><b>im_get_context()</b></dt> 
<dd>Retrieve the context object for the current thread. <p>Inside Imager itself this is just a function pointer, which the <i>Imager.xs</i> BOOT handler initializes for use within perl. If you're taking the Imager code and embedding it elsewhere you need to initialize the &quot;im_get_context&quot; pointer at some point.</p> </dd>
</dl> <h2>UNDOCUMENTED</h2>
<p>The following API functions are undocumented so far, hopefully this will change:</p>
<ul> <li><b>im_lhead</b></li> <li><b>im_loog</b></li> <li><b>mm_log</b></li>
</ul> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::API, Imager::ExtUtils, Imager::Inline</p>
