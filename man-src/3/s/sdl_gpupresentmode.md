---
title: "SDL_GPUPresentMode(3)"
name: "sdl_gpupresentmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpupresentmode/"
description: "SDL_GPUPresentMode – Specifies the timing that will be used to present swapchain textures to the OS."
---

<p>SDL_GPUPresentMode – Specifies the timing that will be used to present swapchain textures to the OS.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUPresentMode
{
    SDL_GPU_PRESENTMODE_VSYNC,
    SDL_GPU_PRESENTMODE_IMMEDIATE,
    SDL_GPU_PRESENTMODE_MAILBOX
} SDL_GPUPresentMode;</code></pre><h2>DESCRIPTION</h2>
<p>VSYNC mode will always be supported. IMMEDIATE and MAILBOX modes may not be supported on certain systems.</p>
<p>It is recommended to query <b>SDL_WindowSupportsGPUPresentMode</b> after claiming the window if you wish to change the present mode to IMMEDIATE or MAILBOX.</p>
<p>• VSYNC: Waits for vblank before presenting. No tearing is possible. If there is a pending image to present, the new image is enqueued for presentation. Disallows tearing at the cost of visual latency.</p>
<p>• IMMEDIATE: Immediately presents. Lowest latency option, but tearing may occur.</p>
<p>• MAILBOX: Waits for vblank before presenting. No tearing is possible. If there is a pending image to present, the pending image is replaced by the new image. Similar to VSYNC, but with reduced visual latency.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetGPUSwapchainParameters</b>(3), <b>SDL_WindowSupportsGPUPresentMode</b>(3), <b>SDL_WaitAndAcquireGPUSwapchainTexture</b>(3)</p>
