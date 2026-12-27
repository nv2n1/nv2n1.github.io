---
title: "SDL_AppIterate(3)"
name: "sdl_appiterate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_appiterate/"
description: "SDL_AppIterate – App-implemented iteration entry point for SDL_MAIN_USE_CALLBACKS apps."
---

<p>SDL_AppIterate – App-implemented iteration entry point for <b>SDL_MAIN_USE_CALLBACKS</b> apps.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
SDL_AppResult SDL_AppIterate(void *appstate);</code></pre><h2>DESCRIPTION</h2>
<p>Apps implement this function when using <b>SDL_MAIN_USE_CALLBACKS</b>. If using a standard &quot;main&quot; function, you should not supply this.</p>
<p>This function is called repeatedly by SDL after <b>SDL_AppInit</b> returns <b>SDL_APP_CONTINUE</b>. The function should operate as a single iteration the program's primary loop; it should update whatever state it needs and draw a new frame of video, usually.</p>
<p>On some platforms, this function will be called at the refresh rate of the display (which might change during the life of your app!). There are no promises made about what frequency this function might run at. You should use SDL's timer functions if you need to see how much time has passed since the last iteration.</p>
<p>There is no need to process the SDL event queue during this function; SDL will send events as they arrive in <b>SDL_AppEvent</b>, and in most cases the event queue will be empty when this function runs anyhow.</p>
<p>This function should not go into an infinite mainloop; it should do one iteration of whatever the program does and return.</p>
<p>The <b>appstate</b> parameter is an optional pointer provided by the app during <b>SDL_AppInit</b>(). If the app never provided a pointer, this will be NULL.</p>
<p>If this function returns <b>SDL_APP_CONTINUE</b>, the app will continue normal operation, receiving repeated calls to <b>SDL_AppIterate</b> and <b>SDL_AppEvent</b> for the life of the program. If this function returns <b>SDL_APP_FAILURE</b>, SDL will call <b>SDL_AppQuit</b> and terminate the process with an exit code that reports an error to the platform. If it returns <b>SDL_APP_SUCCESS</b>, SDL calls <b>SDL_AppQuit</b> and terminates with an exit code that reports success to the platform.</p>
<p>This function is called by SDL on the main thread.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>appstate</i></dt> 
<dd>an optional pointer, provided by the app in <b>SDL_AppInit</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>SDL_APP_FAILURE</b> to terminate with an error, <b>SDL_APP_SUCCESS</b> to terminate with success, <b>SDL_APP_CONTINUE</b> to continue.</p>
 <h2>THREAD SAFETY</h2>
<p>This function may get called concurrently with <b>SDL_AppEvent</b>() for events not pushed on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AppInit</b>(3), <b>SDL_AppEvent</b>(3)</p>
