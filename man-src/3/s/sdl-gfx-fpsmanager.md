---
title: "SDL::GFX::FPSManager(3)"
name: "sdl-gfx-fpsmanager"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-gfx-fpsmanager/"
description: "SDL::GFX::FPSManager – data structure used by SDL::GFX::Framerate"
---

<p>SDL::GFX::FPSManager – data structure used by SDL::GFX::Framerate</p> <h2>CATEGORY</h2>
<p>GFX, Structure</p> <h2>METHODS</h2> <h3>new</h3>
<pre> use SDL;
 use SDL::GFX::Framerate;
 use SDL::GFX::FPSManager;
 my $fps = SDL::GFX::FPSManager-&gt;new(0, 0, 0, 0);
</pre>
<p>Initialize the framerate manager object. Arguments: framecount, rateticks, lastticks, rate.</p> <h3>framecount</h3>
<pre> my $fc = $fps-&gt;framecount;
</pre>
<p>Returns the &quot;framecount&quot;.</p> <h3>rateticks</h3>
<pre> my $rt = $fps-&gt;rateticks;
</pre>
<p>Returns the &quot;rateticks&quot;.</p> <h3>lastticks</h3>
<pre> my $lt = $fps-&gt;lastticks;
</pre>
<p>Returns the &quot;lastticks&quot;.</p> <h3>rate</h3>
<pre> my $r = $fps-&gt;rate;
</pre>
<p>Returns the &quot;rate&quot;.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
