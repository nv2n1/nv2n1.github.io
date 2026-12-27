---
title: "SDL_ReportAssertion(3)"
name: "sdl_reportassertion"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_reportassertion/"
description: "SDL_ReportAssertion – Never call this directly."
---

<p>SDL_ReportAssertion – Never call this directly.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
SDL_AssertState SDL_ReportAssertion(SDL_AssertData *data,
                                const char *func,
                                const char *file, int line);</code></pre><h2>DESCRIPTION</h2>
<p>Use the <b>SDL_assert</b> macros instead.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>assert data structure.</dd> 
<dt><i>func</i></dt> 
<dd>function name.</dd> 
<dt><i>file</i></dt> 
<dd>file name.</dd> 
<dt><i>line</i></dt> 
<dd>line number.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns assert state.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
