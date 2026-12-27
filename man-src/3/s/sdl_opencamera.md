---
title: "SDL_OpenCamera(3)"
name: "sdl_opencamera"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_opencamera/"
description: "SDL_OpenCamera – Open a video recording device (a \"camera\")."
---

<p>SDL_OpenCamera – Open a video recording device (a &quot;camera&quot;).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
SDL_Camera * SDL_OpenCamera(SDL_CameraID instance_id, const SDL_CameraSpec *spec);</code></pre><h2>DESCRIPTION</h2>
<p>You can open the device with any reasonable spec, and if the hardware can't directly support it, it will convert data seamlessly to the requested format. This might incur overhead, including scaling of image data.</p>
<p>If you would rather accept whatever format the device offers, you can pass a NULL spec here and it will choose one for you (and you can use <b>SDL_Surface</b>'s conversion/scaling functions directly if necessary).</p>
<p>You can call <b>SDL_GetCameraFormat</b>() to get the actual data format if passing a NULL spec here. You can see the exact specs a device can support without conversion with <b>SDL_GetCameraSupportedFormats</b>().</p>
<p>SDL will not attempt to emulate framerate; it will try to set the hardware to the rate closest to the requested speed, but it won't attempt to limit or duplicate frames artificially; call <b>SDL_GetCameraFormat</b>() to see the actual framerate of the opened the device, and check your timestamps if this is crucial to your app!</p>
<p>Note that the camera is not usable until the user approves its use! On some platforms, the operating system will prompt the user to permit access to the camera, and they can choose Yes or No at that point. Until they do, the camera will not be usable. The app should either wait for an <b>SDL_EVENT_CAMERA_DEVICE_APPROVED</b> (or <b>SDL_EVENT_CAMERA_DEVICE_DENIED</b>) event, or poll <b>SDL_GetCameraPermissionState</b>() occasionally until it returns non-zero. On platforms that don't require explicit user approval (and perhaps in places where the user previously permitted access), the approval event might come immediately, but it might come seconds, minutes, or hours later!</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the camera device instance ID.</dd> 
<dt><i>spec</i></dt> 
<dd>the desired format for data the device will provide. Can be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an <b>SDL_Camera</b> object or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetCameras</b>(3), <b>SDL_GetCameraFormat</b>(3)</p>
