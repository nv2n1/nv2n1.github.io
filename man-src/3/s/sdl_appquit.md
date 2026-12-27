---
title: "SDL_AppQuit(3)"
name: "sdl_appquit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_appquit/"
description: "SDL_AppQuit – App-implemented deinit entry point for SDL_MAIN_USE_CALLBACKS apps."
---

<p>SDL_AppQuit – App-implemented deinit entry point for <b>SDL_MAIN_USE_CALLBACKS</b> apps.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
void SDL_AppQuit(void *appstate, SDL_AppResult result);</code></pre><h2>DESCRIPTION</h2>
<p>Apps implement this function when using <b>SDL_MAIN_USE_CALLBACKS</b>. If using a standard &quot;main&quot; function, you should not supply this.</p>
<p>This function is called once by SDL before terminating the program.</p>
<p>This function will be called in all cases, even if <b>SDL_AppInit</b> requests termination at startup.</p>
<p>This function should not go into an infinite mainloop; it should deinitialize any resources necessary, perform whatever shutdown activities, and return.</p>
<p>You do not need to call <b>SDL_Quit</b>() in this function, as SDL will call it after this function returns and before the process terminates, but it is safe to do so.</p>
<p>The <b>appstate</b> parameter is an optional pointer provided by the app during <b>SDL_AppInit</b>(). If the app never provided a pointer, this will be NULL. This function call is the last time this pointer will be provided, so any resources to it should be cleaned up here.</p>
<p>This function is called by SDL on the main thread.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>appstate</i></dt> 
<dd>an optional pointer, provided by the app in <b>SDL_AppInit</b>.  </dd> 
<dt><i>result</i></dt> 
<dd>the result code that terminated the app (success or failure).</dd>
</dl> <h2>THREAD SAFETY</h2>
<p><b>SDL_AppEvent</b>() may get called concurrently with this function if other threads that push events are still active.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AppInit</b>(3)</p>
