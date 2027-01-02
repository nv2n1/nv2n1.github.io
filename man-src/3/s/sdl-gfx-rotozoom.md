---
title: "SDL::GFX::Rotozoom(3)"
name: "sdl-gfx-rotozoom"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-gfx-rotozoom/"
description: "SDL::GFX::Rotozoom – rotation and zooming functions for surfaces"
---

<p>SDL::GFX::Rotozoom – rotation and zooming functions for surfaces</p> <h2>CATEGORY</h2>
<p>GFX</p> <h2>CONSTANTS</h2>
<p>The constants are exported by default. You can avoid this by doing:</p>

<pre> use SDL::GFX::Rotozoom ();
</pre>
<p>and access them directly:</p>

<pre> SDL::GFX::Rotozoom::SMOOTHING_OFF;
</pre>
<p>or by choosing the export tags below:</p>
<p>Export tag: ':smoothing'</p>

<pre> SMOOTHING_OFF
 SMOOTHING_ON
</pre> <h2>METHODS</h2> <h3>surface</h3>
<pre> my $new_surface = SDL::GFX::Rotozoom::surface( $surface, $angle, $zoom, $smooth );
</pre>
<p>With &quot;SDL::GFX::Rotozoom::surface&quot; you have the opportunity to rotate and zoom a given surface. The surface will be rotated counter clockwise (in degrees). Pass &quot;SMOOTHING_ON&quot; or &quot;SMOOTHING_OFF&quot; in order to turn it on or off.</p>
<p><b>Note</b>: The new surface (with $&quot;zoom == 1&quot;) will usually be bigger than the source $surface.</p>
<p><b>Note</b>: Note: new surface should be less than 16384 in width and height.</p>
<p>Example:</p>

<pre> use SDL;
 use SDL::Video;
 use SDL::Rect;
 use SDL::Surface;
 use SDL::GFX::Rotozoom;
 
 my $screen_width  = 640;
 my $screen_height = 480;
 
 SDL::init(SDL_INIT_VIDEO);
 
 my $screen  = SDL::Video::set_video_mode(800, 600, 32, SDL_SWSURFACE);
 my $picture = SDL::Video::load_BMP('test.bmp');
 
 my $rotated = SDL::GFX::Rotozoom::surface( $picture, 45, 0.8, SMOOTHING_ON );
 
 SDL::Video::blit_surface( $rotated, SDL::Rect-&gt;new(0, 0, $rotated-&gt;w, $rotated-&gt;h), 
                           $screen,  SDL::Rect-&gt;new(0, 0, 0, 0) );
 
 SDL::Video::update_rect( $screen, 0, 0, 0, 0 );
 
 sleep(2);
</pre> <h3>surface_xy</h3>
<pre> my $new_surface = SDL::GFX::Rotozoom::surface_xy( $surface, $angle, $zoom_x, $zoom_y, $smooth );
</pre>
<p>Same as SDL::GFX::Rotozoom::surface but you can specify the zoomlevel for x and y separately.</p> <h3>surface_size</h3>
<pre> my ($new_width, $new_height) = @{ SDL::GFX::Rotozoom::surface_size( $width, $height, $angle, $zoom ) };
</pre>
<p>&quot;surface_size&quot; will give you the width and height of an rotating/zoom operation for the given $width and $height. Helpful for knowing the surface size before actually do the rotating/zoom operation.</p> <h3>surface_size_xy</h3>
<pre> my ($new_width, $new_height) = @{ SDL::GFX::Rotozoom::surface_size_xy( $width, $height, $angle, $zoom_x, $zoom_y ) };
</pre>
<p>Same as SDL::GFX::Rotozoom::surface_size but you can specify the zoomlevel for x and y separately.</p> <h3>zoom_surface</h3>
<pre> my $new_surface = SDL::GFX::Rotozoom::zoom_surface( $surface, $zoom_x, $zoom_y, $smooth );
</pre>
<p>Same as SDL::GFX::Rotozoom::surface_xy except you can zoom only.</p> <h3>zoom_surface_size</h3>
<pre> my ($new_width, $new_height) = SDL::GFX::Rotozoom::zoom_surface_size( $width, $height, $zoom_x, $zoom_y );
</pre>
<p>Same as SDL::GFX::Rotozoom::surface_size_xy except you can specify zoom only.</p> <h3>shrink_surface</h3>
<pre> my $new_surface = SDL::GFX::Rotozoom::shrink_surface( $surface, $factor_x, $factor_y );
</pre>
<p>Specialized function for shrinking a surface.</p> <h3>rotate_surface_90_degrees</h3>
<pre> my $new_surface = SDL::GFX::Rotozoom::rotate_surface_90_degrees( $surface, $num_clockwise_turns );
</pre>
<p>Rotating a surface $num_clockwise_turns-times.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
