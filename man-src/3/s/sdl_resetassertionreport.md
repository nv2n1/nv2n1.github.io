---
title: "SDL_ResetAssertionReport(3)"
name: "sdl_resetassertionreport"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_resetassertionreport/"
description: "SDL_ResetAssertionReport – Clear the list of all assertion failures."
---

<p>SDL_ResetAssertionReport – Clear the list of all assertion failures.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
void SDL_ResetAssertionReport(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function will clear the list of all assertions triggered up to that point. Immediately following this call, <b>SDL_GetAssertionReport</b> will return no items. In addition, any previously-triggered assertions will be reset to a trigger_count of zero, and their always_ignore state will be false.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe. Other threads triggering an assertion, or simultaneously calling this function may cause memory leaks or crashes.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAssertionReport</b>(3)</p>
