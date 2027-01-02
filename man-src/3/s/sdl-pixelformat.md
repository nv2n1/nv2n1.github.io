---
title: "SDL::PixelFormat(3)"
name: "sdl-pixelformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-pixelformat/"
description: "SDL::PixelFormat – Stores surface format information"
---

<p>SDL::PixelFormat – Stores surface format information</p> <h3>CATEGORY</h3>
<p>Core, Video, Structure</p> <h2>SYNOPSIS</h2>
<pre><code>        my $surface = SDL::Surface-&gt;new( ...
        $surface-&gt;format; #this returns the PixelFormat object attached to this surface</code></pre><p>PixelFormat is only created in a "SDL::Surface". This module only provides getters to the surface's pixelformat. Later on we will provide setting capability.</p><h2>DESCRIPTION</h2>
<p>An &quot;SDL::PixelFormat &quot; stores surface format information</p> <h2>METHODS</h2> <h3>palette</h3>
<pre>        $surface-&gt;format-&gt;palette;
</pre>
<p>Returns the &quot;SDL_Palette&quot; and SDL::Palette of the format of the surface.</p> <h3>BitsPerPixel</h3>
<pre>        $surface-&gt;format-&gt;BitsPerPixel;
</pre>
<p>The number of bits used to represent each pixel in a surface. Usually 8, 16, 24 or 32. (1 to 7 are not allowed when creating a surface or open a video mode</p> <h3>BytesPerPixel</h3>
<pre>        $surface-&gt;format-&gt;BytesPerPixel;
</pre>
<p>The number of bytes used to represent each pixel in a surface. Usually one to four.</p> <h3>[RGBA]loss</h3>
<pre>        $surface-&gt;format-&gt;Rloss; #red   loss
        $surface-&gt;format-&gt;Bloss; #blue  loss
        $surface-&gt;format-&gt;Gloss; #green loss    
        $surface-&gt;format-&gt;Aloss; #alpha loss
</pre>
<p>Precision loss of each color component (2[RGBA]loss)</p> <h3>[RGBA]shift</h3>
<pre>        $surface-&gt;format-&gt;Rshift; #red   shift
        $surface-&gt;format-&gt;Bshift; #blue  shift
        $surface-&gt;format-&gt;Gshift; #green shift  
        $surface-&gt;format-&gt;Ashift; #alpha shift
</pre>
<p>Binary left shift of each color component in the pixel value</p> <h3>[RGBA]mask</h3>
<pre>        $surface-&gt;format-&gt;Rmask; #red   mask
        $surface-&gt;format-&gt;Bmask; #blue  mask
        $surface-&gt;format-&gt;Gmask; #green mask    
        $surface-&gt;format-&gt;Amask; #alpha mask
</pre>
<p>Binary left shift of each color component in the pixel value</p> <h3>colorkey</h3>
<pre>        $surface-&gt;format-&gt;colorkey;
</pre>
<p>Pixel value of transparent pixels.</p> <h3>alpha</h3>
<pre>        $surface-&gt;format-&gt;alpha;
</pre>
<p>Overall surface alpha value</p> <h2>SEE ALSO</h2>
<p>SDL::Surface</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
