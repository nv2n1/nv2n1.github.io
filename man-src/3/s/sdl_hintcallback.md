---
title: "SDL_HintCallback(3)"
name: "sdl_hintcallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hintcallback/"
description: "SDL_HintCallback – A callback used to send notifications of hint value changes."
---

<p>SDL_HintCallback – A callback used to send notifications of hint value changes.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
typedef void(SDLCALL *SDL_HintCallback)(void *userdata, const char *name, const char *oldValue, const char *newValue);</code></pre><h2>DESCRIPTION</h2>
<p>This is called an initial time during <b>SDL_AddHintCallback</b> with the hint's current value, and then again each time the hint's value changes. In the initial call, the current value is in both <b>oldValue</b> and <b>newValue</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>what was passed as <b>userdata</b> to <b>SDL_AddHintCallback</b>().  </dd> 
<dt><i>name</i></dt> 
<dd>what was passed as <b>name</b> to <b>SDL_AddHintCallback</b>().  </dd> 
<dt><i>oldValue</i></dt> 
<dd>the previous hint value.</dd> 
<dt><i>newValue</i></dt> 
<dd>the new value hint is to be set to.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This callback is fired from whatever thread is setting a new hint value. SDL holds a lock on the hint subsystem when calling this callback.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddHintCallback</b>(3)</p>
