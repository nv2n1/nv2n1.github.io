---
title: "asview(3)"
name: "asview"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asview/"
description: "asview – demonstrates loading and displaying of images libAfterImage/tutorials/ASView"
---

<p><b>asview</b> - demonstrates loading and displaying of images libAfterImage/tutorials/ASView</p>  <h2>SYNOPSIS</h2>
<pre><code>Simple image viewer based on libAfterImage.</code></pre><h2>DESCRIPTION</h2><p>All we want to do here is to get image filename from the command line, then load this image, and display it in simple window. After that we would want to wait, until user closes our window. <br/>
</p>
 <h2>SOURCE</h2><p> <br/> #define DO_CLOCKING</p>
<p>#include &quot;../afterbase.h&quot; #include &quot;../afterimage.h&quot; #include &quot;common.h&quot;</p>
<p>#ifdef DO_CLOCKING #if TIME_WITH_SYS_TIME # include &lt;sys/time.h&gt; # include &lt;time.h&gt; #else # if HAVE_SYS_TIME_H # include &lt;sys/time.h&gt; # else # include &lt;time.h&gt; # endif #endif #endif</p>

<p>void usage() { <br/> printf( &quot;Usage: asview [-h]|[image]\n&quot;); <br/> printf( &quot;Where: image - filename of the image to display.\n&quot;); }</p>

<p>int main(int argc, char* argv[]) { <br/> char *image_file = &quot;rose512.jpg&quot; ; <br/> ASImage *im ; <br/> ASVisual *asv ; <br/> int screen = 0, depth = 24; <br/> Display *dpy = NULL;</p>
<p> <br/> /* see ASView.1 : */ <br/> set_application_name( argv[0] ); #if (HAVE_AFTERBASE_FLAG==1) <br/> set_output_threshold(OUTPUT_LEVEL_DEBUG); #ifdef DEBUG_ALLOCS <br/> fprintf( stderr, &quot;have DEBUG_ALLOCS\n&quot;); #endif #ifdef AFTERBASE_DEBUG_ALLOCS <br/> fprintf( stderr, &quot;have AFTERBASE_DEBUG_ALLOCS\n&quot;); #endif #endif</p>
<p> <br/> if( argc &gt; 1 ) <br/> { <br/> if( strcmp( argv[1], &quot;-h&quot; ) == 0 ) <br/> { <br/> usage(); <br/> return 0; <br/> } <br/> image_file = argv[1] ; <br/> }else <br/> { <br/> show_warning( &quot;Image filename was not specified. &quot; <br/> &quot;Using default: \&quot;%s\&quot;&quot;, image_file ); <br/> usage(); <br/> } #ifndef X_DISPLAY_MISSING <br/> dpy = XOpenDisplay(NULL); <br/> XSynchronize (dpy, True); <br/> _XA_WM_DELETE_WINDOW = XInternAtom( dpy, &quot;WM_DELETE_WINDOW&quot;, <br/> False); <br/> screen = DefaultScreen(dpy); <br/> depth = DefaultDepth( dpy, screen ); #endif <br/> /* see ASView.3 : */ <br/> asv = create_asvisual( dpy, screen, depth, NULL ); <br/> /* asv = create_asvisual_for_id( dpy, screen, depth, 0x28, None, NULL ); */</p>
<p> <br/> /* see ASView.2 : */ <br/> im = file2ASImage( image_file, 0xFFFFFFFF, SCREEN_GAMMA, 0, getenv(&quot;IMAGE_PATH&quot;), NULL );</p>
<p> <br/> /* The following could be used to dump JPEG version of the image into <br/> * stdout : */ <br/> /* ASImage2file( im, NULL, NULL, ASIT_Jpeg, NULL ); <br/> ASImage2file( im, NULL, &quot;asview.png&quot;, ASIT_Png, NULL ); <br/> ASImage2file( im, NULL, &quot;asview.gif&quot;, ASIT_Gif, NULL ); <br/> */</p>
<p> <br/> if( im != NULL ) <br/> { #ifndef X_DISPLAY_MISSING <br/> Window w ; #if 0 <br/> /* test example for get_asimage_channel_rects() : */ <br/> XRectangle *rects ; unsigned int rects_count =0; int i ; <br/> rects = get_asimage_channel_rects( im, IC_ALPHA, 10, <br/> &amp;rects_count ); <br/> fprintf( stderr, &quot; %d rectangles generated : \n&quot;, rects_count ); <br/> for( i = 0 ; i &lt; rects_count ; ++i ) <br/> fprintf( stderr, &quot;\trect[%d]=%dx%d%+d%+d;\n&quot;, <br/> i, rects[i].width, rects[i].height, <br/> rects[i].x, rects[i].y ); #endif</p>

<p>#if 0 <br/> /* test example for fill_asimage : */ <br/> fill_asimage(asv, im, 0, 0, 50, 50, 0xFFFF0000); <br/> fill_asimage(asv, im, 50, 50, 100, 50, 0xFFFF0000); <br/> fill_asimage(asv, im, 0, 100, 200, 50, 0xFFFF0000); <br/> fill_asimage(asv, im, 150, 0, 50, 50, 0xFFFF0000); #endif #if 0 <br/> /* test example for conversion to argb32 :*/ <br/> { <br/> ASImage *tmp = tile_asimage( asv, im, 0, 0, im-&gt;width, im-&gt;height, TINT_NONE, ASA_ARGB32, <br/> 0, ASIMAGE_QUALITY_DEFAULT ); <br/> destroy_asimage( &amp;im ); <br/> set_flags( tmp-&gt;flags, ASIM_DATA_NOT_USEFUL|ASIM_XIMAGE_NOT_USEFUL ); <br/> im = tmp ; <br/> } #endif <br/> /* see ASView.4 : */ <br/> w = create_top_level_window( asv, DefaultRootWindow(dpy), 32, 32, <br/> im-&gt;width, im-&gt;height, 1, 0, NULL, <br/> &quot;ASView&quot;, image_file ); <br/> if( w != None ) <br/> { <br/> Pixmap p ;</p>
<p> <br/> XMapRaised (dpy, w); <br/> XSync(dpy,False); <br/> /* see ASView.5 : */ <br/> p = create_visual_pixmap( asv, DefaultRootWindow(dpy), im-&gt;width, im-&gt;height, 0 );</p>
<p> <br/> { <br/> START_TIME(started); <br/> /* for( int i = 0 ; i &lt; 100 ; ++i ) To test performance! */ <br/> asimage2drawable( asv, p, im, NULL, 0, 0, 0, 0, im-&gt;width, im-&gt;height, False); <br/> SHOW_TIME(&quot;&quot;, started); <br/> } <br/> /* print_storage(NULL); */ <br/> destroy_asimage( &amp;im ); <br/> /* see common.c:set_window_background_and_free(): */ <br/> p = set_window_background_and_free( w, p ); <br/> } <br/> /* see common.c: wait_closedown() : */ <br/> wait_closedown(w); <br/> dpy = NULL;</p>
<p> <br/> /* no longer need this - lets clean it up :*/ <br/> destroy_asvisual( asv, False ); <br/> asv = NULL ;</p>
<p>#else <br/> /* writing result into the file */ <br/> ASImage2file( im, NULL, &quot;asview.png&quot;, ASIT_Png, NULL ); #endif <br/> }</p>
<p>#ifdef DEBUG_ALLOCS <br/> /* different cleanups of static memory pools : */ <br/> flush_ashash_memory_pool(); <br/> asxml_var_cleanup(); <br/> custom_color_cleanup(); <br/> build_xpm_colormap( NULL ); <br/> flush_default_asstorage(); <br/> /* requires libAfterBase */ <br/> print_unfreed_mem(); #endif</p>
<p> <br/> return 0 ; } <br/>
</p>
<p> <br/> libAfterImage/tutorials/ASView.1 [1.1]</p> <h2>SYNOPSIS</h2><p>Step 1. Initialization. <br/>
</p>
 <h2>DESCRIPTION</h2><p>libAfterImage requires only 2 global things to be setup, and both of those are inherited from libAfterBase: dpy - pointer to open X display- naturally that is something we cannot live without; application name - used in all the text output, such as error and warning messages and also debugging messages if such are enabled. The following two line are about all that is required to setup both of this global variables : <br/>
</p>
 <h2>EXAMPLE</h2><p> set_application_name( argv[0] ); <br/> dpy = XOpenDisplay(NULL); <br/>
</p>
 <h2>NOTES</h2><p>First line is setting up application name from command line's program name. Second opens up X display specified in DISPLAY env. variable. Naturally based on application purpose different parameters can be passed to these functions, such as some custom display string. <br/>
</p>
 <h2>SEE ALSO</h2><p>libAfterBase, set_application_name(), XOpenDisplay(), Display, <br/> libAfterImage/tutorials/ASView.2 [1.2]</p> <h2>SYNOPSIS</h2><p>Step 2. Loading image file. <br/>
</p>
 <h2>DESCRIPTION</h2><p>At this point we are ready to load image from file into memory. Since libAfterImage does not use any X facilities to store image - we don't have to create any window or anything else yet. Even dpy is optional here - it will only be used to try and parse names of colors from .XPM images. <br/>
</p>
 <h2>EXAMPLE</h2><p> im = file2ASImage( image_file, 0xFFFFFFFF, SCREEN_GAMMA, 0, NULL); <br/>
</p>
 <h2>NOTES</h2><p>We used compression set to 0, as we do not intend to store image in memory for any considerable amount of time, and we want to avoid additional processing overhead related to image compression. If image was loaded successfully, which is indicated by returned pointer being not NULL, we can proceed to creation of the window and displaying of the image. <br/>
</p>
 <h2>SEE ALSO</h2><p>file2ASImage() <br/> libAfterImage/tutorials/ASView.3 [1.3]</p> <h2>SYNOPSIS</h2><p>Step 3. Preparation of the visual. <br/>
</p>
 <h2>DESCRIPTION</h2><p>At this point we have to obtain Visual information, as window creation is highly dependent on Visual being used. In fact when X creates a window it ties it to a particular Visual, and all its attributes, such as colormap, pixel values, pixmaps, etc. must be associated with the same Visual. Accordingly we need to acquire ASVisual structure, which is our abstraction layer from them naughty X Visuals. : <br/>
</p>
 <h2>EXAMPLE</h2><p> asv = create_asvisual( dpy, screen, depth, NULL ); <br/>
</p>
 <h2>NOTES</h2><p>If any Window or Pixmap is created based on particular ASVisual, then this ASVisual structure must not be destroyed until all such Windows and Pixmaps are destroyed. <br/>
</p>
 <h2>SEE ALSO</h2><p>See create_asvisual() for details. <br/> libAfterImage/tutorials/ASView.4 [1.4]</p> <h2>SYNOPSIS</h2><p>Step 4. Preparation of the window. <br/>
</p>
 <h2>DESCRIPTION</h2><p>Creation of top level window consists of several steps of its own: a) create the window of desired size and placement b) set ICCCM hints on the window c) select appropriate events on the window c) map the window. First two steps has been moved out into create_top_level_window() function. <br/>
</p>
 <h2>EXAMPLE</h2><p> w = create_top_level_window( asv, DefaultRootWindow(dpy), 32, 32, <br/> im-&gt;width, im-&gt;height, 1, 0, NULL, <br/> &quot;ASView&quot; ); <br/> if( w != None ) <br/> { <br/> XSelectInput (dpy, w, (StructureNotifyMask | ButtonPress)); <br/> XMapRaised (dpy, w); <br/> } <br/>
</p>
 <h2>NOTES</h2><p>Map request should be made only for window that has all its hints set up already, so that Window Manager can read them right away. We want to map window as soon as possible so that User could see that something really is going on, even before image is displayed. <br/>
</p>
 <h2>SEE ALSO</h2><p>ASImage, create_top_level_window() <br/> libAfterImage/tutorials/ASView.5 [1.5]</p> <h2>SYNOPSIS</h2><p>Step 5. Displaying the image. <br/>
</p>
 <h2>DESCRIPTION</h2><p>The simplest way to display image in the window is to convert it into Pixmap, then set Window's background to this Pixmap, and, at last, clear the window, so that background shows up. <br/>
</p>
 <h2>EXAMPLE</h2><p> p = asimage2pixmap( asv, DefaultRootWindow(dpy), im, NULL, False ); <br/> destroy_asimage( &amp;im ); <br/>
</p>
 <h2>NOTES</h2><p>We no longer need ASImage after we transferred it onto the Pixmap, so we better destroy it to conserve resources. <br/>
</p>
 <h2>SEE ALSO</h2><p>asimage2pixmap(), destroy_asimage(), set_window_background_and_free() <br/>
</p>
