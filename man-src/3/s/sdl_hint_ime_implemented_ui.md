---
title: "SDL_HINT_IME_IMPLEMENTED_UI(3)"
name: "sdl_hint_ime_implemented_ui"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_ime_implemented_ui/"
description: "SDL_HINT_IME_IMPLEMENTED_UI – A variable describing what IME UI elements the application can display."
---

<p>SDL_HINT_IME_IMPLEMENTED_UI – A variable describing what IME UI elements the application can display.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_IME_IMPLEMENTED_UI "SDL_IME_IMPLEMENTED_UI"</code></pre><h2>DESCRIPTION</h2>
<p>By default IME UI is handled using native components by the OS where possible, however this can interfere with or not be visible when exclusive fullscreen mode is used.</p>
<p>The variable can be set to a comma separated list containing the following items:</p>
<p>• &quot;none&quot; or &quot;0&quot;: The application can't render any IME elements, and native UI should be used. (default)</p>
<p>• &quot;composition&quot;: The application handles <b>SDL_EVENT_TEXT_EDITING</b> events and can render the composition text.</p>
<p>• &quot;candidates&quot;: The application handles <b>SDL_EVENT_TEXT_EDITING_CANDIDATES</b> and can render the candidate list.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
