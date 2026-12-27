---
title: "SDL_assert_always(3)"
name: "sdl_assert_always"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_assert_always/"
description: "SDL_assert_always – An assertion test that is always performed."
---

<p>SDL_assert_always – An assertion test that is always performed.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
#define SDL_assert_always(condition) SDL_enabled_assert(condition)</code></pre><h2>DESCRIPTION</h2>
<p>This macro is always enabled no matter what <b>SDL_ASSERT_LEVEL</b> is set to. You almost never want to use this, as it could trigger on an end-user's system, crashing your program.</p>
<p>One can set the environment variable <b></b>&quot;<b>SDL_ASSERT</b>&quot; to one of several strings (&quot;abort&quot;, &quot;break&quot;, &quot;retry&quot;, &quot;ignore&quot;, &quot;always_ignore&quot;) to force a default behavior, which may be desirable for automation purposes. If your platform requires GUI interfaces to happen on the main thread but you're debugging an assertion in a background thread, it might be desirable to set this to &quot;break&quot; so that your debugger takes control as soon as assert is triggered, instead of risking a bad UI interaction (deadlock, etc) in the application.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>condition</i></dt> 
<dd>boolean value to test.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
