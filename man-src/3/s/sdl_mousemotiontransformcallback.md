---
title: "SDL_MouseMotionTransformCallback(3)"
name: "sdl_mousemotiontransformcallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mousemotiontransformcallback/"
description: "SDL_MouseMotionTransformCallback – A callback used to transform mouse motion delta from raw values."
---

<p>SDL_MouseMotionTransformCallback – A callback used to transform mouse motion delta from raw values.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
typedef void (SDLCALL *SDL_MouseMotionTransformCallback)( void *userdata, Uint64 timestamp, SDL_Window *window, SDL_MouseID mouseID, float *x, float *y);</code></pre><h2>DESCRIPTION</h2>
<p>This is called during SDL's handling of platform mouse events to scale the values of the resulting motion delta.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>what was passed as <b>userdata</b> to <b>SDL_SetRelativeMouseTransform</b>().  </dd> 
<dt><i>timestamp</i></dt> 
<dd>the associated time at which this mouse motion event was received.</dd> 
<dt><i>window</i></dt> 
<dd>the associated window to which this mouse motion event was addressed.</dd> 
<dt><i>mouseID</i></dt> 
<dd>the associated mouse from which this mouse motion event was emitted.</dd> 
<dt><i>x</i></dt> 
<dd>pointer to a variable that will be treated as the resulting x-axis motion.</dd> 
<dt><i>y</i></dt> 
<dd>pointer to a variable that will be treated as the resulting y-axis motion.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This callback is called by SDL's internal mouse input processing procedure, which may be a thread separate from the main event loop that is run at realtime priority. Stalling this thread with too much work in the callback can therefore potentially freeze the entire system. Care should be taken with proper synchronization practices when adding other side effects beyond mutation of the x and y values.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetRelativeMouseTransform</b>(3)</p>
