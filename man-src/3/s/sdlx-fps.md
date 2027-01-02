---
title: "SDLx::FPS(3)"
name: "sdlx-fps"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlx-fps/"
description: "SDLx::FPS – a more convenient way to set a framerate"
---

<p>SDLx::FPS – a more convenient way to set a framerate</p> <h2>SYNOPSIS</h2>
<pre><code> use SDLx::FPS;
 my $fps = SDLx::FPS-&gt;new(fps =&gt; 60);
 while(1) { # Main game loop
     # Do game related stuff
     $fps-&gt;delay;
 }</code></pre><h2>DESCRIPTION</h2>
<p>SDLx::FPS simplifies the task of giving your game a framerate. Basically, it combines the methods of &quot;SDL::GFX::Framerate&quot; and &quot;SDL::GFX::FPSManager&quot; into a single module. Use it to delay the main loop to keep it at a specified framerate.</p> <h2>METHODS</h2> <h3>new</h3>
<pre> my $fps = SDLx::FPS-&gt;new( fps =&gt; 30 );
</pre>
<p>No arguments are required, if no &quot;fps&quot; is specified, the default FPS is 30.</p> <h3>set</h3>
<pre> $fps-&gt;set($new_framerate);
</pre>
<p>Same as &quot;SDL::GFX::Framerate::set&quot;. Set the new desired framerate.</p> <h3>get</h3>
<p>Same as &quot;SDL::GFX::Framerate::get&quot;. Get the currently set framerate.</p> <h3>delay</h3>
<p>Same as &quot;SDL::GFX::Framerate::delay&quot;. Generate a delay to accommodate currently set framerate. Call once in the graphics/rendering loop. If the computer cannot keep up with the rate (i.e. drawing too slow), the delay is 0 and the delay interpolation is reset.</p> <h3>framecount</h3>
<p>Return the &quot;framecount&quot;.</p> <h3>rateticks</h3>
<p>Return the &quot;rateticks&quot;.</p> <h3>lastticks</h3>
<p>Return the &quot;lastticks&quot;.</p> <h3>rate</h3>
<p>Return the &quot;rate&quot;.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>SEE ALSO</h2>
<p>SDL::GFX::Framerate, SDL::GFX::FPSManager</p>
