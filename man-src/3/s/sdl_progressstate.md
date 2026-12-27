---
title: "SDL_ProgressState(3)"
name: "sdl_progressstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_progressstate/"
description: "SDL_ProgressState – Window progress state"
---

<p>SDL_ProgressState – Window progress state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
typedef enum SDL_ProgressState
{
    SDL_PROGRESS_STATE_INVALID = -1,    /**&lt; An invalid progress state indicating an error; check SDL_GetError() */
    SDL_PROGRESS_STATE_NONE,            /**&lt; No progress bar is shown */
    SDL_PROGRESS_STATE_INDETERMINATE,   /**&lt; The progress bar is shown in a indeterminate state */
    SDL_PROGRESS_STATE_NORMAL,          /**&lt; The progress bar is shown in a normal state */
    SDL_PROGRESS_STATE_PAUSED,          /**&lt; The progress bar is shown in a paused state */
    SDL_PROGRESS_STATE_ERROR            /**&lt; The progress bar is shown in a state indicating the application had an error */
} SDL_ProgressState;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.8.</p>
