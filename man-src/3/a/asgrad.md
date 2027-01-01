---
title: "asgrad(3)"
name: "asgrad"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asgrad/"
description: "asgrad – demonstrates rendering of multi point linear gradients libAfterImage/tutorials/ASGrad"
---

<p><b>asgrad</b> - demonstrates rendering of multi point linear gradients libAfterImage/tutorials/ASGrad</p>  <h2>SYNOPSIS</h2>
<pre><code>libAfterImage application for drawing multipoint linear gradients.</code></pre><h2>DESCRIPTION</h2><p>New steps described in this tutorial are : ASGrad.1. Building gradient specs. ASGrad.2. Actual rendering gradient. <br/>
</p>
 <h2>SEE ALSO</h2><p>Tutorial 1: ASView - explanation of basic steps needed to use <br/> libAfterImage and some other simple things. Tutorial 2: ASScale - image scaling basics. Tutorial 3: ASTile - image tiling and tinting. Tutorial 4: ASMerge - scaling and blending of arbitrary number of <br/> images. <br/>
</p>
 <h2>SOURCE</h2><p> <br/> #include &quot;../afterbase.h&quot; #include &quot;../afterimage.h&quot; #include &quot;common.h&quot;</p>
<p>ARGB32 default_colors[] = { <br/> 0xFF000000, <br/> 0xFF700070, /* violet */ <br/> 0xFF0000FF, /* blue */ <br/> 0xFF00FFFF, /* cyan */ <br/> 0xFF00FF00, <br/> 0XFFFFFF00, <br/> 0XFF700000, <br/> 0XFFFF0000, <br/> 0xFF8080A0, <br/> 0xFFE0E0FF, <br/> 0xFFa0a0FF, }; double default_offsets[] = { 0, 0.1, 0.15, 0.20, 0.35, 0.45, 0.55, 0.50, <br/> 0.65, 0.8, 1.0} ;</p>

<p>void usage() { <br/> printf( &quot; Usage: asgrad -h | &lt;geometry&gt; &lt;gradient_type&gt; &lt;color1&gt; &quot; <br/> &quot;&lt;offset2&gt; &lt;color2&gt; [ &lt;offset3&gt; &lt;color3&gt; ...]\n&quot;); <br/> printf( &quot; Where: geometry - size of the resulting image and window;\n&quot;); <br/> printf( &quot; gradient_type - One of the fiollowing values :\n&quot;); <br/> printf( &quot; 0 - linear left-to-right gradient,\n&quot;); <br/> printf( &quot; 1 - diagonal lefttop-to-rightbottom,\n&quot;); <br/> printf( &quot; 2 - linear top-to-bottom gradient,\n&quot;); <br/> printf( &quot; 3 - diagonal righttop-to-leftbottom;\n&quot;); <br/> printf( &quot; offset - floating point value from 0.0 to 1.0\n&quot;); }</p>
<p>int main(int argc, char* argv[]) { <br/> Display *dpy = NULL; <br/> ASVisual *asv ; <br/> int screen = 0, depth = 0; <br/> int dummy, geom_flags = 0; <br/> unsigned int to_width, to_height ; <br/> ASGradient grad ; <br/> ASGradient default_grad = { 1, 11, &amp;(default_colors[0]), <br/> &amp;(default_offsets[0])} ; <br/> ASImage *grad_im = NULL;</p>
<p> <br/> /* see ASView.1 : */ <br/> set_application_name( argv[0] ); #if (HAVE_AFTERBASE_FLAG==1) <br/> set_output_threshold(OUTPUT_LEVEL_DEBUG); #endif</p>
<p> <br/> if( argc &gt; 1 ) <br/> { <br/> if( strcmp( argv[1], &quot;-h&quot;) == 0 ) <br/> { <br/> usage(); <br/> return 0; <br/> } <br/> /* see ASScale.1 : */ <br/> geom_flags = XParseGeometry( argv[1], &amp;dummy, &amp;dummy, <br/> &amp;to_width, &amp;to_height ); <br/> }else <br/> usage(); <br/> memset( &amp;grad, 0x00, sizeof(ASGradient));</p>
<p>#ifndef X_DISPLAY_MISSING <br/> dpy = XOpenDisplay(NULL); <br/> _XA_WM_DELETE_WINDOW = XInternAtom( dpy, &quot;WM_DELETE_WINDOW&quot;, False); <br/> screen = DefaultScreen(dpy); <br/> depth = DefaultDepth( dpy, screen ); #endif</p>
<p> <br/> if( argc &gt;= 5 ) <br/> { <br/> int i = 2; <br/> /* see ASGrad.1 : */ <br/> grad.type = atoi( argv[2] ); <br/> grad.npoints = 0 ; <br/> grad.color = safemalloc( ((argc-2)/2)*sizeof(ARGB32)); <br/> grad.offset = safemalloc( ((argc-2)/2)*sizeof(double)); <br/> while( ++i &lt; argc ) <br/> { <br/> if( grad.npoints &gt; 0 ) <br/> { <br/> if( i == argc-1 ) <br/> grad.offset[grad.npoints] = 1.0; <br/> else <br/> grad.offset[grad.npoints] = atof( argv[i] ); <br/> ++i ; <br/> }</p>
<p> <br/> /* see ASTile.1 : */ <br/> if( parse_argb_color( argv[i], &amp;(grad.color[grad.npoints])) <br/> != argv[i] ) <br/> if( grad.offset[grad.npoints] &gt;= 0. &amp;&amp; <br/> grad.offset[grad.npoints]&lt;= 1.0 ) <br/> grad.npoints++ ; <br/> } <br/> }else <br/> { <br/> grad = default_grad ; <br/> if( argc &gt;= 3 ) <br/> grad.type = atoi( argv[2] ); <br/> }</p>
<p> <br/> if( grad.npoints &lt;= 0 ) <br/> { <br/> show_error( &quot; not enough gradient points specified.&quot;); <br/> return 1; <br/> }</p>
<p> <br/> /* Making sure tiling geometry is sane : */ #ifndef X_DISPLAY_MISSING <br/> if( !get_flags(geom_flags, WidthValue ) ) <br/> to_width = DisplayWidth(dpy, screen)*2/3 ; <br/> if( !get_flags(geom_flags, HeightValue ) ) <br/> to_height = DisplayHeight(dpy, screen)*2/3 ; #else <br/> if( !get_flags(geom_flags, WidthValue ) ) <br/> to_width = 500 ; <br/> if( !get_flags(geom_flags, HeightValue ) ) <br/> to_height = 500 ; #endif <br/> printf( &quot;%s: rendering gradient of type %d to %dx%d\n&quot;, <br/> get_application_name(), grad.type&amp;GRADIENT_TYPE_MASK, <br/> to_width, to_height );</p>
<p> <br/> /* see ASView.3 : */ <br/> asv = create_asvisual( dpy, screen, depth, NULL ); <br/> /* see ASGrad.2 : */ <br/> grad_im = make_gradient( asv, &amp;grad, to_width, to_height, <br/> SCL_DO_ALL, #ifndef X_DISPLAY_MISSING <br/> ASA_XImage, #else <br/> ASA_ASImage, #endif <br/> 0, ASIMAGE_QUALITY_DEFAULT ); <br/> if( grad_im ) <br/> { #ifndef X_DISPLAY_MISSING <br/> /* see ASView.4 : */ <br/> Window w = create_top_level_window( asv, <br/> DefaultRootWindow(dpy), 32, 32, <br/> to_width, to_height, 1, 0, NULL, <br/> &quot;ASGradient&quot;, NULL ); <br/> if( w != None ) <br/> { <br/> Pixmap p ;</p>
<p> <br/> XMapRaised (dpy, w); <br/> /* see ASView.5 : */ <br/> p = asimage2pixmap( asv, DefaultRootWindow(dpy), grad_im, <br/> NULL, True ); <br/> destroy_asimage( &amp;grad_im ); <br/> /* see common.c: set_window_background_and_free() : */ <br/> p = set_window_background_and_free( w, p ); <br/> /* see common.c: wait_closedown() : */ <br/> } <br/> wait_closedown(w); <br/> dpy = NULL; #else <br/> ASImage2file( grad_im, NULL, &quot;asgrad.jpg&quot;, ASIT_Jpeg, NULL ); <br/> destroy_asimage( &amp;grad_im ); #endif <br/> } <br/> return 0 ; } <br/>
</p>
<p> <br/> libAfterImage/tutorials/ASGrad.1 [5.1]</p> <h2>SYNOPSIS</h2><p>Step 1. Building gradient specs. <br/>
</p>
 <h2>DESCRIPTION</h2><p>Multipoint gradient is defined as set of color values with offsets of each point from the beginning of the gradient on 1.0 scale. Offsets of the first and last point in gradient should always be 0. and 1.0 respectively, and other points should go in between. For example 2 point gradient will have always offsets 0. and 1.0, 3 points gradient will have 0. for first color, 1.0 for last color and anything in between for middle color. If offset is incorrect - point will be skipped at the time of rendering.</p>
<p>There are 4 types of gradients supported : horizontal, top-left to bottom-right diagonal, vertical and top-right to bottom-left diagonal. Any cilindrical gradient could be drawn as a 3 point gradient with border colors being the same.</p>
<p>Each gradient point has ARGB color, which means that it is possible to draw gradients in alpha channel as well as RGB. That makes for semitransparent gradients, fading gradients, etc. <br/>
</p>
 <h2>EXAMPLE</h2><p> grad.type = atoi( argv[2] ); <br/> grad.npoints = 0 ; <br/> grad.color = safemalloc( ((argc-2)/2)*sizeof(ARGB32)); <br/> grad.offset = safemalloc( ((argc-2)/2)*sizeof(double)); <br/> while( ++i &lt; argc ) <br/> { <br/> if( grad.npoints &gt; 0 ) <br/> { <br/> if( i == argc-1 ) <br/> grad.offset[grad.npoints] = 1.0; <br/> else <br/> grad.offset[grad.npoints] = atof( argv[i] ); <br/> ++i ; <br/> } <br/> if( parse_argb_color( argv[i], &amp;(grad.color[grad.npoints])) <br/> != argv[i] ) <br/> if(grad.offset[grad.npoints] &gt;= 0. &amp;&amp; <br/> grad.offset[grad.npoints]&lt;= 1.0 ) <br/> grad.npoints++ ; <br/> } <br/>
</p>
 <h2>SEE ALSO</h2><p>ARGB32, parse_argb_color(), ASGradient <br/> libAfterImage/tutorials/ASGrad.2 [5.2]</p> <h2>SYNOPSIS</h2><p>Step 2. Actually rendering gradient. <br/>
</p>
 <h2>DESCRIPTION</h2><p>All that is needed to draw gradient is to call make_gradient(), passing pointer to ASGradient structure, that describes gradient. Naturally size of the gradient is needed too. Another parameter is filter - that is a bit mask that allows one to draw gradient using only a subset of the channels, represented by set bits. SCL_DO_ALL means that all 4 channels must be rendered. make_gradient() creates ASImage of requested size and fills it with gradient. Special techinque based on error diffusion is utilized to avoid sharp steps between grades of colors when limited range of colors is used for gradient. <br/>
</p>
 <h2>EXAMPLE</h2><p> grad_im = make_gradient( asv, &amp;grad, to_width, to_height, <br/> SCL_DO_ALL, <br/> ASA_XImage, 0, ASIMAGE_QUALITY_DEFAULT ); <br/>
</p>
 <h2>NOTES</h2><p>make_gradient(), ASScanline, ASImage. <br/>
</p>
