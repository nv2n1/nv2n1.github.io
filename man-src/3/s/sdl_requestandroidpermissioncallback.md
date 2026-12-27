---
title: "SDL_RequestAndroidPermissionCallback(3)"
name: "sdl_requestandroidpermissioncallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_requestandroidpermissioncallback/"
description: "SDL_RequestAndroidPermissionCallback – Callback that presents a response from a SDL_RequestAndroidPermission call."
---

<p>SDL_RequestAndroidPermissionCallback – Callback that presents a response from a <b>SDL_RequestAndroidPermission</b> call.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
typedef void (SDLCALL *SDL_RequestAndroidPermissionCallback)(void *userdata, const char *permission, bool granted);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>an app-controlled pointer that is passed to the callback.</dd> 
<dt><i>permission</i></dt> 
<dd>the Android-specific permission name that was requested.</dd> 
<dt><i>granted</i></dt> 
<dd>true if permission is granted, false if denied.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RequestAndroidPermission</b>(3)</p>
