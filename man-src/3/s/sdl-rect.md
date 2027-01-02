---
title: "SDL::Rect(3)"
name: "sdl-rect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-rect/"
description: "SDL::Rect – Defines a rectangular area"
---

<p>SDL::Rect – Defines a rectangular area</p> <h3>CATEGORY</h3>
<p>Core, Video, Structure</p> <h2>SYNOPSIS</h2>
<pre><code> my $rect = SDL::Rect-&gt;new(0, 0, 50, 4);
 $rect-&gt;x(1);
 $rect-&gt;y(2);
 $rect-&gt;w(3);
 my $x = $rect-&gt;x; # 1
 my $y = $rect-&gt;y; # 2
 my $w = $rect-&gt;w; # 3
 my $h = $rect-&gt;h; # 4</code></pre><h2>DESCRIPTION</h2>
<p>An &quot;SDL_Rect&quot; defines a rectangular area of pixels.</p> <h2>METHODS</h2> <h3>new</h3>
<pre> my $rect = SDL::Rect-&gt;new( $x, $y, $w, $h );
</pre>
<p>The constructor creates a new rectangle with the specified x, y, width and height values.</p> <h3>x</h3>
<pre> my $x = $rect-&gt;x;
 $rect-&gt;x(128);
</pre>
<p>If passed a value, this method sets the x component of the rectangle; if not, it returns the x component of the rectangle.</p> <h3>y</h3>
<pre> my $y = $rect-&gt;y;
 $rect-&gt;y(128);
</pre>
<p>If passed a value, this method sets the y component of the rectangle; if not, it returns the y component of the rectangle.</p> <h3>w</h3>
<pre> my $w = $rect-&gt;w;
 $rect-&gt;w(128);
</pre>
<p>If passed a value, this method sets the w component of the rectangle; if not, it returns the w component of the rectangle.</p> <h3>h</h3>
<pre> my $h = $rect-&gt;h;
 $rect-&gt;h(128);
</pre>
<p>If passed a value, this method sets the h component of the rectangle; if not, it returns the h component of the rectangle.</p> <h2>SEE ALSO</h2>
<p>SDL::Surface</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
