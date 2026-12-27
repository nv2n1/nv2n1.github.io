---
title: "SDL_HINT_VIDEO_WIN_D3DCOMPILER(3)"
name: "sdl_hint_video_win_d3dcompiler"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_win_d3dcompiler/"
description: "SDL_HINT_VIDEO_WIN_D3DCOMPILER – A variable specifying which shader compiler to preload when using the Chrome ANGLE binaries."
---

<p>SDL_HINT_VIDEO_WIN_D3DCOMPILER – A variable specifying which shader compiler to preload when using the Chrome ANGLE binaries.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_WIN_D3DCOMPILER "SDL_VIDEO_WIN_D3DCOMPILER"</code></pre><h2>DESCRIPTION</h2>
<p>SDL has EGL and OpenGL ES2 support on Windows via the ANGLE project. It can use two different sets of binaries, those compiled by the user from source or those provided by the Chrome browser. In the later case, these binaries require that SDL loads a DLL providing the shader compiler.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;d3dcompiler_46.dll&quot; - best for Vista or later. (default)</p>
<p>• &quot;d3dcompiler_43.dll&quot; - for XP support.</p>
<p>• &quot;none&quot; - do not load any library, useful if you compiled ANGLE from source and included the compiler in your binaries.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
