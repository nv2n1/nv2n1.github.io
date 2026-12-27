---
title: "SDL_RequestAndroidPermission(3)"
name: "sdl_requestandroidpermission"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_requestandroidpermission/"
description: "SDL_RequestAndroidPermission – Request permissions at runtime, asynchronously."
---

<p>SDL_RequestAndroidPermission – Request permissions at runtime, asynchronously.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
bool SDL_RequestAndroidPermission(const char *permission, SDL_RequestAndroidPermissionCallback cb, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>You do not need to call this for built-in functionality of SDL; recording from a microphone or reading images from a camera, using standard SDL APIs, will manage permission requests for you.</p>
<p>This function never blocks. Instead, the app-supplied callback will be called when a decision has been made. This callback may happen on a different thread, and possibly much later, as it might wait on a user to respond to a system dialog. If permission has already been granted for a specific entitlement, the callback will still fire, probably on the current thread and before this function returns.</p>
<p>If the request submission fails, this function returns -1 and the callback will NOT be called, but this should only happen in catastrophic conditions, like memory running out. Normally there will be a yes or no to the request through the callback.</p>
<p>For the <b>permission</b> parameter, choose a value from here:</p>
<p>https://developer.android.com/reference/android/Manifest.permission</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>permission</i></dt> 
<dd>the permission to request.</dd> 
<dt><i>cb</i></dt> 
<dd>the callback to trigger when the request has a response.</dd> 
<dt><i>userdata</i></dt> 
<dd>an app-controlled pointer that is passed to the callback.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the request was submitted, false if there was an error submitting. The result of the request is only ever reported through the callback, not this return value.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
