---
title: "SDL_AcquireCameraFrame(3)"
name: "sdl_acquirecameraframe"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_acquirecameraframe/"
description: "SDL_AcquireCameraFrame – Acquire a frame."
---

<p>SDL_AcquireCameraFrame – Acquire a frame.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
SDL_Surface * SDL_AcquireCameraFrame(SDL_Camera *camera, Uint64 *timestampNS);</code></pre><h2>DESCRIPTION</h2>
<p>The frame is a memory pointer to the image data, whose size and format are given by the spec requested when opening the device.</p>
<p>This is a non blocking API. If there is a frame available, a non-NULL surface is returned, and timestampNS will be filled with a non-zero value.</p>
<p>Note that an error case can also return NULL, but a NULL by itself is normal and just signifies that a new frame is not yet available. Note that even if a camera device fails outright (a USB camera is unplugged while in use, etc), SDL will send an event separately to notify the app, but continue to provide blank frames at ongoing intervals until <b>SDL_CloseCamera</b>() is called, so real failure here is almost always an out of memory condition.</p>
<p>After use, the frame should be released with <b>SDL_ReleaseCameraFrame</b>(). If you don't do this, the system may stop providing more video!</p>
<p>Do not call <b>SDL_DestroySurface</b>() on the returned surface! It must be given back to the camera subsystem with <b>SDL_ReleaseCameraFrame</b>!</p>
<p>If the system is waiting for the user to approve access to the camera, as some platforms require, this will return NULL (no frames available); you should either wait for an <b>SDL_EVENT_CAMERA_DEVICE_APPROVED</b> (or <b>SDL_EVENT_CAMERA_DEVICE_DENIED</b>) event, or poll <b>SDL_GetCameraPermissionState</b>() occasionally until it returns non-zero.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>camera</i></dt> 
<dd>opened camera device.</dd> 
<dt><i>timestampNS</i></dt> 
<dd>a pointer filled in with the frame's timestamp, or 0 on error. Can be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new frame of video on success, NULL if none is currently available.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ReleaseCameraFrame</b>(3)</p>
