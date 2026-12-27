---
title: "SDL_SetiOSEventPump(3)"
name: "sdl_setioseventpump"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setioseventpump/"
description: "SDL_SetiOSEventPump – Use this function to enable or disable the SDL event pump on Apple iOS."
---

<p>SDL_SetiOSEventPump – Use this function to enable or disable the SDL event pump on Apple iOS.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
void SDL_SetiOSEventPump(bool enabled);</code></pre><h2>DESCRIPTION</h2>
<p>This function is only available on Apple iOS.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>enabled</i></dt> 
<dd>true to enable the event pump, false to disable it.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetiOSAnimationCallback</b>(3)</p>
