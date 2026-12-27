---
title: "SDL_ASSERT_LEVEL(3)"
name: "sdl_assert_level"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_assert_level/"
description: "SDL_ASSERT_LEVEL – The level of assertion aggressiveness."
---

<p>SDL_ASSERT_LEVEL – The level of assertion aggressiveness.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
#define SDL_ASSERT_LEVEL SomeNumberBasedOnVariousFactors</code></pre><h2>DESCRIPTION</h2>
<p>This value changes depending on compiler options and other preprocessor defines.</p>
<p>It is currently one of the following values, but future SDL releases might add more:</p>
<p>• 0: All SDL assertion macros are disabled.</p>
<p>• 1: Release settings: <b>SDL_assert</b> disabled, <b>SDL_assert_release</b> enabled.</p>
<p>• 2: Debug settings: <b>SDL_assert</b> and <b>SDL_assert_release</b> enabled.</p>
<p>• 3: Paranoid settings: All SDL assertion macros enabled, including <b>SDL_assert_paranoid</b>.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
