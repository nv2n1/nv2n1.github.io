---
title: "SDL_iOSAnimationCallback(3)"
name: "sdl_iosanimationcallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_iosanimationcallback/"
description: "SDL_iOSAnimationCallback – The prototype for an Apple iOS animation callback."
---

<p>SDL_iOSAnimationCallback – The prototype for an Apple iOS animation callback.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
typedef void (SDLCALL *SDL_iOSAnimationCallback)(void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>This datatype is only useful on Apple iOS.</p>
<p>After passing a function pointer of this type to <b>SDL_SetiOSAnimationCallback</b>, the system will call that function pointer at a regular interval.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>what was passed as <b>callbackParam</b> to <b>SDL_SetiOSAnimationCallback</b> as <b>callbackParam</b>.  </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetiOSAnimationCallback</b>(3)</p>
