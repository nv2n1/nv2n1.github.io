---
title: "SDL_HINT_VIDEO_SYNC_WINDOW_OPERATIONS(3)"
name: "sdl_hint_video_sync_window_operations"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_sync_window_operations/"
description: "SDL_HINT_VIDEO_SYNC_WINDOW_OPERATIONS – A variable controlling whether all window operations will block until complete."
---

<p>SDL_HINT_VIDEO_SYNC_WINDOW_OPERATIONS – A variable controlling whether all window operations will block until complete.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_SYNC_WINDOW_OPERATIONS "SDL_VIDEO_SYNC_WINDOW_OPERATIONS"</code></pre><h2>DESCRIPTION</h2>
<p>Window systems that run asynchronously may not have the results of window operations that resize or move the window applied immediately upon the return of the requesting function. Setting this hint will cause such operations to block after every call until the pending operation has completed. Setting this to '1' is the equivalent of calling <b>SDL_SyncWindow</b>() after every function call.</p>
<p>Be aware that amount of time spent blocking while waiting for window operations to complete can be quite lengthy, as animations may have to complete, which can take upwards of multiple seconds in some cases.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Window operations are non-blocking. (default)</p>
<p>• &quot;1&quot;: Window operations will block until completed.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
