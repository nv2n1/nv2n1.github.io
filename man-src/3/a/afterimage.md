---
title: "afterimage(3)"
name: "afterimage"
section: "3"
letter: "a"
url: "/docs/linux/man/3-afterimage/"
description: "afterimage – overview of libAfterImage image library libAfterImage/libAfterImage"
---

<p><b>afterimage</b> - overview of libAfterImage image library libAfterImage/libAfterImage</p> <h2>NAMElibAfterImage</h2>
<p>- generic imaging library originally designed for AfterStep X Window Manager.</p>
 <h2>PURPOSE</h2><p>libAfterImage is the imaging library implemented for AfterStep X Window Manager. It has been generalized to be suitable for any application in need of robust graphics engine.</p>
<p>It provides facilities for loading images from files of different formats, compressed in memory storage of images, scaling, tinting/shading, flipping and superimposition of arbitrary number of images over each other. In addition it allows for linear gradients drawing, and antialiased/smoothed text drawing using both FreeType library and X Window fonts.</p>
<p>Primary goals of this library are to achieve exceptional quality of images and text, making code fast and small at the same time. Additional steps are taken to compensate for screen colordepth limitation, and different error diffusion algorithms are used to provide for smooth images even in low colordepth modes. <br/>
</p>
 <h2>HISTORY</h2><p>libAfterImage has been implemented as an attempt to address several issues. First one, and most important is that X Window System completely lacks any tools for image manipulation, except for very rudimentary operations. With Introduction of Render extensions in XFree86 4.0 that situation is changing, but still is far from perfect. There need is therefore to implement client side image manipulation. That inturn creates a problem of image data transfer between Server and client.</p>
<p>To avoid that full-time image storage on the client side is needed. Which is memory extensive. So there appears to be a need for some in-memory compression.</p>
<p>On the other side there is an image quality issue. Its easy to write a scaling function by simply dropping out or duplicating pixels, but quality is awfull. What is needed is very fast averaging/interpolation code. That brings us to the issue of 8 bits per channel. Add two pixels together and you get overflow. So all the math has to be performed in different colorspace and then converted back. On the other side, such a conversion may discard valuable bits, so some compensation method has to be implemented.</p>
<p>On the text drawing side of things, there are numerous problems just as well. Native X fonts look ugly as soon as you try to show any decently sized text. That is supposed to be solved with said Render extensions to XFree86, but as experiense has shown, things aren't as easy as it looks, besides one wants his app to run well under any X Server. FreeType library provides a solution, but not always available. Another problem is that if you keep all your images on the client side, you want to draw text on client side as well.</p>
<p>The solution is to provide transparent interface that could use both X fonts and FreeType, cache glyphs on the client side and possibly perform smoothing of ugly X fonts.</p>
<p>There is no library solving all this problems in one fell swoop, except for monstrous ones, like ImLib.</p>
<p>Hence libAfterImage has come to life. <br/>
</p>
 <h2>DESCRIPTION</h2><p>libAfterStep provides sevarl facilities.</p>
<p>1. X Visual abstruction layer via ASVisual. This layer handles color management, transfer of data to and from X Server, and other screen related stuff.</p>
<p>2. Scanline handling facility via ASScanline. ASScanline is the most widely used structure since image handling is implemented on per-scanline basis.</p>
<p>3. Image storage, trasformation and rendering via ASImage. ASImage provides for generic container used for any image or text manipulation. It incorporates such a robust facilities as in-memory RLE compression, separate channel storage of 4 channels ( Alpha, Red, Green, and Blue ) with 8 bit per channel.</p>
<p>4. Simplified font handling facility via ASFont and ASFointManager. All the font handling is done using ASFont structure, no matter what type of font is used. Any font supported by X11 and FreeType can be used.</p>
<p>5. Transparent image file reading for many different formats. Included built-in XPM reading code and XCF ( GIMP's native format ). Overall supported: via external libraries : XPM, JPEG, PNG, TIFF, GIF via built in code : XPM, XCF, PNM, PPM, BMP, ICO, CUR Note that XPM can be supported both via built-in code or via libXpm, depending on compilation configuration. Actuall image file format is autodetected from the file contents - file name extension is not used and can be anything at all.</p>
<p>6. Image export into many popular file formats. Currently implemented : XPM, JPEG, PNG, GIF. Work is underway to implement support for TIFF, XCF, BMP, ICO.</p>
<p>7. Image quantization to arbitrary size colormap.</p>
<p>8. libAfterImage could be used without X window system, which is convenient for such thing as web development. XML Image manipulation tool, that could be used in such activity is included (see ascompose.c)</p>
<p>9. Image reference counting <br/>
</p>
 <h2>USES</h2><p>libAfterBase - AfterStep basic functionality library. That Includes Hash tables, file search methods, message output, generic types. However effort has been made to allow for standalone configuration as well. If libAfterBase is not found at compilation time - libAfterImage will use extract from libAfterBase included with libAfterImage. <br/>
</p>
 <h2>SEE ALSO</h2><p>Examples API Reference <br/>
</p>
 <h2>TODO</h2><p>Implement support for Targa and PCX image format and maybe some other formats as well.</p>
<p>Implement complete support for I18N internationalization.</p>
<p>Implement color&lt;-&gt;pixel conversion for all colordepths. <br/>
</p>
 <h2>AUTHOR</h2><p>Sasha Vasko &lt;sasha at aftercode dot net&gt; <br/> libAfterImage/Examples</p> <h2>EXAMPLE</h2><p>ASView - image loading from the file and displaying in window. ASScale - image loading from file and scaling to arbitrary size. ASTile - image loading from file, tiling and tinting to arbitrary <br/> size and color. ASMerge - imgae loading and merging with another image. ASGrad - mutlipoint gradient drawing. ASFlip - image loading from file and rotation. ASText - trexturized semitransparent antialised text drawing. <br/>
</p>
 <h2>SEE ALSO</h2><p>API Reference <br/> libAfterImage/API Reference</p> <h2>CHILDREN</h2><p>Headers : <br/> ascmap.h asfont.h asimage.h asvisual.h blender.h export.h <br/> import.h transform.h ximage.h Structures : <br/> ColorPair <br/> ASScanline <br/> ASVisual <br/> ASImage <br/> ASImageManager <br/> ASImageBevel <br/> ASImageDecoder <br/> ASImageOutput <br/> ASImageLayer <br/> ASGradient <br/> ASFontManager <br/> ASFont <br/> ASGlyph <br/> ASGlyphRange <br/> ASColormap <br/> ASImageExportParams <br/> ASVectorPalette</p>
<p>Functions : <br/> ASScanline handling: <br/> prepare_scanline(), free_scanline()</p>
<p> <br/> ASVisual initialization : <br/> query_screen_visual(), setup_truecolor_visual(), <br/> setup_pseudo_visual(), setup_as_colormap(), <br/> create_asvisual(), create_asvisual_for_id(), <br/> destroy_asvisual()</p>
<p> <br/> ASVisual encoding/decoding : <br/> visual2visual_prop(), visual_prop2visual()</p>
<p> <br/> ASVisual convenience functions : <br/> create_visual_window(), create_visual_pixmap(), <br/> create_visual_ximage(), create_visual_gc()</p>
<p> <br/> Colorspace conversion : <br/> rgb2value(), rgb2saturation(), rgb2hue(), rgb2luminance(), <br/> rgb2hsv(), rgb2hls(), hsv2rgb(), hls2rgb(), <br/> degrees2hue16(), hue162degrees(), normalize_degrees_val()</p>
<p> <br/> Image quantization : <br/> colormap_asimage(), destroy_colormap()</p>
<p> <br/> merge_scanline methods : <br/> alphablend_scanlines(), allanon_scanlines(), <br/> tint_scanlines(), add_scanlines(), sub_scanlines(), <br/> diff_scanlines(), darken_scanlines(), lighten_scanlines(), <br/> screen_scanlines(), overlay_scanlines(), hue_scanlines(), <br/> saturate_scanlines(), value_scanlines(), <br/> colorize_scanlines(), dissipate_scanlines().</p>
<p> <br/> ASImage handling : <br/> asimage_init(), asimage_start(), create_asimage(), <br/> clone_asimage(), destroy_asimage()</p>
<p> <br/> ASImage channel data manipulations : <br/> get_asimage_chanmask(), move_asimage_channel(), <br/> copy_asimage_channel(), copy_asimage_lines()</p>
<p> <br/> ImageManager Reference counting and managing : <br/> create_image_manager(), destroy_image_manager(), <br/> store_asimage(), fetch_asimage(), dup_asimage(), <br/> release_asimage(), release_asimage_by_name()</p>
<p> <br/> Layers helper functions : <br/> init_image_layers(), create_image_layers(), <br/> destroy_image_layers()</p>
<p> <br/> Encoding : <br/> asimage_add_line(), asimage_add_line_mono(), <br/> asimage_print_line()</p>
<p> <br/> Decoding : <br/> start_image_decoding(), stop_image_decoding(), <br/> asimage_decode_line (), set_decoder_shift(), <br/> set_decoder_bevel_geom(), set_decoder_back_color()</p>
<p> <br/> ASImage from scientific data : <br/> set_asimage_vector(), colorize_asimage_vector(), <br/> create_asimage_from_vector()</p>
<p> <br/> Output : <br/> start_image_output(), set_image_output_back_color(), <br/> toggle_image_output_direction(), stop_image_output()</p>
<p> <br/> X11 conversions : <br/> ximage2asimage(), pixmap2asimage(), asimage2ximage(), <br/> asimage2mask_ximage(), asimage2pixmap(), asimage2mask()</p>
<p> <br/> Transformations : <br/> scale_asimage(), tile_asimage(), merge_layers(), <br/> make_gradient(), <br/> flip_asimage(), mirror_asimage(), pad_asimage(), <br/> blur_asimage_gauss(), fill_asimage(), adjust_asimage_hsv()</p>
<p> <br/> Import : <br/> file2ASImage(), file2pixmap() <br/> Export : <br/> ASImage2file()</p>
<p> <br/> Text Drawing : <br/> create_font_manager(), destroy_font_manager(), <br/> open_freetype_font(), open_X11_font(), get_asfont(), <br/> release_font(), print_asfont(), print_asglyph(), <br/> draw_text(), draw_fancy_text() <br/>
</p>
