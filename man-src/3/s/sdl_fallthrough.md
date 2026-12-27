---
title: "SDL_FALLTHROUGH(3)"
name: "sdl_fallthrough"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_fallthrough/"
description: "SDL_FALLTHROUGH – A macro to signal that a case statement without a break is intentional."
---

<p>SDL_FALLTHROUGH – A macro to signal that a case statement without a <b>break</b> is intentional.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_begin_code.h&gt;
#define SDL_FALLTHROUGH [[fallthrough]]</code></pre><h2>DESCRIPTION</h2>
<p>C compilers have gotten more aggressive about warning when a switch's <b>case</b> block does not end with a <b>break</b> or other flow control statement, flowing into the next case's code, as this is a common accident that leads to strange bugs. But sometimes falling through to the next case is the correct and desired behavior. This symbol lets an app communicate this intention to the compiler, so it doesn't generate a warning.</p>
<p>It is used like this:</p>

<dl> 
 
<dd> <pre>switch (x) {
    case 1:
        DoSomethingOnlyForOne();
        SDL_FALLTHROUGH;  // tell the compiler this was intentional.
    case 2:
        DoSomethingForOneAndTwo();
        break;
}
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
