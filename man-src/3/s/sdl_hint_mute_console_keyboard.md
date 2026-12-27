---
title: "SDL_HINT_MUTE_CONSOLE_KEYBOARD(3)"
name: "sdl_hint_mute_console_keyboard"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mute_console_keyboard/"
description: "SDL_HINT_MUTE_CONSOLE_KEYBOARD – A variable controlling whether the keyboard should be muted on the console."
---

<p>SDL_HINT_MUTE_CONSOLE_KEYBOARD – A variable controlling whether the keyboard should be muted on the console.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MUTE_CONSOLE_KEYBOARD "SDL_MUTE_CONSOLE_KEYBOARD"</code></pre><h2>DESCRIPTION</h2>
<p>Normally the keyboard is muted while SDL applications are running so that keyboard input doesn't show up as key strokes on the console. This hint allows you to turn that off for debugging purposes.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Allow keystrokes to go through to the console.</p>
<p>• &quot;1&quot;: Mute keyboard input so it doesn't show up on the console. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
