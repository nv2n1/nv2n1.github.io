---
title: "SDL_AppResult(3)"
name: "sdl_appresult"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_appresult/"
description: "SDL_AppResult – Return values for optional main callbacks."
---

<p>SDL_AppResult – Return values for optional main callbacks.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
typedef enum SDL_AppResult
{
    SDL_APP_CONTINUE,   /**&lt; Value that requests that the app continue from the main callbacks. */
    SDL_APP_SUCCESS,    /**&lt; Value that requests termination with success from the main callbacks. */
    SDL_APP_FAILURE     /**&lt; Value that requests termination with error from the main callbacks. */
} SDL_AppResult;</code></pre><h2>DESCRIPTION</h2>
<p>Returning <b>SDL_APP_SUCCESS</b> or <b>SDL_APP_FAILURE</b> from <b>SDL_AppInit</b>, <b>SDL_AppEvent</b>, or <b>SDL_AppIterate</b> will terminate the program and report success/failure to the operating system. What that means is platform-dependent. On Unix, for example, on success, the process error code will be zero, and on failure it will be 1. This interface doesn't allow you to return specific exit codes, just whether there was an error generally or not.</p>
<p>Returning <b>SDL_APP_CONTINUE</b> from these functions will let the app continue to run.</p>
<p>See <br/> ⟨URL: ⟩ for complete details.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
