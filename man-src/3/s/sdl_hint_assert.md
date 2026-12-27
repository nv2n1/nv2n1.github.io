---
title: "SDL_HINT_ASSERT(3)"
name: "sdl_hint_assert"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_assert/"
description: "SDL_HINT_ASSERT – A variable controlling response to SDL_assert failures."
---

<p>SDL_HINT_ASSERT – A variable controlling response to <b>SDL_assert</b> failures.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_ASSERT "SDL_ASSERT"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following case-sensitive values:</p>
<p>• &quot;abort&quot;: Program terminates immediately.</p>
<p>• &quot;break&quot;: Program triggers a debugger breakpoint.</p>
<p>• &quot;retry&quot;: Program reruns the <b>SDL_assert</b>'s test again.</p>
<p>• &quot;ignore&quot;: Program continues on, ignoring this assertion failure this time.</p>
<p>• &quot;always_ignore&quot;: Program continues on, ignoring this assertion failure for the rest of the run.</p>
<p>Note that <b>SDL_SetAssertionHandler</b> offers a programmatic means to deal with assertion failures through a callback, and this hint is largely intended to be used via environment variables by end users and automated tools.</p>
<p>This hint should be set before an assertion failure is triggered and can be changed at any time.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
