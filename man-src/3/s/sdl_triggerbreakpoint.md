---
title: "SDL_TriggerBreakpoint(3)"
name: "sdl_triggerbreakpoint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_triggerbreakpoint/"
description: "SDL_TriggerBreakpoint – Attempt to tell an attached debugger to pause."
---

<p>SDL_TriggerBreakpoint – Attempt to tell an attached debugger to pause.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
#define SDL_TriggerBreakpoint() TriggerABreakpointInAPlatformSpecificManner</code></pre><h2>DESCRIPTION</h2>
<p>This allows an app to programmatically halt (&quot;break&quot;) the debugger as if it had hit a breakpoint, allowing the developer to examine program state, etc.</p>
<p>This is a macro--not a function--so that the debugger breaks on the source code line that used <b>SDL_TriggerBreakpoint</b> and not in some random guts of SDL. <b>SDL_assert</b> uses this macro for the same reason.</p>
<p>If the program is not running under a debugger, <b>SDL_TriggerBreakpoint</b> will likely terminate the app, possibly without warning. If the current platform isn't supported, this macro is left undefined.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
