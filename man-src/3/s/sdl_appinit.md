---
title: "SDL_AppInit(3)"
name: "sdl_appinit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_appinit/"
description: "SDL_AppInit – App-implemented initial entry point for SDL_MAIN_USE_CALLBACKS apps."
---

<p>SDL_AppInit – App-implemented initial entry point for <b>SDL_MAIN_USE_CALLBACKS</b> apps.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
SDL_AppResult SDL_AppInit(void **appstate, int argc, char *argv[]);</code></pre><h2>DESCRIPTION</h2>
<p>Apps implement this function when using <b>SDL_MAIN_USE_CALLBACKS</b>. If using a standard &quot;main&quot; function, you should not supply this.</p>
<p>This function is called by SDL once, at startup. The function should initialize whatever is necessary, possibly create windows and open audio devices, etc. The <b>argc</b> and <b>argv</b> parameters work like they would with a standard &quot;main&quot; function.</p>
<p>This function should not go into an infinite mainloop; it should do any one-time setup it requires and then return.</p>
<p>The app may optionally assign a pointer to <b>*appstate</b>. This pointer will be provided on every future call to the other entry points, to allow application state to be preserved between functions without the app needing to use a global variable. If this isn't set, the pointer will be NULL in future entry points.</p>
<p>If this function returns <b>SDL_APP_CONTINUE</b>, the app will proceed to normal operation, and will begin receiving repeated calls to <b>SDL_AppIterate</b> and <b>SDL_AppEvent</b> for the life of the program. If this function returns <b>SDL_APP_FAILURE</b>, SDL will call <b>SDL_AppQuit</b> and terminate the process with an exit code that reports an error to the platform. If it returns <b>SDL_APP_SUCCESS</b>, SDL calls <b>SDL_AppQuit</b> and terminates with an exit code that reports success to the platform.</p>
<p>This function is called by SDL on the main thread.</p>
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
 <h2>THREAD SAFETY</h2>
<p>This function is called once by SDL, at startup, on a single thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AppIterate</b>(3), <b>SDL_AppEvent</b>(3), <b>SDL_AppQuit</b>(3)</p>
