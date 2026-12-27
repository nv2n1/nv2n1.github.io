---
title: "SDL_GDKSuspendComplete(3)"
name: "sdl_gdksuspendcomplete"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gdksuspendcomplete/"
description: "SDL_GDKSuspendComplete – Callback from the application to let the suspend continue."
---

<p>SDL_GDKSuspendComplete – Callback from the application to let the suspend continue.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
void SDL_GDKSuspendComplete(void);</code></pre><h2>DESCRIPTION</h2>
<p>This should be called from an event watch in response to an <b>SDL_EVENT_DID_ENTER_BACKGROUND</b> event.</p>
<p>When using <b>SDL_Render</b>, your event watch should be added _after_ creating the <b>SDL_Renderer</b>; this allows the timing of the D3D12 command queue suspension to execute in the correct order.</p>
<p>When using <b>SDL_GPU</b>, this should be called after calling <b>SDL_GDKSuspendGPU</b>.</p>
<p>If you're writing your own D3D12 renderer, this should be called after calling <b>ID3D12CommandQueue::SuspendX</b>.</p>
<p>This function is only needed for Xbox GDK support; all other platforms will do nothing and set an &quot;unsupported&quot; error message.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddEventWatch</b>(3)</p>
