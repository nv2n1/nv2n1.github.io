---
title: "SDL_assert_release(3)"
name: "sdl_assert_release"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_assert_release/"
description: "SDL_assert_release – An assertion test that is performed even in release builds."
---

<p>SDL_assert_release – An assertion test that is performed even in release builds.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
#define SDL_assert_release(condition) SDL_disabled_assert(condition)</code></pre><h2>DESCRIPTION</h2>
<p>This macro is enabled when the <b>SDL_ASSERT_LEVEL</b> is &gt;= 1, otherwise it is disabled. This is meant to be for tests that are cheap to make and extremely unlikely to fail; generally it is frowned upon to have an assertion failure in a release build, so these assertions generally need to be of more than life-and-death importance if there's a chance they might trigger. You should almost always consider handling these cases more gracefully than an assert allows.</p>
<p>When assertions are disabled, this wraps <b>condition</b> in a <b>sizeof</b> operator, which means any function calls and side effects will not run, but the compiler will not complain about any otherwise-unused variables that are only referenced in the assertion.</p>
<p>One can set the environment variable <b></b>&quot;<b>SDL_ASSERT</b>&quot; to one of several strings (&quot;abort&quot;, &quot;break&quot;, &quot;retry&quot;, &quot;ignore&quot;, &quot;always_ignore&quot;) to force a default behavior, which may be desirable for automation purposes. If your platform requires GUI interfaces to happen on the main thread but you're debugging an assertion in a background thread, it might be desirable to set this to &quot;break&quot; so that your debugger takes control as soon as assert is triggered, instead of risking a bad UI interaction (deadlock, etc) in the application. *</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>condition</i></dt> 
<dd>boolean value to test.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
