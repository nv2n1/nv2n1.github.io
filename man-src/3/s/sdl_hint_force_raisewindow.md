---
title: "SDL_HINT_FORCE_RAISEWINDOW(3)"
name: "sdl_hint_force_raisewindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_force_raisewindow/"
description: "SDL_HINT_FORCE_RAISEWINDOW – A variable controlling whether raising the window should be done more forcefully."
---

<p>SDL_HINT_FORCE_RAISEWINDOW – A variable controlling whether raising the window should be done more forcefully.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_FORCE_RAISEWINDOW "SDL_FORCE_RAISEWINDOW"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Honor the OS policy for raising windows. (default)</p>
<p>• &quot;1&quot;: Force the window to be raised, overriding any OS policy.</p>
<p>At present, this is only an issue under MS Windows, which makes it nearly impossible to programmatically move a window to the foreground, for &quot;security&quot; reasons. See http://stackoverflow.com/a/34414846 for a discussion.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
