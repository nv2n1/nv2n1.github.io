---
title: "SDL_GetKeyboards(3)"
name: "sdl_getkeyboards"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getkeyboards/"
description: "SDL_GetKeyboards – Get a list of currently connected keyboards."
---

<p>SDL_GetKeyboards – Get a list of currently connected keyboards.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
SDL_KeyboardID * SDL_GetKeyboards(int *count);</code></pre><h2>DESCRIPTION</h2>
<p>Note that this will include any device or virtual driver that includes keyboard functionality, including some mice, KVM switches, motherboard power buttons, etc. You should wait for input from a device before you consider it actively in use.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of keyboards returned, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a 0 terminated array of keyboards instance IDs or NULL on failure; call <b>SDL_GetError</b>() for more information. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetKeyboardNameForID</b>(3), <b>SDL_HasKeyboard</b>(3)</p>
