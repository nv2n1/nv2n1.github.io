---
title: "SDL_HINT_RETURN_KEY_HIDES_IME(3)"
name: "sdl_hint_return_key_hides_ime"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_return_key_hides_ime/"
description: "SDL_HINT_RETURN_KEY_HIDES_IME – A variable to control whether the return key on the soft keyboard should hide the soft keyboard on Android and iOS."
---

<p>SDL_HINT_RETURN_KEY_HIDES_IME – A variable to control whether the return key on the soft keyboard should hide the soft keyboard on Android and iOS.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_RETURN_KEY_HIDES_IME "SDL_RETURN_KEY_HIDES_IME"</code></pre><h2>DESCRIPTION</h2>
<p>This hint sets the default value of <b>SDL_PROP_TEXTINPUT_MULTILINE_BOOLEAN</b>.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: The return key will be handled as a key event. (default)</p>
<p>• &quot;1&quot;: The return key will hide the keyboard.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
