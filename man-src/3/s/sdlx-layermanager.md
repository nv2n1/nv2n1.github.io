---
title: "SDLx::LayerManager(3)"
name: "sdlx-layermanager"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlx-layermanager/"
description: "SDLx::LayerManager – Extension for managing layers in a 2D world"
---

<p>SDLx::LayerManager – Extension for managing layers in a 2D world</p> <h2>CATEGORY</h2>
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
  
  $layermanager-&gt;blit( $display );
  
  # accessing the layer at point(x,y)
  print( $layermanager-&gt;by_position( 150, 200 )-&gt;data-&gt;{userdata} ); # should print '42'</code></pre><h2>DESCRIPTION</h2>
<p>SDLx::LayerManager is a package to handle a bunch of layers. A layer (see SDLx::Layer) is an SDL::Surface, the position of the surface on screen and some additional information.</p>
<p>The layermanager gives you the opportunity to obtain the layer at a given point on screen and get the layers that are ahead or behind a layer.</p>
<p>You will even be able to attach one or more layers to the mouse, e.g. for simulation some drag&amp;drop functionality.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $layermanager = SDLx::LayerManager-&gt;new();
</pre>
<p>This creates your layermanager object. It doesn't take any parameters.</p> <h3>add</h3>
<pre>  $layermanager-&gt;add( $layer );
  $layermanager-&gt;add( SDLx::Layer-&gt;new( $surface, $x, $y, $options ) );
</pre>
<p>Call &quot;add&quot; to push an SDLx::Layer object to the layermanager.</p> <h3>layers</h3>
<pre>  my @layers = @{ $layermanager-&gt;layers };
  my $first_layer = $layermanager-&gt;layers-&gt;[0];
</pre>
<p>The method &quot;layers&quot; returns all layers that were added before.</p> <h3>layer</h3>
<pre>  my $layer = $layermanager-&gt;layer( $index );
</pre>
<p>To obtain only one layer at index $index use this function. $index ranges from 0 to &quot;length - 1&quot;.</p> <h3>length</h3>
<pre>  my $length = $layermanager-&gt;length();
</pre>
<p>This method returns the count of the added layers.</p> <h3>blit</h3>
<pre>  $layermanager-&gt;blit( $surface );
</pre>
<p>This method blits all layers to the surface (e.g. your video surface).</p> <h3>by_position</h3>
<pre>  my $layer = $layermanager-&gt;by_position( $x, $y );
</pre>
<p>&quot;by_position&quot; returns the &quot;SDLx::Layer&quot; object at point &quot;$x $y&quot;, which is not fully transparent at this pixel.</p> <h3>ahead</h3>
<pre>  my @layers = @{ $layermanager-&gt;ahead( $index ) };
</pre>
<p>This method returns all layers that are ahead of the given layer indicated by $index. Ahead means that a layer has a higher z-index and is blitted over the given layer.</p>
<p><b>Note</b>: This method doesn't check for transparency. This will change in future versions.</p> <h3>behind</h3>
<pre>  my @layers = @{ $layermanager-&gt;behind( $index ) };
</pre>
<p>This method returns all layers that are behind of the given layer indicated by $index. Behind means that a layer has a lower z-index and is blitted before the given layer.</p>
<p><b>Note</b>: This method doesn't check for transparency. This will change in future versions.</p> <h3>attach</h3>
<pre>  $layermanager-&gt;attach( $layer,  $x, $y );
  $layermanager-&gt;attach( @layers, $x, $y );
</pre>
<p>This function makes the given layer(s) sticky to the mouse. If you move the mouse the layer(s) will follow. The layermanager blits these layers at last, so they will appear on top of all layers.</p>
<p>$x and $y should be set to the coords of the mouse, e.g. the coords of the mouse click. If you omit $x and $y the layermanager obtains them via SDL::Events::get_mouse_state.</p>
<p><b>Note</b>: The z-index is not changed for the given layers.</p> <h3>detach_xy</h3>
<pre>  $layermanager-&gt;detach_xy( $x, $y );
</pre>
<p>&quot;detach_xy&quot; detaches the previously attached layers to the given coords. The upper left corner of the backmost layer will be at $x and $y. The other layers are positioned relative to the backmost layer just like before.</p> <h3>detach_back</h3>
<pre>  $layermanager-&gt;detach_back( );
</pre>
<p>&quot;detach_back&quot; detaches the previously attached layers back to the position where they were attached.</p> <h3>foreground</h3>
<pre>  $layermanager-&gt;foreground( $layer );
  $layermanager-&gt;foreground( @layers );
</pre>
<p>This method moves the given layer(s) to the foreground so that they are blitted on top of the other layers.</p> <h2>BUGS</h2>
<p>Report at sdlperl.ath.cx</p> <h2>SUPPORT</h2>
<p>#sdl irc.perl.org</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>SDL</b>(2).</p>
