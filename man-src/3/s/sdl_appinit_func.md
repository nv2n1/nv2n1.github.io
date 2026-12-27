---
title: "SDL_AppInit_func(3)"
name: "sdl_appinit_func"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_appinit_func/"
description: "SDL_AppInit_func – Function pointer typedef for SDL_AppInit."
---

<p>SDL_AppInit_func – Function pointer typedef for <b>SDL_AppInit</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
typedef SDL_AppResult (SDLCALL *SDL_AppInit_func)(void **appstate, int argc, char *argv[]);</code></pre><h2>DESCRIPTION</h2>
<p>These are used by <b>SDL_EnterAppMainCallbacks</b>. This mechanism operates behind the scenes for apps using the optional main callbacks. Apps that want to use this should just implement <b>SDL_AppInit</b> directly.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>appstate</i></dt> 
<dd>a place where the app can optionally store a pointer for future use.</dd> 
<dt><i>argc</i></dt> 
<dd>the standard ANSI C main's argc; number of elements in <b>argv</b>.  </dd> 
<dt><i>argv</i></dt> 
<dd>the standard ANSI C main's argv; array of command line arguments.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>SDL_APP_FAILURE</b> to terminate with an error, <b>SDL_APP_SUCCESS</b> to terminate with success, <b>SDL_APP_CONTINUE</b> to continue.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
