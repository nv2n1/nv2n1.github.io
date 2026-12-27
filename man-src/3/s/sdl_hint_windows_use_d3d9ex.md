---
title: "SDL_HINT_WINDOWS_USE_D3D9EX(3)"
name: "sdl_hint_windows_use_d3d9ex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_windows_use_d3d9ex/"
description: "SDL_HINT_WINDOWS_USE_D3D9EX – A variable controlling whether SDL uses the D3D9Ex API introduced in Windows Vista, instead of normal D3D9."
---

<p>SDL_HINT_WINDOWS_USE_D3D9EX – A variable controlling whether SDL uses the D3D9Ex API introduced in Windows Vista, instead of normal D3D9.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WINDOWS_USE_D3D9EX "SDL_WINDOWS_USE_D3D9EX"</code></pre><h2>DESCRIPTION</h2>
<p>Direct3D 9Ex contains changes to state management that can eliminate device loss errors during scenarios like Alt+Tab or UAC prompts. D3D9Ex may require some changes to your application to cope with the new behavior, so this is disabled by default.</p>
<p>For more information on Direct3D 9Ex, see:</p>
<p>• https://docs.microsoft.com/en-us/windows/win32/direct3darticles/graphics-apis-in-windows-vista#direct3d-9ex</p>
<p>• https://docs.microsoft.com/en-us/windows/win32/direct3darticles/direct3d-9ex-improvements</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Use the original Direct3D 9 API. (default)</p>
<p>• &quot;1&quot;: Use the Direct3D 9Ex API on Vista and later (and fall back if D3D9Ex is unavailable)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
