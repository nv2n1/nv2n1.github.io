---
title: "SDL_AppEvent(3)"
name: "sdl_appevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_appevent/"
description: "SDL_AppEvent – App-implemented event entry point for SDL_MAIN_USE_CALLBACKS apps."
---

<p>SDL_AppEvent – App-implemented event entry point for <b>SDL_MAIN_USE_CALLBACKS</b> apps.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
SDL_AppResult SDL_AppEvent(void *appstate, SDL_Event *event);</code></pre><h2>DESCRIPTION</h2>
<p>Apps implement this function when using <b>SDL_MAIN_USE_CALLBACKS</b>. If using a standard &quot;main&quot; function, you should not supply this.</p>
<p>This function is called as needed by SDL after <b>SDL_AppInit</b> returns <b>SDL_APP_CONTINUE</b>. It is called once for each new event.</p>
<p>There is (currently) no guarantee about what thread this will be called from; whatever thread pushes an event onto SDL's queue will trigger this function. SDL is responsible for pumping the event queue between each call to <b>SDL_AppIterate</b>, so in normal operation one should only get events in a serial fashion, but be careful if you have a thread that explicitly calls <b>SDL_PushEvent</b>. SDL itself will push events to the queue on the main thread.</p>
<p>Events sent to this function are not owned by the app; if you need to save the data, you should copy it.</p>
<p>This function should not go into an infinite mainloop; it should handle the provided event appropriately and return.</p>
<p>The <b>appstate</b> parameter is an optional pointer provided by the app during <b>SDL_AppInit</b>(). If the app never provided a pointer, this will be NULL.</p>
<p>If this function returns <b>SDL_APP_CONTINUE</b>, the app will continue normal operation, receiving repeated calls to <b>SDL_AppIterate</b> and <b>SDL_AppEvent</b> for the life of the program. If this function returns <b>SDL_APP_FAILURE</b>, SDL will call <b>SDL_AppQuit</b> and terminate the process with an exit code that reports an error to the platform. If it returns <b>SDL_APP_SUCCESS</b>, SDL calls <b>SDL_AppQuit</b> and terminates with an exit code that reports success to the platform.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>appstate</i></dt> 
<dd>an optional pointer, provided by the app in <b>SDL_AppInit</b>.  </dd> 
<dt><i>event</i></dt> 
<dd>the new event for the app to examine.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>SDL_APP_FAILURE</b> to terminate with an error, <b>SDL_APP_SUCCESS</b> to terminate with success, <b>SDL_APP_CONTINUE</b> to continue.</p>
 <h2>THREAD SAFETY</h2>
<p>This function may get called concurrently with <b>SDL_AppIterate</b>() or <b>SDL_AppQuit</b>() for events not pushed from the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AppInit</b>(3), <b>SDL_AppIterate</b>(3)</p>
