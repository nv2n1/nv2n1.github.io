---
title: "SDL_HINT_X11_FORCE_OVERRIDE_REDIRECT(3)"
name: "sdl_hint_x11_force_override_redirect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_x11_force_override_redirect/"
description: "SDL_HINT_X11_FORCE_OVERRIDE_REDIRECT – A variable controlling whether X11 windows are marked as override-redirect."
---

<p>SDL_HINT_X11_FORCE_OVERRIDE_REDIRECT – A variable controlling whether X11 windows are marked as override-redirect.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_X11_FORCE_OVERRIDE_REDIRECT "SDL_X11_FORCE_OVERRIDE_REDIRECT"</code></pre><h2>DESCRIPTION</h2>
<p>If set, this _might_ increase framerate at the expense of the desktop not working as expected. Override-redirect windows aren't noticed by the window manager at all.</p>
<p>You should probably only use this for fullscreen windows, and you probably shouldn't even use it for that. But it's here if you want to try!</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Do not mark the window as override-redirect. (default)</p>
<p>• &quot;1&quot;: Mark the window as override-redirect.</p>
<p>This hint should be set before creating a window.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
