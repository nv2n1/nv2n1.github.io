---
title: "SDL_HINT_EMSCRIPTEN_KEYBOARD_ELEMENT(3)"
name: "sdl_hint_emscripten_keyboard_element"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_emscripten_keyboard_element/"
description: "SDL_HINT_EMSCRIPTEN_KEYBOARD_ELEMENT – Override the binding element for keyboard inputs for Emscripten builds."
---

<p>SDL_HINT_EMSCRIPTEN_KEYBOARD_ELEMENT – Override the binding element for keyboard inputs for Emscripten builds.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_EMSCRIPTEN_KEYBOARD_ELEMENT "SDL_EMSCRIPTEN_KEYBOARD_ELEMENT"</code></pre><h2>DESCRIPTION</h2>
<p>This hint only applies to the emscripten platform.</p>
<p>The variable can be one of:</p>
<p>• &quot;#window&quot;: the javascript window object</p>
<p>• &quot;#document&quot;: the javascript document object</p>
<p>• &quot;#screen&quot;: the javascript window.screen object</p>
<p>• &quot;#canvas&quot;: the WebGL canvas element</p>
<p>• &quot;#none&quot;: Don't bind anything at all</p>
<p>• any other string without a leading # sign applies to the element on the page with that ID.</p>
<p>This hint should be set before creating a window.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
