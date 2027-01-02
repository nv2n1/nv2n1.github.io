---
title: "SDLx::Layer(3)"
name: "sdlx-layer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlx-layer/"
description: "SDLx::Layer – Storage object for surface and position information"
---

<p>SDLx::Layer – Storage object for surface and position information</p> <h2>CATEGORY</h2>
<p>Extension</p> <h2>SYNOPSIS</h2>
<pre><code>  use SDLx::Layer;
  use SDLx::LayerManager;
  
  use SDL::Image;
  use SDL::Surface;
  use SDL::Video;
  
  # creating layers
  my $layer1 = SDLx::Layer-&gt;new( SDL::Image::load('image1.png'), {userdata =&gt; '7'} );
  my $layer2 = SDLx::Layer-&gt;new( SDL::Image::load('image2.png'), 100, 200, {userdata =&gt; '42'} );
  
  # creating the manager that holds the layers
  my $layermanager = SDLx::LayerManager-&gt;new();
  $layermanager-&gt;add( $layer1 );
  $layermanager-&gt;add( $layer2 );
  
  my $display = # create your video surface here
  
  $layer1-&gt;foreground;
  printf( "%s\n", $layer1-&gt;behind-&gt;[0]-&gt;data-&gt;{userdata} ); # prints 42</code></pre><h2>DESCRIPTION</h2>
<p>A layer (see SDLx::Layer) is an SDL::Surface, the position of the surface on screen and some additional information, e.g. ingame states.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $layer = SDLx::Layer-&gt;new( $surface );
  my $layer = SDLx::Layer-&gt;new( $surface,                                   %data );
  my $layer = SDLx::Layer-&gt;new( $surface, $pos_x,                           %data );
  my $layer = SDLx::Layer-&gt;new( $surface, $pos_x, $pos_y,                   %data );
  my $layer = SDLx::Layer-&gt;new( $surface, $pos_x, $pos_y, $clip_w,          %data );
  my $layer = SDLx::Layer-&gt;new( $surface, $pos_x, $pos_y, $clip_w, $clip_h, %data );
</pre>
<p>This constructs the layer object. See how you can omit the position and dimension of the layer. The hash %data is for your use only. The layer object just pass it through.</p> <h3>index</h3>
<pre>  my $index = $layer-&gt;index;
</pre>
<p>The method &quot;index&quot; represents the z-index of this layer within its layermanager.</p> <h3>x</h3>
<pre>  my $x = $layer-&gt;x;
</pre>
<p>This is a shortcut for $layer-&gt;pos-&gt;x.</p> <h3>y</h3>
<pre>  my $y = $layer-&gt;y;
</pre>
<p>This is a shortcut for $layer-&gt;pos-&gt;y.</p> <h3>w</h3>
<pre>  my $w = $layer-&gt;w;
</pre>
<p>This is a shortcut for $layer-&gt;clip-&gt;w.</p> <h3>h</h3>
<pre>  my $h = $layer-&gt;h;
</pre>
<p>This is a shortcut for $layer-&gt;pos-&gt;h.</p> <h3>surface</h3>
<pre>  my $surface = $layer-&gt;surface;
  my $surface = $layer-&gt;surface( $new_surface );
</pre>
<p><b>Example</b>:</p>

<pre>  SDL::Video::blit_surface( $layer-&gt;surface, $layer-&gt;clip, $destination_surface, $layer-&gt;pos );
</pre>
<p>This method let you retrieve the current or set a new surface.</p> <h3>pos</h3>
<pre>  my $rect = $layer-&gt;pos;
</pre>
<p>The method &quot;pos&quot; returns an SDL::Rect object. The pos x and y are stored there.</p>
<p><b>Example</b>:</p>

<pre>  SDL::Video::blit_surface( $layer-&gt;surface, $layer-&gt;clip, $destination_surface, $layer-&gt;pos );
</pre> <h3>clip</h3>
<pre>  my $rect = $layer-&gt;clip;
</pre>
<p>The method &quot;clip&quot; returns an SDL::Rect object. The clip width and height are stored there.</p>
<p><b>Example</b>:</p>

<pre>  SDL::Video::blit_surface( $layer-&gt;surface, $layer-&gt;clip, $destination_surface, $layer-&gt;pos );
</pre> <h3>data</h3>
<pre>  my %data = %{ $layer-&gt;data };
  my %data = %{ $layer-&gt;data( %new_data) };
</pre>
<p>This method returns the hash %data. You can set %data by passing a hash.</p> <h3>ahead</h3>
<pre>  my @layers = $layer-&gt;ahead;
</pre>
<p>This method returns all layers that are ahead of the given layer. Ahead means that a layer has a higher z-index and is blitted over the given layer.</p>
<p><b>Note</b>: This method doesn't check for transparency. This will change in future versions.</p> <h3>behind</h3>
<pre>  my @layers = $layer-&gt;behind;
</pre>
<p>This method returns all layers that are behind of the given layer. Behind means that a layer has a lower z-index and is blitted over the given layer.</p>
<p><b>Note</b>: This method doesn't check for transparency. This will change in future versions.</p> <h3>attach</h3>
<pre>  $layer-&gt;attach( $x, $y );
</pre>
<p>This function makes the given layer sticky to the mouse. If you move the mouse the layer will follow. The layermanager blits this layer at last, so they will appear on top of all layers.</p>
<p>$x and $y should be set to the coords of the mouse, e.g. the coords of the mouse click. If you omit $x and $y the layer obtains them via SDL::Events::get_mouse_state.</p>
<p><b>Note</b>: The z-index is not changed for the given layer.</p> <h3>detach_xy</h3>
<pre>  $layer-&gt;detach_xy( $x, $y );
</pre>
<p>&quot;detach_xy&quot; detaches the previously attached layer to the given coords. The upper left corner of this layer will be at $x and $y.</p> <h3>foreground</h3>
<pre>  $layer-&gt;foreground;
</pre>
<p>This method moves the given layer to the foreground so that it is blitted on top of the other layers.</p> <h2>BUGS</h2>
<p>Report at sdlperl.ath.cx</p> <h2>SUPPORT</h2>
<p>#sdl irc.perl.org</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>SDL</b>(2).</p>
