---
title: "SDL::Deprecated(3)"
name: "sdl-deprecated"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-deprecated/"
description: "SDL::Deprecated – Log of Deprecated items per release"
---

<p>SDL::Deprecated – Log of Deprecated items per release</p> <h2>CATEGORY</h2>
<p>Core</p> <h2>RELEASES</h2> <h3>2.517</h3>
<p>Major changes to &quot;SDLx::Controller&quot;.</p>
<p>&quot;quit&quot; is now &quot;stop&quot;. Event handlers no longer end &quot;run&quot; on returning false. Call &quot;stop&quot; explicitly instead.</p>
<p>The first argument to move handlers is the step portion instead of &quot;dt&quot;. The second argument to move handlers, the &quot;t&quot; value, is now the third argument.</p>
<p>&quot;min_t&quot; will limit apps to a framerate of 60 by default.</p> <h3>2.513</h3>
<dl> 
<dt>SDLx::App</dt> 
<dd>SDLx::App::loop() is deprecated.</dd>
</dl> <h3>2.502</h3>
<dl> 
<dt>SDLx::App</dt> 
<dd>Now depends on SDLx::Surface. To get the SDL::Surface, use &quot; -&quot;<b>surface()</b> &gt;. Alternatively <b>SDLx::Surface::display()</b>.</dd> 
<dt>SDLx::Surface</dt> 
<dd>&quot; get_display &quot; is now called SDLx::Surface::display.</dd> 
<dt>SDLx::Sprite::Animated</dt> 
<dd>Has drastically changed, and is still volatile.</dd>
</dl> <h3>2.500</h3>
<dl> 
<dt>SDL::App</dt> 
<dd>SDL::App has migrated to SDLx::App namespace. The reason for this is because it is an extension and not a 1:1 XS/Constant Module to the c library.</dd> 
<dt>SDL::Game::Rect</dt> 
<dd>SDL::Game::Rect has migrated to SDLx::Rect namespace. Same reasoning as above.</dd>
</dl> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
