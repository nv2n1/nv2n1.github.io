---
title: "SDL_HINT_EMSCRIPTEN_ASYNCIFY(3)"
name: "sdl_hint_emscripten_asyncify"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_emscripten_asyncify/"
description: "SDL_HINT_EMSCRIPTEN_ASYNCIFY – Disable giving back control to the browser automatically when running with asyncify."
---

<p>SDL_HINT_EMSCRIPTEN_ASYNCIFY – Disable giving back control to the browser automatically when running with asyncify.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_EMSCRIPTEN_ASYNCIFY "SDL_EMSCRIPTEN_ASYNCIFY"</code></pre><h2>DESCRIPTION</h2>
<p>With -s ASYNCIFY, SDL calls emscripten_sleep during operations such as refreshing the screen or polling events.</p>
<p>This hint only applies to the emscripten platform.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable emscripten_sleep calls (if you give back browser control manually or use asyncify for other purposes).</p>
<p>• &quot;1&quot;: Enable emscripten_sleep calls. (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
