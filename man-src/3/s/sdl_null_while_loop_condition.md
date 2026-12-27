---
title: "SDL_NULL_WHILE_LOOP_CONDITION(3)"
name: "sdl_null_while_loop_condition"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_null_while_loop_condition/"
description: "SDL_NULL_WHILE_LOOP_CONDITION – A macro for wrapping code in do {} while (0); without compiler warnings."
---

<p>SDL_NULL_WHILE_LOOP_CONDITION – A macro for wrapping code in <b>do {} while (0);</b> without compiler warnings.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
#define SDL_NULL_WHILE_LOOP_CONDITION (0)</code></pre><h2>DESCRIPTION</h2>
<p>Visual Studio with really aggressive warnings enabled needs this to avoid compiler complaints.</p>
<p>the <b>do {} while (0);</b> trick is useful for wrapping code in a macro that may or may not be a single statement, to avoid various C language accidents.</p>
<p>To use:</p>

<dl> 
 
<dd> <pre>do { SomethingOnce(); } while (SDL_NULL_WHILE_LOOP_CONDITION (0));
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
