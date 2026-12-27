---
title: "SDL_assert(3)"
name: "sdl_assert"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_assert/"
description: "SDL_assert – An assertion test that is normally performed only in debug builds."
---

<p>SDL_assert – An assertion test that is normally performed only in debug builds.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
#define SDL_assert(condition) if (assertion_enabled &amp;&amp; (condition)) { trigger_assertion; }</code></pre><h2>DESCRIPTION</h2>
<p>This macro is enabled when the <b>SDL_ASSERT_LEVEL</b> is &gt;= 2, otherwise it is disabled. This is meant to only do these tests in debug builds, so they can tend to be more expensive, and they are meant to bring everything to a halt when they fail, with the programmer there to assess the problem.</p>
<p>In short: you can sprinkle these around liberally and assume they will evaporate out of the build when building for end-users.</p>
<p>When assertions are disabled, this wraps <b>condition</b> in a <b>sizeof</b> operator, which means any function calls and side effects will not run, but the compiler will not complain about any otherwise-unused variables that are only referenced in the assertion.</p>
<p>One can set the environment variable <b></b>&quot;<b>SDL_ASSERT</b>&quot; to one of several strings (&quot;abort&quot;, &quot;break&quot;, &quot;retry&quot;, &quot;ignore&quot;, &quot;always_ignore&quot;) to force a default behavior, which may be desirable for automation purposes. If your platform requires GUI interfaces to happen on the main thread but you're debugging an assertion in a background thread, it might be desirable to set this to &quot;break&quot; so that your debugger takes control as soon as assert is triggered, instead of risking a bad UI interaction (deadlock, etc) in the application.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>condition</i></dt> 
<dd>boolean value to test.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
