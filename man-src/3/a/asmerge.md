---
title: "asmerge(3)"
name: "asmerge"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asmerge/"
description: "asmerge – demonstrates blending of multiple image using different algorithms libAfterImage/tutorials/ASMerge"
---

<p><b>asmerge</b> - demonstrates blending of multiple image using different algorithms libAfterImage/tutorials/ASMerge</p>  <h2>SYNOPSIS</h2>
<pre><code>Scaling and blending of arbitrary number of images using libAfterImage.</code></pre><h2>DESCRIPTION</h2><p>We will attempt to interpret command line arguments as sequence of image filenames, geometries and blending types. We'll then try and load all the images, scaling first one to requested size, and blending others at specifyed locations of the first image. We then display the result in simple window. After that we would want to wait, until user closes our window.</p>
<p>New steps described in this tutorial are : Step 1. Layers. Step 2. Merging methods. Step 3. Layer parameters. Step 4. Actual blending of the set of images. <br/>
</p>
 <h2>SEE ALSO</h2><p>Tutorial 1: ASView - explanation of basic steps needed to use <br/> libAfterImage and some other simple things. Tutorial 2: ASScale - image scaling basics. Tutorial 3: ASTile - image tiling and tinting <br/>
</p>
 <h2>SOURCE</h2><p> <br/> #include &quot;../afterbase.h&quot; #include &quot;../afterimage.h&quot; #include &quot;common.h&quot;</p>
<p>char *burning_rose[] = { <br/> &quot;asmerge&quot;, <br/> &quot;rose512.jpg&quot;, <br/> &quot;add&quot;, <br/> &quot;back.xpm:512x386&quot;, <br/> &quot;hue&quot;, <br/> &quot;fore.xpm:512x386&quot; };</p>
<p>void usage() { <br/> printf( &quot;Usage: asmerge [-h]|[image op1 image1 [op2 image2 [...]]]\n&quot;); <br/> printf( &quot;Where: image - is background image filename\n&quot;); <br/> printf( &quot; image1 - is first overlay's filename\n&quot;); <br/> printf( &quot; op1,op2,... - overlay operation.&quot; <br/> &quot; Supported operations are :\n&quot;); <br/> list_scanline_merging( stdout, <br/> &quot; %-15.15s- %s\n&quot;); }</p>
<p>int main(int argc, char* argv[]) { <br/> Display *dpy = NULL; <br/> ASVisual *asv ; <br/> int screen = 0, depth = 0; <br/> int to_width = 1, to_height = 1; <br/> ASImageLayer *layers ; <br/> int layers_num = 0, i; <br/> ASImage *merged_im ;</p>
<p> <br/> /* see ASView.1 : */ <br/> set_application_name( argv[0] ); #if (HAVE_AFTERBASE_FLAG==1) <br/> set_output_threshold(OUTPUT_LEVEL_DEBUG); #endif <br/> if( argc == 2 &amp;&amp; strncmp(argv[1],&quot;-h&quot;, 2) == 0 ) <br/> { <br/> usage(); <br/> return 0; <br/> } <br/> if( argc &lt;= 3 ) <br/> { <br/> show_error( &quot;not enough arguments, please see usage:%s&quot;, &quot; &quot;); <br/> usage() ; <br/> printf( &quot;Using the default, \&quot;The Burning Rose\&quot;, composition :\n&quot;); <br/> printf( &quot;\n\trose512.jpg add back.xpm:512x386 hue &quot; <br/> &quot;fore.xpm:512x386\n&quot;); <br/> argv = &amp;(burning_rose[0]) ; <br/> argc = 6; <br/> }</p>
<p>#ifndef X_DISPLAY_MISSING <br/> dpy = XOpenDisplay(NULL); <br/> _XA_WM_DELETE_WINDOW = XInternAtom( dpy, &quot;WM_DELETE_WINDOW&quot;, False); <br/> screen = DefaultScreen(dpy); <br/> depth = DefaultDepth( dpy, screen ); #endif <br/> /* see ASView.3 : */ <br/> asv = create_asvisual( dpy, screen, depth, NULL );</p>
<p> <br/> /* see ASMerge.1 : */ <br/> layers = safecalloc( argc/2, sizeof(ASImageLayer) );</p>
<p> <br/> for( i = 1 ; i &lt; argc ; i++ ) <br/> { <br/> int x = 0, y = 0; <br/> unsigned int width, height ; <br/> int geom_flags = 0 ; <br/> char *separator; <br/> char *filename ; <br/> /* see ASMerge.2 */ <br/> if( i &gt; 1 ) <br/> { <br/> /* see blend_scanlines_name2func() : */ <br/> if((layers[layers_num].merge_scanlines = <br/> blend_scanlines_name2func( argv[i] )) == NULL ) <br/> continue ; <br/> if( ++i &gt;= argc ) <br/> break; <br/> } <br/> if( (separator = strchr( argv[i], ':' )) != NULL ) <br/> { /* see ASTile.1 : */ <br/> geom_flags = XParseGeometry( separator+1, <br/> &amp;x, &amp;y, &amp;width, &amp;height); <br/> filename = mystrndup( argv[i], separator-argv[i] ); <br/> }else <br/> filename = argv[i] ; <br/> layers[layers_num].im = file2ASImage( filename, 0xFFFFFFFF, <br/> SCREEN_GAMMA, 100, getenv(&quot;IMAGE_PATH&quot;), NULL ); <br/> if( filename != argv[i] ) <br/> free( filename ); <br/> if( layers[layers_num].im != NULL ) <br/> { <br/> if( !get_flags(geom_flags, WidthValue) ) <br/> width = layers[layers_num].im-&gt;width ; <br/> if( !get_flags(geom_flags, HeightValue) ) <br/> height = layers[layers_num].im-&gt;height ; <br/> /* see ASMerge.3 : */ <br/> if( layers[layers_num].merge_scanlines == NULL ) <br/> layers[layers_num].merge_scanlines = <br/> alphablend_scanlines ; <br/> layers[layers_num].clip_width = width ; <br/> layers[layers_num].clip_height = height ; <br/> if( layers_num &gt; 0 ) <br/> { <br/> layers[layers_num].dst_x = x ; <br/> layers[layers_num].dst_y = y ; <br/> }else <br/> { <br/> to_width = width ; <br/> to_height = height ; <br/> if( width != layers[layers_num].im-&gt;width || <br/> height != layers[layers_num].im-&gt;height ) <br/> { <br/> ASImage *scaled_bottom ; <br/> /* see ASScale.2 : */ <br/> scaled_bottom = scale_asimage( asv, <br/> layers[layers_num].im, <br/> width, height, <br/> False, 100, <br/> ASIMAGE_QUALITY_DEFAULT ); <br/> destroy_asimage( &amp;(layers[layers_num].im) ); <br/> layers[layers_num].im = scaled_bottom ; <br/> } <br/> } <br/> ++layers_num ; <br/> } <br/> }</p>
<p> <br/> if( layers_num &lt;= 0 ) <br/> { <br/> show_error( &quot;there is no images to merge. Aborting&quot;); <br/> return 2; <br/> }</p>
<p> <br/> /* see ASMerge.4 */ <br/> merged_im = merge_layers( asv, layers, layers_num, <br/> to_width, to_height, #ifndef X_DISPLAY_MISSING <br/> ASA_XImage, #else <br/> ASA_ASImage, #endif <br/> 0, ASIMAGE_QUALITY_DEFAULT ); <br/> while( --layers_num &gt;= 0 ) <br/> destroy_asimage( &amp;(layers[layers_num].im) ); <br/> free( layers );</p>
<p> <br/> if( merged_im ) <br/> { #ifndef X_DISPLAY_MISSING <br/> /* see ASView.4 : */ <br/> Window w = create_top_level_window( asv, DefaultRootWindow(dpy), <br/> 32, 32, <br/> to_width, to_height, <br/> 1, 0, NULL, <br/> &quot;ASMerge&quot;, NULL ); <br/> if( w != None ) <br/> { <br/> Pixmap p ;</p>
<p> <br/> XMapRaised (dpy, w); <br/> /* see ASView.5 : */ <br/> p = asimage2pixmap( asv, DefaultRootWindow(dpy), merged_im, <br/> NULL, True );</p>
<p> <br/> destroy_asimage( &amp;merged_im ); <br/> /* see common.c: set_window_background_and_free() : */ <br/> p = set_window_background_and_free( w, p ); <br/> /* see common.c: wait_closedown() : */ <br/> } <br/> wait_closedown(w); <br/> dpy = NULL; #else <br/> /* writing result into the file */ <br/> ASImage2file( merged_im, NULL, &quot;asmerge.jpg&quot;, ASIT_Jpeg, NULL ); <br/> destroy_asimage( &amp;merged_im ); #endif <br/> } #ifdef DEBUG_ALLOCS <br/> build_xpm_colormap(NULL); <br/> print_unfreed_mem(); #endif <br/> return 0 ; } <br/>
</p>
<p> <br/> libAfterImage/tutorials/ASMerge.1 [4.1]</p> <h2>SYNOPSIS</h2><p>Step 1. Layers. <br/>
</p>
 <h2>DESCRIPTION</h2><p>libAfterImage performs blending/merging of different images, using arrays of ASImageLayer structures, with first element representing the bottommost image. Each structure specifies exact position on resulting image where overlay should be blended to, tint of the overlay, size, to which overlay should be tiled, overlay's origin, and overlay's background color. Arbitrary number of layers can be merged whithin single run.</p>
<p>Accordingly all that is needed to merge bunch of images is to create array of ASImageLayer structures and fill it up appropriately. <br/>
</p>
 <h2>EXAMPLE</h2><p> layers = safecalloc( argc/2, sizeof(ASImageLayer) ); <br/> libAfterImage/tutorials/ASMerge.2 [4.2]</p> <h2>SYNOPSIS</h2><p>Step 2. Merging methods. <br/>
</p>
 <h2>DESCRIPTION</h2><p>Each layer can be merged in using its own method. There are about 15 different methods implemented in libAfterImage, and user app can implement other methods of its own. To specify method all that is needed is to set merge_scanlines member of ASImageLayer to pointer to the function, implementing specific method.</p>
<p>libAfterImage provides facility to parse method name strings into actuall function pointers. That could be used to simplifi scripting, etc. <br/>
</p>
 <h2>EXAMPLE</h2><p> if((layers[layers_num].merge_scanlines = <br/> blend_scanlines_name2func( argv[i] )) == NULL ) <br/> continue ; NOTE All layers MUST have valid merge_scanlines pointer, even the bottommost layer, despite the fact that it has nothing to be merged with. If merge_scanlines is set to NULL - this layer will be ignored. That could be used to turn on/off particular layers. <br/> libAfterImage/tutorials/ASMerge.3 [4.3]</p> <h2>SYNOPSIS</h2><p>Step 3. Layer parameters. <br/>
</p>
 <h2>DESCRIPTION</h2><p>Several ASImageLayer members are mandatory and cannot be set to 0. Such as : im - image to be merged; clip_width, clip_height - this will be used to tile the image; merge_scanlines - must be set to a pointer to the function implementing merging method. If any of this is set to 0 - then layer will be ignored. The rest of the parameters are optional. Note thou that tint parameter will tint overlay's RGB components and alpha component, as the result it could be used to make opaque images - semitransparent. <br/>
</p>
 <h2>EXAMPLE</h2><p> if( layers[layers_num].merge_scanlines == NULL ) <br/> layers[layers_num].merge_scanlines = <br/> alphablend_scanlines ; <br/> layers[layers_num].clip_width = width ; <br/> layers[layers_num].clip_height = height ; <br/> if( layers_num &gt; 0 ) <br/> { <br/> layers[layers_num].dst_x = x ; <br/> layers[layers_num].dst_y = y ; <br/> } <br/> libAfterImage/tutorials/ASMerge.4 [4.4]</p> <h2>SYNOPSIS</h2><p>Step 4. Actual blending of the set of images. <br/>
</p>
 <h2>DESCRIPTION</h2><p>After set of layers has been prepared - it can be passed to merge_layers() function, that will create new ASImage of specifyed size, and then blend all the layers together to fill this image. <br/>
</p>
 <h2>EXAMPLE</h2><p> merged_im = merge_layers( asv, layers, layers_num, <br/> to_width, to_height, <br/> ASA_ASImage, 0, <br/> ASIMAGE_QUALITY_DEFAULT ); <br/> while( --layers_num &gt;= 0 ) <br/> destroy_asimage( &amp;(layers[layers_num].im) ); <br/> free( layers ); <br/>
</p>
 <h2>NOTES</h2><p>After we've blended layers - we no longer need ASImageLayer array. So proceeding to clean it up, by destroying overlay AsImages first, and then freeing array itself. <br/>
</p>
 <h2>SEE ALSO</h2><p>merge_asimage(). <br/>
</p>
