---
title: "SDL_EnterAppMainCallbacks(3)"
name: "sdl_enterappmaincallbacks"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_enterappmaincallbacks/"
description: "SDL_EnterAppMainCallbacks – An entry point for SDL's use in SDL_MAIN_USE_CALLBACKS."
---

<p>SDL_EnterAppMainCallbacks – An entry point for SDL's use in <b>SDL_MAIN_USE_CALLBACKS</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
int SDL_EnterAppMainCallbacks(int argc, char *argv[], SDL_AppInit_func appinit, SDL_AppIterate_func appiter, SDL_AppEvent_func appevent, SDL_AppQuit_func appquit);</code></pre><h2>DESCRIPTION</h2>
<p>Generally, you should not call this function directly. This only exists to hand off work into SDL as soon as possible, where it has a lot more control and functionality available, and make the inline code in <b>SDL_main</b>.h as small as possible.</p>
<p>Not all platforms use this, it's actual use is hidden in a magic header-only library, and you should not call this directly unless you _really_ know what you're doing.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>argc</i></dt> 
<dd>standard Unix main argc.</dd> 
<dt><i>argv</i></dt> 
<dd>standard Unix main argv.</dd> 
<dt><i>appinit</i></dt> 
<dd>the application's <b>SDL_AppInit</b> function.</dd> 
<dt><i>appiter</i></dt> 
<dd>the application's <b>SDL_AppIterate</b> function.</dd> 
<dt><i>appevent</i></dt> 
<dd>the application's <b>SDL_AppEvent</b> function.</dd> 
<dt><i>appquit</i></dt> 
<dd>the application's <b>SDL_AppQuit</b> function.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns standard Unix main return value.</p>
 <h2>THREAD SAFETY</h2>
<p>It is not safe to call this anywhere except as the only function call in <b>SDL_main</b>.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
