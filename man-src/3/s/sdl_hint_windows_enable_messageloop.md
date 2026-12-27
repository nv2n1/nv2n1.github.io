---
title: "SDL_HINT_WINDOWS_ENABLE_MESSAGELOOP(3)"
name: "sdl_hint_windows_enable_messageloop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_windows_enable_messageloop/"
description: "SDL_HINT_WINDOWS_ENABLE_MESSAGELOOP – A variable controlling whether the windows message loop is processed by SDL."
---

<p>SDL_HINT_WINDOWS_ENABLE_MESSAGELOOP – A variable controlling whether the windows message loop is processed by SDL.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WINDOWS_ENABLE_MESSAGELOOP "SDL_WINDOWS_ENABLE_MESSAGELOOP"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: The window message loop is not run.</p>
<p>• &quot;1&quot;: The window message loop is processed in <b>SDL_PumpEvents</b>(). (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
