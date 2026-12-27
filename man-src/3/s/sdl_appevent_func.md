---
title: "SDL_AppEvent_func(3)"
name: "sdl_appevent_func"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_appevent_func/"
description: "SDL_AppEvent_func – Function pointer typedef for SDL_AppEvent."
---

<p>SDL_AppEvent_func – Function pointer typedef for <b>SDL_AppEvent</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
typedef SDL_AppResult (SDLCALL *SDL_AppEvent_func)(void *appstate, SDL_Event *event);</code></pre><h2>DESCRIPTION</h2>
<p>These are used by <b>SDL_EnterAppMainCallbacks</b>. This mechanism operates behind the scenes for apps using the optional main callbacks. Apps that want to use this should just implement <b>SDL_AppEvent</b> directly.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>appstate</i></dt> 
<dd>an optional pointer, provided by the app in <b>SDL_AppInit</b>.  </dd> 
<dt><i>event</i></dt> 
<dd>the new event for the app to examine.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>SDL_APP_FAILURE</b> to terminate with an error, <b>SDL_APP_SUCCESS</b> to terminate with success, <b>SDL_APP_CONTINUE</b> to continue.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
