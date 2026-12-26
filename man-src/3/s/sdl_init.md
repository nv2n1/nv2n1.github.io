---
title: "sdl_init(3)"
name: "sdl_init"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_init/"
description: "SDL_Init – Initialize the SDL library."
---

<p>SDL_Init – Initialize the SDL library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
bool SDL_Init(SDL_InitFlags flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>SDL_Init</b>() simply forwards to calling <b>SDL_InitSubSystem</b>(). Therefore, the two may be used interchangeably. Though for readability of your code <b>SDL_InitSubSystem</b>() might be preferred.</p>
<p>The file I/O (for example: <b>SDL_IOFromFile</b>) and threading <b></b>(<b>SDL_CreateThread</b>) subsystems are initialized by default. Message boxes <b></b>(<b>SDL_ShowSimpleMessageBox</b>) also attempt to work without initializing the video subsystem, in hopes of being useful in showing an error dialog when <b>SDL_Init</b> fails. You must specifically initialize other subsystems if you use them in your application.</p>
<p>Logging (such as <b>SDL_Log</b>) works without initialization, too.</p>
<p><b>flags</b> may be any of the following OR'd together:</p>
<p>• <b>SDL_INIT_AUDIO</b>: audio subsystem; automatically initializes the events subsystem</p>
<p>• <b>SDL_INIT_VIDEO</b>: video subsystem; automatically initializes the events subsystem, should be initialized on the main thread.</p>
<p>• <b>SDL_INIT_JOYSTICK</b>: joystick subsystem; automatically initializes the events subsystem</p>
<p>• <b>SDL_INIT_HAPTIC</b>: haptic (force feedback) subsystem</p>
<p>• <b>SDL_INIT_GAMEPAD</b>: gamepad subsystem; automatically initializes the joystick subsystem</p>
<p>• <b>SDL_INIT_EVENTS</b>: events subsystem</p>
<p>• <b>SDL_INIT_SENSOR</b>: sensor subsystem; automatically initializes the events subsystem</p>
<p>• <b>SDL_INIT_CAMERA</b>: camera subsystem; automatically initializes the events subsystem</p>
<p>Subsystem initialization is ref-counted, you must call <b>SDL_QuitSubSystem</b>() for each <b>SDL_InitSubSystem</b>() to correctly shutdown a subsystem manually (or call <b>SDL_Quit</b>() to force shutdown). If a subsystem is already loaded then this call will increase the ref-count and return.</p>
<p>Consider reporting some basic metadata about your application before calling <b>SDL_Init</b>, using either <b>SDL_SetAppMetadata</b>() or <b>SDL_SetAppMetadataProperty</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>flags</i></dt> 
<dd>subsystem initialization flags.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAppMetadata</b>(3), <b>SDL_SetAppMetadataProperty</b>(3), <b><a href="/docs/linux/man/3-sdl_initsubsystem/">SDL_InitSubSystem</a></b>(3), <b><a href="/docs/linux/man/3-sdl_quit/">SDL_Quit</a></b>(3), <b>SDL_SetMainReady</b>(3), <b><a href="/docs/linux/man/3-sdl_wasinit/">SDL_WasInit</a></b>(3)</p>
