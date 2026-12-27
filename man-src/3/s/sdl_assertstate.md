---
title: "SDL_AssertState(3)"
name: "sdl_assertstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_assertstate/"
description: "SDL_AssertState – Possible outcomes from a triggered assertion."
---

<p>SDL_AssertState – Possible outcomes from a triggered assertion.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
typedef enum SDL_AssertState
{
    SDL_ASSERTION_RETRY,  /**&lt; Retry the assert immediately. */
    SDL_ASSERTION_BREAK,  /**&lt; Make the debugger trigger a breakpoint. */
    SDL_ASSERTION_ABORT,  /**&lt; Terminate the program. */
    SDL_ASSERTION_IGNORE,  /**&lt; Ignore the assert. */
    SDL_ASSERTION_ALWAYS_IGNORE  /**&lt; Ignore the assert from now on. */
} SDL_AssertState;</code></pre><h2>DESCRIPTION</h2>
<p>When an enabled assertion triggers, it may call the assertion handler (possibly one provided by the app via <b>SDL_SetAssertionHandler</b>), which will return one of these values, possibly after asking the user.</p>
<p>Then SDL will respond based on this outcome (loop around to retry the condition, try to break in a debugger, kill the program, or ignore the problem).</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
