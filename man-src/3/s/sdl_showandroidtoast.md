---
title: "SDL_ShowAndroidToast(3)"
name: "sdl_showandroidtoast"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_showandroidtoast/"
description: "SDL_ShowAndroidToast – Shows an Android toast notification."
---

<p>SDL_ShowAndroidToast – Shows an Android toast notification.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
bool SDL_ShowAndroidToast(const char *message, int duration, int gravity, int xoffset, int yoffset);</code></pre><h2>DESCRIPTION</h2>
<p>Toasts are a sort of lightweight notification that are unique to Android.</p>
<p>https://developer.android.com/guide/topics/ui/notifiers/toasts</p>
<p>Shows toast in UI thread.</p>
<p>For the <b>gravity</b> parameter, choose a value from here, or -1 if you don't have a preference:</p>
<p>https://developer.android.com/reference/android/view/Gravity</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>message</i></dt> 
<dd>text message to be shown.</dd> 
<dt><i>duration</i></dt> 
<dd>0=short, 1=long.</dd> 
<dt><i>gravity</i></dt> 
<dd>where the notification should appear on the screen.</dd> 
<dt><i>xoffset</i></dt> 
<dd>set this parameter only when gravity &gt;=0.</dd> 
<dt><i>yoffset</i></dt> 
<dd>set this parameter only when gravity &gt;=0.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
