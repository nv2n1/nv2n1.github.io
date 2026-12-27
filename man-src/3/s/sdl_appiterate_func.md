---
title: "SDL_AppIterate_func(3)"
name: "sdl_appiterate_func"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_appiterate_func/"
description: "SDL_AppIterate_func – Function pointer typedef for SDL_AppIterate."
---

<p>SDL_AppIterate_func – Function pointer typedef for <b>SDL_AppIterate</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
typedef SDL_AppResult (SDLCALL *SDL_AppIterate_func)(void *appstate);</code></pre><h2>DESCRIPTION</h2>
<p>These are used by <b>SDL_EnterAppMainCallbacks</b>. This mechanism operates behind the scenes for apps using the optional main callbacks. Apps that want to use this should just implement <b>SDL_AppIterate</b> directly.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>appstate</i></dt> 
<dd>an optional pointer, provided by the app in <b>SDL_AppInit</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>SDL_APP_FAILURE</b> to terminate with an error, <b>SDL_APP_SUCCESS</b> to terminate with success, <b>SDL_APP_CONTINUE</b> to continue.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
