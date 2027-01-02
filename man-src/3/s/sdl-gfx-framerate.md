---
title: "SDL::GFX::Framerate(3)"
name: "sdl-gfx-framerate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-gfx-framerate/"
description: "SDL::GFX::Framerate – framerate calculating functions"
---

<p>SDL::GFX::Framerate – framerate calculating functions</p> <h2>CATEGORY</h2>
<p>GFX</p> <h2>DESCRIPTION</h2>
<p>The framerate functions are used to insert delays into the graphics loop to maintain a constant framerate.</p> <h2>METHODS</h2> <h3>init</h3>
<pre> use SDL;
 use SDL::GFX::Framerate;
 use SDL::GFX::FPSManager;
 my $fps = SDL::GFX::FPSManager-&gt;new(0, 0, 0, 0);
 
 SDL::GFX::Framerate::init($fps);
</pre>
<p>Initialize the framerate manager, set default framerate of 30Hz and reset delay interpolation.</p> <h3>set</h3>
<pre> SDL::GFX::Framerate::set($fps, 60);
</pre>
<p>Sets the new desired framerate to 60 frames per second.</p> <h3>get</h3>
<pre> my $rate = SDL::GFX::Framerate::get($fps);
</pre>
<p>Get the currently set framerate of the manager.</p> <h3>delay</h3>
<pre> SDL::GFX::Framerate::delay($fps);
</pre>
<p>Generate a delay to accommodate the currently set framerate. Call once in the graphics/rendering loop. If the computer cannot keep up with the rate (i.e. drawing too slow), the delay is zero and the delay interpolation is reset.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
