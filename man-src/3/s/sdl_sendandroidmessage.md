---
title: "SDL_SendAndroidMessage(3)"
name: "sdl_sendandroidmessage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_sendandroidmessage/"
description: "SDL_SendAndroidMessage – Send a user command to SDLActivity."
---

<p>SDL_SendAndroidMessage – Send a user command to SDLActivity.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
bool SDL_SendAndroidMessage(Uint32 command, int param);</code></pre><h2>DESCRIPTION</h2>
<p>Override &quot;boolean onUnhandledMessage(Message msg)&quot; to handle the message.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>command</i></dt> 
<dd>user command that must be greater or equal to 0x8000.</dd> 
<dt><i>param</i></dt> 
<dd>user parameter.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
