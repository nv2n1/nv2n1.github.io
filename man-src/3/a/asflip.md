---
title: "asflip(3)"
name: "asflip"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asflip/"
description: "asflip – demonstrates flipping image in 90 degree increments libAfterImage/tutorials/ASFlip"
---

<p><b>asflip</b> - demonstrates flipping image in 90 degree increments libAfterImage/tutorials/ASFlip</p>  <h2>SYNOPSIS</h2>
<pre><code>libAfterImage application for image rotation.</code></pre><h2>DESCRIPTION</h2><p>New steps described in this tutorial are : ASFlip.1. Flip value. ASFlip.2. Rotating ASImage. <br/>
</p>
 <h2>SEE ALSO</h2><p>Tutorial 1: ASView - explanation of basic steps needed to use <br/> libAfterImage and some other simple things. Tutorial 2: ASScale - image scaling basics. Tutorial 3: ASTile - image tiling and tinting. Tutorial 4: ASMerge - scaling and blending of arbitrary number of <br/> images. Tutorial 5: ASGrad - drawing multipoint linear gradients. <br/>
</p>
 <h2>SOURCE</h2><p> <br/> #include &quot;../afterbase.h&quot; #include &quot;../afterimage.h&quot; #include &quot;common.h&quot;</p>
<p>void usage() { <br/> printf( &quot;Usage: asflip [-h]|[[-f flip]|[-m vertical] &quot; <br/> &quot;[-g geom] image]&quot;); <br/> printf( &quot;\nWhere: image - is image filename\n&quot;); <br/> printf( &quot; flip - rotation angle in degrees. &quot; <br/> &quot;90, 180 and 270 degrees supported\n&quot;); <br/> printf( &quot; geom - source image is tiled using this geometry, &quot; <br/> &quot;prior to rotation\n&quot;); <br/> printf( &quot; vertical - 1 - mirror image in vertical direction, &quot; <br/> &quot;0 - horizontal\n&quot;); }</p>
<p>int main(int argc, char* argv[]) { <br/> Display *dpy = NULL; <br/> ASVisual *asv ; <br/> int screen = 0 , depth = 0 ; <br/> char *image_file = &quot;rose512.jpg&quot; ; <br/> int flip = FLIP_VERTICAL; <br/> Bool vertical = False, mirror = False ; <br/> int tile_x, tile_y, geom_flags = 0; <br/> unsigned int tile_width, tile_height ; <br/> ASImage *im = NULL; <br/> ASImage *flipped_im = NULL ;</p>
<p> <br/> /* see ASView.1 : */ <br/> set_application_name( argv[0] );</p>
<p> <br/> if( argc &gt; 1 ) <br/> { <br/> int i = 1 ; <br/> if( strcmp( argv[1], &quot;-h&quot; ) == 0 ) <br/> { <br/> usage(); <br/> return 0; <br/> } <br/> for( i = 1 ; i &lt; argc ; i++ ) <br/> { <br/> if( argv[i][0] == '-' &amp;&amp; i &lt; argc-1 ) <br/> { <br/> switch(argv[i][1]) <br/> { <br/> case 'm' : <br/> mirror = True; <br/> vertical = atoi(argv[i+1]) ; <br/> break ; <br/> case 'f' : /* see ASFlip.1 */ <br/> mirror = False; <br/> flip = atoi(argv[i+1])/90 ; <br/> break ; <br/> case 'g' : /* see ASTile.2 : */ <br/> geom_flags = XParseGeometry( argv[i+1], <br/> &amp;tile_x, &amp;tile_y, <br/> &amp;tile_width, <br/> &amp;tile_height ); <br/> break ; <br/> } <br/> ++i ; <br/> }else <br/> image_file = argv[i] ; <br/> } <br/> }else <br/> usage();</p>
<p>#ifndef X_DISPLAY_MISSING <br/> dpy = XOpenDisplay(NULL); <br/> _XA_WM_DELETE_WINDOW = XInternAtom( dpy, &quot;WM_DELETE_WINDOW&quot;, False); <br/> screen = DefaultScreen(dpy); <br/> depth = DefaultDepth( dpy, screen ); #endif <br/> /* see ASView.2 : */ <br/> im = file2ASImage( image_file, 0xFFFFFFFF, SCREEN_GAMMA, 0, getenv(&quot;IMAGE_PATH&quot;), NULL ); <br/> if( im == NULL ) <br/> return 1;</p>
<p> <br/> /* Making sure tiling geometry is sane : */ <br/> if( !get_flags(geom_flags, XValue ) ) <br/> tile_x = 0 ; <br/> if( !get_flags(geom_flags, YValue ) ) <br/> tile_y = 0 ; <br/> if( !get_flags(geom_flags, WidthValue ) ) <br/> { <br/> if( !mirror ) <br/> tile_width = (get_flags(flip,FLIP_VERTICAL))? <br/> im-&gt;height:im-&gt;width ; <br/> else <br/> tile_width = im-&gt;width ; <br/> } <br/> if( !get_flags(geom_flags, HeightValue ) ) <br/> { <br/> if( !mirror ) <br/> tile_height = (get_flags(flip,FLIP_VERTICAL))? <br/> im-&gt;width:im-&gt;height; <br/> else <br/> tile_height = im-&gt;height ; <br/> } <br/> printf( &quot;%s: tiling image \&quot;%s\&quot; to %dx%d%+d%+d and then &quot; <br/> &quot;flipping it by %d degrees\n&quot;, <br/> get_application_name(), image_file, <br/> tile_width, tile_height,tile_x, tile_y, flip*90 );</p>
<p> <br/> /* see ASView.3 : */ <br/> asv = create_asvisual( dpy, screen, depth, NULL );</p>
<p> <br/> /* see ASFlip.2 : */ <br/> if( !mirror ) <br/> flipped_im = flip_asimage( asv, im, <br/> tile_x, tile_y, <br/> tile_width, tile_height, <br/> flip, <br/> ASA_ASImage, 0, <br/> ASIMAGE_QUALITY_DEFAULT ); <br/> else <br/> flipped_im = mirror_asimage(asv, im, <br/> tile_x, tile_y, <br/> tile_width, tile_height, <br/> vertical, <br/> ASA_ASImage, 0, <br/> ASIMAGE_QUALITY_DEFAULT ); <br/> destroy_asimage( &amp;im );</p>
<p> <br/> if( flipped_im ) <br/> { #ifndef X_DISPLAY_MISSING <br/> /* see ASView.4 : */ <br/> Window w = create_top_level_window( asv, DefaultRootWindow(dpy), <br/> 32, 32, <br/> tile_width, tile_height, <br/> 1, 0, NULL, <br/> &quot;ASFlip&quot;, image_file ); <br/> if( w != None ) <br/> { <br/> Pixmap p ;</p>
<p> <br/> XMapRaised (dpy, w); <br/> /* see ASView.5 : */ <br/> p = asimage2pixmap( asv, DefaultRootWindow(dpy), flipped_im, <br/> NULL, True ); <br/> destroy_asimage( &amp;flipped_im ); <br/> /* see common.c: set_window_background_and_free() : */ <br/> p = set_window_background_and_free( w, p ); <br/> /* see common.c: wait_closedown() : */ <br/> } <br/> wait_closedown(w); <br/> dpy = NULL; #else <br/> /* writing result into the file */ <br/> ASImage2file( flipped_im, NULL, &quot;asflip.jpg&quot;, ASIT_Jpeg, NULL ); <br/> destroy_asimage( &amp;flipped_im ); #endif <br/> } <br/> return 0 ; } <br/>
</p>
<p> <br/> libAfterImage/tutorials/ASFlip.1 [6.1]</p> <h2>SYNOPSIS</h2><p>Step 1. Flip value. <br/>
</p>
 <h2>DESCRIPTION</h2><p>libAfterImage provides facility for rotating images in 90 degree increments - flipping essentially. Accordingly flip parameter could have 4 values - 0, -90, -180, -270 degrees. <br/>
</p>
 <h2>EXAMPLE</h2><p> flip = atoi(argv[2])/90; <br/>
</p>
 <h2>SEE ALSO</h2><p>flip <br/> libAfterImage/tutorials/ASFlip.2 [6.2]</p> <h2>SYNOPSIS</h2><p>Step 2. Flipping ASImage. <br/>
</p>
 <h2>DESCRIPTION</h2><p>Flipping can actually be combined with offset and tiling. Original image gets tiled to supplied rectangle, and then gets rotated to requested degree. <br/>
</p>
 <h2>EXAMPLE</h2><p> flipped_im = flip_asimage(asv, im, <br/> tile_x, tile_y, <br/> tile_width, tile_height, <br/> flip, <br/> ASA_XImage,0, <br/> ASIMAGE_QUALITY_DEFAULT ); <br/> destroy_asimage( &amp;im ); <br/>
</p>
 <h2>NOTES</h2><p>As far as we need to render rotated image right away - we set to_xim parameter to True, so that image will be rotated into XImage. Right after rotation is done - we can destroy original image. <br/>
</p>
 <h2>SEE ALSO</h2><p>flip_asimage() <br/>
</p>
