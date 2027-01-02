---
title: "SDL::Surface(3)"
name: "sdl-surface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-surface/"
description: "SDL::Surface – Graphic surface structure"
---

<p>SDL::Surface – Graphic surface structure</p> <h2>CATEGORY</h2>
<p>Core, Video, Structure</p> <h2>SYNOPSIS</h2>
<pre><code> use SDL;
 use SDL::Video;
 use SDL::Surface;
 # Create the main surface (display)
 SDL::init(SDL_INIT_VIDEO);
 my $display = SDL::Video::set_video_mode(640, 480, 16, SDL_SWSURFACE);
 # Create other surfaces attached to the $display.
 my $surface  = SDL::Surface-&gt;new(SDL_ASYNCBLIT | SDL_HWSURFACE, 640, 480, 16, 0, 0, 0, 0);
 my $surface2 = SDL::Surface-&gt;new_from($surface, 100, 100, 8, 0, 0, 0, 0);</code></pre><h2>DESCRIPTION</h2>
<p>An &quot;SDL_Surface&quot; defines a surfaceangular area of pixels.</p> <h2>CONSTANTS</h2>
<p>The constants for SDL::Surface belong to SDL::Video, under the export tag of ':surface'.</p>
<dl> 
<dt>SDL_ASYNCBLIT</dt> 
<dd>Use asynchronous blit if possible</dd> 
<dt>SDL_SWSURFACE</dt> 
<dd>Store in system memory</dd> 
<dt>SDL_HWSURFACE</dt> 
<dd>Store in video memory</dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<pre> my $surface = SDL::Surface-&gt;new(
     $flags, $width, $height, $depth, $Rmask, $Gmask, $Bmask, $Amask
 );
</pre>
<p>The constructor creates a new surface with the specified parameter values.</p>
<p>The four mask values are the bits that the channel will ignore. For example, an Rmask of 0xFF will ignore that channel completely, making everything on the surface more green/blue.</p> <h3>new_from</h3>
<pre> my $surface = SDL::Surface-&gt;new_from(
     $surface, $width, $height, $depth, $Rmask, $Gmask, $Bmask, $Amask
 );
</pre>
<p>The constructor creates a new surface with the specified parameter values. The flags are taken from the specified $surface.</p> <h3>w</h3>
<pre> my $w = $surface-&gt;w;
</pre>
<p>Returns the width of the surface. SDL::Surface width is defined at construction so this is read-only.</p> <h3>h</h3>
<pre> my $h = $surface-&gt;h;
</pre>
<p>Returns the height of the surface. SDL::Surface height is defined at construction so this is read-only.</p> <h3>format</h3>
<pre> my $format = $surface-&gt;format;
</pre>
<p>The format of the pixels stored in the surface. See SDL::PixelFormat</p> <h3>pitch</h3>
<pre> my $pitch = $surface-&gt;pitch;
</pre>
<p>The scanline length in bytes.</p> <h2>Direct Write to Surface Pixel</h2>
<p><b>Disclaimer:</b> The following methods can be very slow, making them suitable for creating surfaces, but not for animations</p> <h3>get_pixel</h3>
<pre> my $pixel = $surface-&gt;get_pixel( $offset )
</pre>
<p>Returns the numeric pixel value for the given $offset. The pixel value depends on current pixel format.</p>
<p><b>Note:</b> For surfaces with a palette (1 byte per pixel) the palette index is returned instead of color values.</p> <h3>set_pixels</h3>
<pre> $surface-&gt;set_pixels( $offset, $value );
</pre>
<p>Sets the pixel $value to the given $offset. The pixel value must fit the pixel format of the surface.</p>
<p><b>Note</b>: For surfaces with a palette (1 byte per pixel) the palette index must be passed instead of color values.</p>
<p>Example:</p>

<pre> sub putpixel {
     my ($x, $y, $color) = @_;
     $display-&gt;set_pixels( $x + $y * $display-&gt;w, $color);
 }
</pre>
<p>See also <i>examples/pixel_operations/sols/ch02.pl</i>!</p> <h3>get_pixels_ptr</h3>
<pre> my $ptr = $surface-&gt;get_pixels_ptr;
</pre>
<p>Returns a reference to the surface's pixels.</p> <h2>SEE ALSO</h2>
<p>SDL, SDL::PixelFormat, SDL::Video, SDL::Rect</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
