---
title: "SDL::Color(3)"
name: "sdl-color"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-color/"
description: "SDL::Color – Format independent color description"
---

<p>SDL::Color – Format independent color description</p> <h3>CATEGORY</h3>
<p>Core, Video, Structure</p> <h2>SYNOPSIS</h2>
<pre><code> my $black = SDL::Color-&gt;new(0, 0, 0);
 my $color = SDL::Color-&gt;new(255, 0, 0);
 my $r = $color-&gt;r; # 255
 my $g = $color-&gt;g; # 0
 my $b = $color-&gt;b; # 0
 $color-&gt;g(255);
 $color-&gt;b(255);
 # $color is now white</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SDL_Color&quot; describes a color in a format independent way.</p> <h2>METHODS</h2> <h3>new</h3>
<pre> my $color = SDL::Color-&gt;new(255, 0, 0);
</pre>
<p>The constructor creates a new color with the specified red, green and blue values.</p> <h3>r</h3>
<pre> my $r = $color-&gt;r;
 $color-&gt;r(128);
</pre>
<p>If passed a value, this method sets the red component of the color; if not, it returns the red component of the color.</p> <h3>g</h3>
<pre> my $g = $color-&gt;g;
 $color-&gt;g(128);
</pre>
<p>If passed a value, this method sets the green component of the color; if not, it returns the green component of the color.</p> <h3>b</h3>
<pre> my $b = $color-&gt;b;
 $color-&gt;b(128);
</pre>
<p>If passed a value, this method sets the blue component of the color; if not, it returns the blue component of the color.</p> <h2>SEE ALSO</h2>
<p>SDL::Surface</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
