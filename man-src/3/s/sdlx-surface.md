---
title: "SDLx::Surface(3)"
name: "sdlx-surface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlx-surface/"
description: "SDLx::Surface – Graphic surface matrix extension"
---

<p>SDLx::Surface – Graphic surface matrix extension</p> <h2>CATEGORY</h2>
<p>Extension</p> <h2>SYNOPSIS</h2>
<pre><code> use SDL;
 use SDL::Video;
 use SDLx::Surface;
 # Create the main surface (display)
 SDL::init(SDL_INIT_VIDEO);
 my $display = SDL::Video::set_video_mode(640, 480, 16, SDL_SWSURFACE);
 my $surf_matrix = SDLx::Surface-&gt;new( surface =&gt; $display);
 
 $surf_matrix-&gt;[10][10] = 0xFFFF; #for 16bpp write white at x = 10 and y=10
 $surf_matrix-&gt;surface( $new_surface );
 my $orig_surface = $surf_matrix-&gt;surface();</code></pre><h2>DESCRIPTION</h2>
<p>An &quot;SDLx::Surface&quot; allows matrix read and write to a surface, safely.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Takes a SDL::Surface in hash format.</p>
<p>If a surface is passed to 'surface =&gt;' that is loaded. Otherwise you can define at least a width and a height.</p>

<pre>        SDLx::Surface-&gt;new(  surface =&gt; $surface) # The $surface is loaded
        SDLx::Surface-&gt;new( width=&gt; 400, height=&gt;200) 
                # A SDL::Surface-&gt;new( SDL_ANYFORMAT, 400, 200, 32) is loaded
        SDLx::Surface-&gt;new( width=&gt; 400, height=&gt;200, flags=&gt; SDL_SWSURFACE, depth=&gt;24 ) 
                # A SDL::Surface-&gt;new( SDL_SWSURFACE, 400, 200, 24) is loaded 
        SDLx::Surface-&gt;new( width=&gt; 400, height=&gt;200, flags=&gt; SDL_SWSURFACE, depth=&gt;32, greenmask=&gt;0xFF000000 )
                # A SDL::Surface-&gt;new( SDL_ANYFORMAT, 400, 200, 32, 0, 0xFF000000,0, 0, 0 ) is loaded
        SDLx::Surface-&gt;new( w =&gt; 1, h =&gt; 1, color =&gt; 0xFF0000FF )
                # A SDL::Surface-&gt;new( SDL_ANYFORMAT, 1, 1, 32, 0, 0, 0, 0 ) is loaded
                all pixels are colored with color (red)
</pre> <h3>display</h3>
<p>If SDLx::App::new or SDL::Video::get_video_mode called before then:</p>

<pre> my $appx = SDLx::Surface::display();
</pre>
<p>gets the display if it is already made. Passed options are ignored. Otherwise you can quickly make the display with :</p>

<pre> SDLx::Surface::display( width =&gt; 20, height =&gt; 20) #depth =&gt; 32 and SDL_ANYFORMAT used
</pre>
<p>or you can also pass flags and depth.</p>

<pre> SDLx::Surface::display( width =&gt; 20, height =&gt; 20, flags=&gt; SDL_HWSURFACE, depth=&gt;24)
</pre>
<p>You can also use the keys &quot;w&quot; and &quot;h&quot; in place of &quot;width&quot; and &quot;height&quot;, as with &quot;new&quot;.</p>
<p>Get or create the main display surface and attach to a &quot;SDLx::Surface&quot;.</p> <h3>duplicate</h3>
<p>Does a attributes only, no pixel, copy of another SDLx::Surface.</p> <h2>ATTRIBUTES</h2> <h3>surface</h3>
<p>If a SDL::Surface is passed it is attached to the matrix. Returns the SDL::Surface that is currently attached to this SDLx::Surface</p> <h3>w, h, format, pitch, flags</h3>
<p>Returns the inner SDL::Surface's respective attribute. See &quot;SDL::Surface&quot;.</p> <h3>clip_rect</h3>
<p>Sets the passed &quot;SDL::Rect&quot; as the new clip_rect for the surface. Returns the SDL::Surface's clip_rect. See SDL::Video::get_clip_rect and SDL::Video::set_clip_rect. =head1 EXTENSIONS</p> <h3>load</h3>
<pre> my $surface = SDLx::Surface-&gt;load( 'hero.png' );
 my $surface = SDLx::Surface-&gt;load( 'hero.dat', 'bmp' );
</pre>
<p>Loads the given image file into a <i>new</i> SDLx::Surface surface. A new surface is <b>always</b> created, even if you call it from an already crafted object. Croaks on errors such as no support built for that image extension or a file reading error (the error message is SDL::get_error and should give more details).</p>
<p>Note that <b>load()</b> will automatically figure out the extension based on the filename you provide. If you wish to force an extension for whatever reason (like having a filename with a different extension or none at all), you can optionally pass the file type as a second parameter. Case is not relevant.</p>
<p>If you don't have SDL_image in your build, only bitmap images will be supported.</p>
<p>Returns the new Surface.</p> <h3>blit</h3>
<pre> $sdlx_surface-&gt;blit( $dest, $src_rect, $dest_rect );
</pre>
<p>Blits &quot;SDLx::Surface&quot; onto $dest surface. $src_rect or $dest_rect are optional. If $src_rect is omitted, it will be the size of the entire surface. If $dest_rect is omitted, it will be blitted at &quot;(0, 0)&quot;. $src_rect or $dest_rect can be array refs or &quot;SDL::Rect&quot;. $dest can be &quot;SDLx::Surface&quot; or &quot;SDL::Surface&quot;.</p>
<p>Note that the final blit rectangle is stored in $dest_rect after clipping is performed.</p>
<p>Returns $self</p> <h3>blit_by</h3>
<pre> $sdlx_surface-&gt;blit_by( $src, $src_rect, $dest_rect );
</pre>
<p>Does the same as &quot;blit&quot; but the &quot;SDLx::Surface&quot; is the one being blitted to. This is useful when the surface you have isn't an &quot;SDLx::Surface&quot;, but the surface it is being blitted to is.</p>
<p>Note that the final blit rectangle is stored in $dest_rect after clipping is performed.</p> <h3>flip</h3>
<p>Applies SDL::Video::flip to the Surface, with error checking.</p>
<p>Returns $self</p> <h3>update</h3>
<pre> $sdlx_surface-&gt;update(); # whole surface is updated
 $sdlx_surface-&gt;update([0,0,1,1]); # only that area (0,0,1,1) is updated
 
 $sdlx_surface-&gt;update( [ SDL::Rect-&gt;new(0,0,1,2) ... ]); # defined rects are updated
</pre>
<p>Applies SDL::Video::update_rect for no rect or 1 array ref. Applies SDL::Video::update_rects for array of SDL::Rects.</p>
<p>Returns $self</p> <h3>draw_rect</h3>
<pre> $sdlx_surface-&gt;draw_rect( [$x,$y,$w,$h], 0xFFFF00FF );
 $sdlx_surface-&gt;draw_rect( SDL::Rect-&gt;new($x,$y,$w,$h), 0xFFFF00FF );
</pre>
<p>Draws a rect on the surface with the given color. If the rect is omitted, the colored rect will be drawn to the entire surface.</p>
<p>Returns $self</p> <h3>draw_line</h3>
<pre> $sdlx_surface-&gt;draw_line( [$x1, $y1], [$x2, $y2], $color, $antialias); # $color is a number
 $sdlx_surface-&gt;draw_line( [$x1, $y1], [$x2, $y2], \@color, $antialias); #
</pre>
<p>Draws a line on the surface. Antialias is turned on if $antialias is true.</p>
<p>Returns $self</p> <h3>draw_circle</h3>
<pre> $sdlx_surface-&gt;draw_circle( [$x1, $y1], $radius, \@color, $antialias );
</pre>
<p>Draws an unfilled circle at &quot;($x1,$y1)&quot; of size $radius and $color. Antialias is turned on if $antialias is true. Returns $self</p> <h3>draw_circle_filled</h3>
<pre> $sdlx_surface-&gt;draw_circle_filled( [$x1, $y1], $radius, \@color );
</pre>
<p>Draws an <b>filled</b> circle at &quot;($x1,$y1)&quot; of size $radius and $color. Antialias is turned on automatically. Returns $self</p> <h3>draw_trigon</h3>
<pre> $sdlx_surface-&gt;draw_trigon( [ [$x1, $y1], [$x2, $y2], [$x3, y3] ], \@color, $antialias );
</pre>
<p>Draws an unfilled trigon (triangle) with vertices &quot;($x1,$y1)&quot;, &quot;($x2,$y2)&quot;, &quot;($x3,$y3)&quot; and $color. Antialias is turned on if $antialias is true. Returns $self</p> <h3>draw_trigon_filled</h3>
<pre> $sdlx_surface-&gt;draw_trigon_filled( [ [$x1, $y1], [$x2, $y2], [$x3, y3] ], \@color );
</pre>
<p>Draws an <b>filled</b> trigon (triangle) with vertices &quot;($x1,$y1)&quot;, &quot;($x2,$y2)&quot;, &quot;($x3,$y3)&quot; and $color. Antialias is turned on automatically. Returns $self</p> <h3>draw_polygon</h3>
<pre> $sdlx_surface-&gt;draw_polygon( [ [$x1, $y1], [$x2, $y2], [$x3, y3], ... ], \@color, $antialias );
</pre>
<p>Draws an unfilled polygon with vertices &quot;($xN,$yN)&quot; and $color. Antialias is turned on if $antialias is true. Returns $self</p> <h3>draw_polygon_filled</h3>
<pre> $sdlx_surface-&gt;draw_polygon_filled( [ [$x1, $y1], [$x2, $y2], [$x3, y3], ... ], \@color );
</pre>
<p>Draws an <b>filled</b> polygon with vertices &quot;($xN,$yN)&quot; and $color. Antialias is turned on automatically. Returns $self</p> <h3>draw_arc</h3>
<pre> $sdlx_surface-&gt;draw_arc( [ $x, $y ], $radius, $start, $end, $color );
</pre>
<p>Draws an arc around &quot;($x,$y)&quot; with $radius, $start radius, $end radius and $color.</p>
<p>Returns $self</p> <h3>draw_ellipse</h3>
<pre> $sdlx_surface-&gt;draw_ellipse( [ $x, $y ], $rx, $ry, $color );
</pre>
<p>Draws an unfilled ellipse centered at &quot;($x,$y)&quot; with horizontal radius $rx, vertical radius $ry and $color. Antialias is turned on if $antialias is true.</p>
<p>Returns $self</p> <h3>draw_ellipse_filled</h3>
<pre> $sdlx_surface-&gt;draw_ellipse_filled( [ $x, $y ], $rx, $ry, $color );
</pre>
<p>Draws an <b>filled</b> ellipse centered at &quot;($x,$y)&quot; with horizontal radius $rx, vertical radius $ry and $color. Antialias is turned on automatically.</p>
<p>Returns $self</p> <h3>draw_bezier</h3>
<pre> $sdlx_surface-&gt;draw_bezier( [ [$x1, $y1], [$x2, $y2], [$x3, y3], ... ], $s, $color );
</pre>
<p>Draws a bezier curve of points &quot;($xN,$yN)&quot; using $s steps for interpolation and $color. Antialias is turned on automatically.</p>
<p>Returns $self</p> <h3>draw_gfx_text</h3>
<p>Draw text using gfx (not pretty but fast) at give vector, color.</p>

<pre> $surf-&gt;draw_gfx_text( [0,0], 0xffffffff, &quot;fooo&quot;);
 $surf-&gt;draw_gfx_text( [10,10], [20,20,20,20], &quot;fooo&quot;);
</pre>
<p>You can also set the gfx font but passing a hash reference as shown below.</p>

<pre> my $f = '';
 open( my $FH, '&lt;', 'test/data/5x7.fnt');
 binmode ($FH);
 read($FH, $f, 4096);
 close ($FH);
 
 my $font =  {data=&gt;$f, cw =&gt; 5, ch =&gt; 7};
 $surf-&gt;draw_gfx_text( [0,0], 0xffffffff, &quot;fooo&quot;, $font );
</pre>
<p>Returns $self</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
