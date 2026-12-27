---
title: "SDL_INIT_INTERFACE(3)"
name: "sdl_init_interface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_init_interface/"
description: "SDL_INIT_INTERFACE – A macro to initialize an SDL interface."
---

<p>SDL_INIT_INTERFACE – A macro to initialize an SDL interface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_INIT_INTERFACE(iface)               \
    do {                                        \
        SDL_zerop(iface);                       \
        (iface)-&gt;version = sizeof(*(iface));    \
    } while (0)</code></pre><h2>DESCRIPTION</h2>
<p>This macro will initialize an SDL interface structure and should be called before you fill out the fields with your implementation.</p>
<p>You can use it like this:</p>

<dl> 
 
<dd> <pre>SDL_IOStreamInterface iface;
SDL_INIT_INTERFACE(&amp;iface);
// Fill in the interface function pointers with your implementation
iface.seek = ...
stream = SDL_OpenIO(&amp;iface, NULL);
    </pre> </dd>
</dl>
<p>If you are using designated initializers, you can use the size of the interface as the version, e.g.</p>

<dl> 
 
<dd> <pre>SDL_IOStreamInterface iface = {
    .version = sizeof(iface),
    .seek = ...
};
stream = SDL_OpenIO(&amp;iface, NULL);
    </pre> </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_IOStreamInterface</b>(3type), <b>SDL_StorageInterface</b>(3type), <b>SDL_VirtualJoystickDesc</b>(3type)</p>
