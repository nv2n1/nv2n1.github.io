---
title: "SDL_HINT_MAC_OPTION_AS_ALT(3)"
name: "sdl_hint_mac_option_as_alt"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mac_option_as_alt/"
description: "SDL_HINT_MAC_OPTION_AS_ALT – A variable controlling whether the Option key on macOS should be remapped to act as the Alt key."
---

<p>SDL_HINT_MAC_OPTION_AS_ALT – A variable controlling whether the Option key on macOS should be remapped to act as the Alt key.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MAC_OPTION_AS_ALT "SDL_MAC_OPTION_AS_ALT"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;none&quot;: The Option key is not remapped to Alt. (default)</p>
<p>• &quot;only_left&quot;: Only the left Option key is remapped to Alt.</p>
<p>• &quot;only_right&quot;: Only the right Option key is remapped to Alt.</p>
<p>• &quot;both&quot;: Both Option keys are remapped to Alt.</p>
<p>This will prevent the triggering of key compositions that rely on the Option key, but will still send the Alt modifier for keyboard events. In the case that both Alt and Option are pressed, the Option key will be ignored. This is particularly useful for applications like terminal emulators and graphical user interfaces (GUIs) that rely on Alt key functionality for shortcuts or navigation. This does not apply to <b>SDL_GetKeyFromScancode</b> and only has an effect if IME is enabled.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
