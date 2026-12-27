---
title: "SDL_AssertData(3)"
name: "sdl_assertdata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_assertdata/"
description: "SDL_AssertData – Information about an assertion failure."
---

<p>SDL_AssertData – Information about an assertion failure.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
typedef struct SDL_AssertData
{
    bool always_ignore;  /**&lt; true if app should always continue when assertion is triggered. */
    unsigned int trigger_count; /**&lt; Number of times this assertion has been triggered. */
    const char *condition;  /**&lt; A string of this assert's test code. */
    const char *filename;  /**&lt; The source file where this assert lives. */
    int linenum;  /**&lt; The line in `filename` where this assert lives. */
    const char *function;  /**&lt; The name of the function where this assert lives. */
    const struct SDL_AssertData *next;  /**&lt; next item in the linked list. */
} SDL_AssertData;</code></pre><h2>DESCRIPTION</h2>
<p>This structure is filled in with information about a triggered assertion, used by the assertion handler, then added to the assertion report. This is returned as a linked list from <b>SDL_GetAssertionReport</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
