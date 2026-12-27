---
title: "SDL_SetiOSAnimationCallback(3)"
name: "sdl_setiosanimationcallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setiosanimationcallback/"
description: "SDL_SetiOSAnimationCallback – Use this function to set the animation callback on Apple iOS."
---

<p>SDL_SetiOSAnimationCallback – Use this function to set the animation callback on Apple iOS.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
bool SDL_SetiOSAnimationCallback(SDL_Window *window, int interval, SDL_iOSAnimationCallback callback, void *callbackParam);</code></pre><h2>DESCRIPTION</h2>
<p>The function prototype for <b>callback</b> is:</p>

<dl> 
 
<dd> <pre>void callback(void *callbackParam);
    </pre> </dd>
</dl>
<p>Where its parameter, <b>callbackParam</b>, is what was passed as <b>callbackParam</b> to <b>SDL_SetiOSAnimationCallback</b>().</p>
<p>This function is only available on Apple iOS.</p>
<p>For more information see:</p>
<p>https://wiki.libsdl.org/SDL3/README-ios</p>
<p>Note that if you use the &quot;main callbacks&quot; instead of a standard C <b>main</b> function, you don't have to use this API, as SDL will manage this for you.</p>
<p>Details on main callbacks are here:</p>
<p>https://wiki.libsdl.org/SDL3/README-main-functions</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window for which the animation callback should be set.</dd> 
<dt><i>interval</i></dt> 
<dd>the number of frames after which <b>callback</b> will be called.</dd> 
<dt><i>callback</i></dt> 
<dd>the function to call for every frame.</dd> 
<dt><i>callbackParam</i></dt> 
<dd>a pointer that is passed to <b>callback</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetiOSEventPump</b>(3)</p>
