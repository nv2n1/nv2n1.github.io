---
title: "SDL::Palette(3)"
name: "sdl-palette"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-palette/"
description: "SDL::Palette – Color palette for 8-bit pixel formats"
---

<p>SDL::Palette -- Color palette for 8-bit pixel formats</p> <h2>CATEGORY</h2>
<p>Core, Video, Structure</p> <h2>DESCRIPTION</h2>
<p>Each pixel in an 8-bit surface is an index into the colors field of the &quot;SDL::Palette&quot; object stored in its &quot;SDL::PixelFormat&quot;. A &quot;SDL::Palette&quot; is created automatically when SDL allocates a &quot;SDL::PixelFormat&quot; for a surface. This class has methods for returning the colors in a palette object. The colors can be set with SDL::Video::set_colors and SDL::Video::set_palette.</p> <h2>METHODS</h2> <h3>ncolors</h3>
<pre>  $ncolors = $palette-&gt;ncolors();
</pre>
<p>Returns the number of colors in palette.</p> <h3>colors</h3>
<pre>  @colors = @{ $palette-&gt;colors() };
</pre>
<p>Returns an array, &quot;ncolors&quot; in length, of the SDL::Colors in the palette.</p> <h3>color_index</h3>
<pre>  $color = $palette-&gt;color_index( $index );
</pre>
<p>Returns the SDL::Color at the provided index of the palette.</p> <h2>SEE ALSO</h2>
<p>SDL::Video SDL::PixelFormat SDL::Color SDL::Surface</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
