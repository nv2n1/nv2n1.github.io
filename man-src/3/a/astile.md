---
title: "astile(3)"
name: "astile"
section: "3"
letter: "a"
url: "/docs/linux/man/3-astile/"
description: "astile – demonstrates image tiling/cropping and tinting libAfterImage/tutorials/ASTile"
---

<p><b>astile</b> - demonstrates image tiling/cropping and tinting libAfterImage/tutorials/ASTile</p>  <h2>SYNOPSIS</h2>
<pre><code>Simple program based on libAfterImage to tile and tint image.</code></pre><h2>DESCRIPTION</h2><p>All we want to do here is to get image filename, tint color and desired geometry from the command line. We then load this image, and proceed on to tiling it based on parameters. Tiling geometry specifies rectangular shape on limitless plane on which original image is tiled. While we are at tiling the image we also tint it to specified color, or to some random value derived from the current time in seconds elapsed since 1971. We then display the result in simple window. After that we would want to wait, until user closes our window.</p>
<p>In this tutorial we will only explain new steps, not described in previous tutorial. New steps described in this tutorial are : ASTile.1. Parsing ARGB32 tinting color. ASTile.2. Parsing geometry spec. ASTile.3. Tiling and tinting ASImage. <br/>
</p>
 <h2>SEE ALSO</h2><p>ASView - explanation of basic steps needed to use libAfterImage and <br/> some other simple things. <br/>
</p>
 <h2>SOURCE</h2><p> <br/> #include &quot;../afterbase.h&quot; #include &quot;../afterimage.h&quot; #include &quot;common.h&quot;</p>
<p>void usage() { <br/> printf( &quot;Usage: astile [-h]|[[-g geometry][-t tint_color] image]\n&quot;); <br/> printf( &quot;Where: image - source image filename.\n&quot;); <br/> printf( &quot; geometry - width and height of the resulting image,\n&quot;); <br/> printf( &quot; and x, y of the origin of the tiling on &quot; <br/> &quot;source image.\n&quot;); <br/> printf( &quot; tint_color - color to tint image with.( defaults to &quot; <br/> &quot;current time :)\n&quot;); }</p>
<p>int main(int argc, char* argv[]) { <br/> Window w ; <br/> Display *dpy = NULL; <br/> ASVisual *asv ; <br/> int screen = 0, depth = 0; <br/> char *image_file = &quot;rose512.jpg&quot; ; <br/> ARGB32 tint_color = time(NULL); <br/> int tile_x, tile_y, geom_flags = 0; <br/> unsigned int tile_width, tile_height ; <br/> ASImage *im ;</p>
<p> <br/> /* see ASView.1 : */ <br/> set_application_name( argv[0] );</p>
<p>#ifndef X_DISPLAY_MISSING <br/> /* parse_argb_color can only be used after display is open, <br/> otherwise we are limited to colors defined as ARGB values : */ <br/> dpy = XOpenDisplay(NULL); <br/> _XA_WM_DELETE_WINDOW = XInternAtom( dpy, &quot;WM_DELETE_WINDOW&quot;, False); <br/> screen = DefaultScreen(dpy); <br/> depth = DefaultDepth( dpy, screen ); #endif</p>
<p> <br/> if( argc &gt; 1 ) <br/> { <br/> int i ;</p>
<p> <br/> if( strncmp( argv[1], &quot;-h&quot;, 2 ) == 0 ) <br/> { <br/> usage(); <br/> return 0; <br/> }</p>
<p> <br/> for( i = 1 ; i &lt; argc ; i++ ) <br/> { <br/> if( argv[i][0] == '-' &amp;&amp; i &lt; argc-1 ) <br/> { <br/> switch(argv[i][1]) <br/> { <br/> case 't' : /* see ASTile.1 : */ <br/> if( parse_argb_color( argv[i+1], &amp;tint_color ) == <br/> argv[i+1] ) <br/> show_warning( &quot;unable to parse tint color - &quot; <br/> &quot;default used: #%8.8lX&quot;, <br/> (unsigned long)tint_color ); <br/> break ; <br/> case 'g' : /* see ASTile.2 : */ <br/> geom_flags = XParseGeometry( argv[i+1], <br/> &amp;tile_x, &amp;tile_y, <br/> &amp;tile_width, <br/> &amp;tile_height ); <br/> break ; <br/> } <br/> ++i ; <br/> }else <br/> image_file = argv[i] ; <br/> } <br/> }else <br/> { <br/> show_warning( &quot;no image file or tint color specified - &quot; <br/> &quot;defaults used: \&quot;%s\&quot; #%8.8lX&quot;, <br/> image_file, (unsigned long)tint_color ); <br/> usage(); <br/> }</p>
<p> <br/> /* see ASView.2 : */ <br/> im = file2ASImage( image_file, 0xFFFFFFFF, SCREEN_GAMMA, 0, getenv(&quot;IMAGE_PATH&quot;), NULL );</p>
<p> <br/> /* Making sure tiling geometry is sane : */ <br/> if( !get_flags(geom_flags, XValue ) ) <br/> tile_x = im-&gt;width/2 ; <br/> if( !get_flags(geom_flags, YValue ) ) <br/> tile_y = im-&gt;height/2 ; <br/> if( !get_flags(geom_flags, WidthValue ) ) <br/> tile_width = im-&gt;width*2 ; <br/> if( !get_flags(geom_flags, HeightValue ) ) <br/> tile_height = im-&gt;height*2; <br/> printf( &quot;%s: tiling image \&quot;%s\&quot; to &quot; <br/> &quot;%dx%d%+d%+d tinting with #%8.8lX\n&quot;, <br/> get_application_name(), image_file, tile_width, tile_height, <br/> tile_x, tile_y, (unsigned long)tint_color );</p>
<p> <br/> if( im != NULL ) <br/> { <br/> /* see ASView.3 : */ <br/> asv = create_asvisual( dpy, screen, depth, NULL ); <br/> w = None ; #ifndef X_DISPLAY_MISSING <br/> /* see ASView.4 : */ <br/> w = create_top_level_window( asv, DefaultRootWindow(dpy), 32, 32, <br/> tile_width, tile_height, 1, 0, NULL, <br/> &quot;ASTile&quot;, image_file ); <br/> if( w != None ) <br/> { <br/> Pixmap p ; <br/> ASImage *tinted_im ;</p>
<p> <br/> XMapRaised (dpy, w); <br/> /* see ASTile.3 : */ <br/> tinted_im = tile_asimage( asv, im, tile_x, tile_y, <br/> tile_width, tile_height, <br/> tint_color, ASA_XImage, 0, <br/> ASIMAGE_QUALITY_TOP ); <br/> destroy_asimage( &amp;im ); <br/> /* see ASView.5 : */ <br/> p = asimage2pixmap( asv, DefaultRootWindow(dpy), tinted_im, <br/> NULL, True ); <br/> destroy_asimage( &amp;tinted_im ); <br/> /* see common.c: set_window_background_and_free() : */ <br/> p = set_window_background_and_free( w, p ); <br/> } <br/> /* see common.c: wait_closedown() : */ <br/> wait_closedown(w); <br/> dpy = NULL; #else <br/> { <br/> ASImage *tinted_im ; <br/> /* see ASTile.3 : */ <br/> tinted_im = tile_asimage( asv, im, tile_x, tile_y, <br/> tile_width, tile_height, <br/> tint_color, ASA_ASImage, 0, <br/> ASIMAGE_QUALITY_TOP ); <br/> destroy_asimage( &amp;im ); <br/> /* writing result into the file */ <br/> ASImage2file( tinted_im, NULL, &quot;astile.jpg&quot;, ASIT_Jpeg, NULL ); <br/> destroy_asimage( &amp;tinted_im ); <br/> } #endif <br/> } <br/> return 0 ; } <br/>
</p>
<p> <br/> libAfterImage/tutorials/ASTile.1 [3.1]</p> <h2>SYNOPSIS</h2><p>Step 1. Color parsing. <br/>
</p>
 <h2>DESCRIPTION</h2><p>libAfterImage utilizes function provided by libAfterBase for color parsing. In case libAfterBase is unavailable - libAfterImage includes its own copy of that function. This function differs from standard XParseColor in a way that it allows for parsing of alpha channel in addition to red, green and blue. It autodetects if value include alpha channel or not, using the following logic: If number of hex digits in color spec is divisible by 4 and is not equal to 12 then first digits are treated as alpha channel. In case named color is specified or now apha channel is specified alpha value of 0xFF will be used, marking this color as solid. <br/>
</p>
 <h2>EXAMPLE</h2><p> if( parse_argb_color( argv[i+1], &amp;tint_color ) == argv[i+1] ) <br/> show_warning( &quot;unable to parse tint color - default used: #%8.8X&quot;, <br/> tint_color ); <br/>
</p>
 <h2>NOTES</h2><p>On success parse_argb_color returns pointer to the character immidiately following color specification in original string. Therefore test for returned value to be equal to original string will can be used to detect error. <br/>
</p>
 <h2>SEE ALSO</h2><p>libAfterBase, parse_argb_color(), ARGB32 <br/> libAfterImage/tutorials/ASTile.2 [3.2]</p> <h2>SYNOPSIS</h2><p>Step 2. Parsing the geometry. <br/>
</p>
 <h2>DESCRIPTION</h2><p>Geometry can be specified in WIDTHxHEIGHT+X+Y format. Accordingly we use standard X function to parse it: XParseGeometry. Returned flags tell us what values has been specified. We only have to fill the rest with some sensible defaults. Default x is width/2, y is height/2, and default size is same as image's width. <br/>
</p>
 <h2>EXAMPLE</h2><p> geom_flags = XParseGeometry ( argv[i+1], &amp;tile_x, &amp;tile_y, <br/> &amp;tile_width, &amp;tile_height ); <br/>
</p>
 <h2>SEE ALSO</h2><p>ASScale.1 <br/> libAfterImage/tutorials/ASTile.3 [3.3]</p> <h2>SYNOPSIS</h2><p>Step 3. Actuall tiling of the image. <br/>
</p>
 <h2>DESCRIPTION</h2><p>Actuall tiling is quite simple - just call tile_asimage and it will generate new ASImage containing tiled and tinted image. For the sake of example we set quality to TOP, but normally GOOD quality is quite sufficient, and is a default. Again, compression is set to 0 since we do not intend to store image for long time. Even better we don't need to store it at all - all we need is XImage, so we can transfer it to the server easily. That is why to_xim argument is set to ASA_XImage. As the result obtained ASImage will not have any data in its buffers, but it will have ximage member set to point to valid XImage. Subsequently we enjoy that convenience, by setting use_cached to True in call to asimage2pixmap(). That ought to save us a lot of processing.</p>
<p>Tinting works in both directions - it can increase intensity of the color or decrease it. If any particular channel of the tint_color is greater then 127 then intensity is increased, otherwise its decreased. <br/>
</p>
 <h2>EXAMPLE</h2><p>tinted_im = tile_asimage( asv, im, tile_x, tile_y, <br/> tile_width, tile_height, <br/> tint_color, <br/> ASA_XImage, 0, ASIMAGE_QUALITY_TOP ); destroy_asimage( &amp;im ); <br/>
</p>
  <h2>SEE ALSO</h2><p>tile_asimage(). <br/>
</p>
