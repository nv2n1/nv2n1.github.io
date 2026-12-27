---
title: "SDL_AssertBreakpoint(3)"
name: "sdl_assertbreakpoint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_assertbreakpoint/"
description: "SDL_AssertBreakpoint – The macro used when an assertion triggers a breakpoint."
---

<p>SDL_AssertBreakpoint – The macro used when an assertion triggers a breakpoint.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
#define SDL_AssertBreakpoint() SDL_TriggerBreakpoint()</code></pre><h2>DESCRIPTION</h2>
<p>This isn't for direct use by apps; use <b>SDL_assert</b> or <b>SDL_TriggerBreakpoint</b> instead.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
