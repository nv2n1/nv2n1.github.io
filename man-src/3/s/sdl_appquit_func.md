---
title: "SDL_AppQuit_func(3)"
name: "sdl_appquit_func"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_appquit_func/"
description: "SDL_AppQuit_func – Function pointer typedef for SDL_AppQuit."
---

<p>SDL_AppQuit_func – Function pointer typedef for <b>SDL_AppQuit</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
typedef void (SDLCALL *SDL_AppQuit_func)(void *appstate, SDL_AppResult result);</code></pre><h2>DESCRIPTION</h2>
<p>These are used by <b>SDL_EnterAppMainCallbacks</b>. This mechanism operates behind the scenes for apps using the optional main callbacks. Apps that want to use this should just implement <b>SDL_AppEvent</b> directly.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>appstate</i></dt> 
<dd>an optional pointer, provided by the app in <b>SDL_AppInit</b>.  </dd> 
<dt><i>result</i></dt> 
<dd>the result code that terminated the app (success or failure).</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
