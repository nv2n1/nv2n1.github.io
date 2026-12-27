---
title: "SDL_LogOutputFunction(3)"
name: "sdl_logoutputfunction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_logoutputfunction/"
description: "SDL_LogOutputFunction – The prototype for the log output callback function."
---

<p>SDL_LogOutputFunction – The prototype for the log output callback function.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_log.h&gt;
typedef void (SDLCALL *SDL_LogOutputFunction)(void *userdata, int category, SDL_LogPriority priority, const char *message);</code></pre><h2>DESCRIPTION</h2>
<p>This function is called by SDL when there is new text to be logged. A mutex is held so that this function is never called by more than one thread at once.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>what was passed as <b>userdata</b> to <b>SDL_SetLogOutputFunction</b>().  </dd> 
<dt><i>category</i></dt> 
<dd>the category of the message.</dd> 
<dt><i>priority</i></dt> 
<dd>the priority of the message.</dd> 
<dt><i>message</i></dt> 
<dd>the message being output.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
