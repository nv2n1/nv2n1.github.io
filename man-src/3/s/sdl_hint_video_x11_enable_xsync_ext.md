---
title: "SDL_HINT_VIDEO_X11_ENABLE_XSYNC_EXT(3)"
name: "sdl_hint_video_x11_enable_xsync_ext"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_x11_enable_xsync_ext/"
description: "SDL_HINT_VIDEO_X11_ENABLE_XSYNC_EXT – A variable controlling whether the X Synchronization Extension is enabled."
---

<p>SDL_HINT_VIDEO_X11_ENABLE_XSYNC_EXT – A variable controlling whether the X Synchronization Extension is enabled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_X11_ENABLE_XSYNC_EXT "SDL_VIDEO_X11_ENABLE_XSYNC_EXT"</code></pre><h2>DESCRIPTION</h2>
<p>If set, this can result in smoother window resizing when rendering using OpenGL, however, there are some conditions:</p>
<p>• It is only activated on windows created with the <b>SDL_WINDOW_OPENGL</b> flag (windows using an SDL OpenGL renderer have this automatically set).</p>
<p>• When activated, presentation must be done with <b>SDL_GL_SwapWindow()</b></p>
<p><b></b>(<b>SDL_RenderPresent()</b> calls this internally for OpenGL renderers as well).</p>
<p>Enabling this and presenting via an external mechanism will result in sync requests not being acked, and hangs and other odd window behavior may result.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: The X Synchronization Extension is disabled. (default)</p>
<p>• &quot;1&quot;: The X Synchronization Extension is enabled.</p>
<p>This hint should be set before creating a window.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.10.</p>
