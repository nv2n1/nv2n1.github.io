---
title: "SDL_CreateWindow(3)"
name: "sdl_createwindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createwindow/"
description: "SDL_CreateWindow – Create a window with the specified dimensions and flags."
---

<p>SDL_CreateWindow – Create a window with the specified dimensions and flags.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_Window * SDL_CreateWindow(const char *title, int w, int h, SDL_WindowFlags flags);</code></pre><h2>DESCRIPTION</h2>
<p>The window size is a request and may be different than expected based on the desktop layout and window manager policies. Your application should be prepared to handle a window of any size.</p>
<p><b>flags</b> may be any of the following OR'd together:</p>
<p>• <b>SDL_WINDOW_FULLSCREEN</b>: fullscreen window at desktop resolution</p>
<p>• <b>SDL_WINDOW_OPENGL</b>: window usable with an OpenGL context</p>
<p>• <b>SDL_WINDOW_HIDDEN</b>: window is not visible</p>
<p>• <b>SDL_WINDOW_BORDERLESS</b>: no window decoration</p>
<p>• <b>SDL_WINDOW_RESIZABLE</b>: window can be resized</p>
<p>• <b>SDL_WINDOW_MINIMIZED</b>: window is minimized</p>
<p>• <b>SDL_WINDOW_MAXIMIZED</b>: window is maximized</p>
<p>• <b>SDL_WINDOW_MOUSE_GRABBED</b>: window has grabbed mouse focus</p>
<p>• <b>SDL_WINDOW_INPUT_FOCUS</b>: window has input focus</p>
<p>• <b>SDL_WINDOW_MOUSE_FOCUS</b>: window has mouse focus</p>
<p>• <b>SDL_WINDOW_EXTERNAL</b>: window not created by SDL</p>
<p>• <b>SDL_WINDOW_MODAL</b>: window is modal</p>
<p>• <b>SDL_WINDOW_HIGH_PIXEL_DENSITY</b>: window uses high pixel density back buffer if possible</p>
<p>• <b>SDL_WINDOW_MOUSE_CAPTURE</b>: window has mouse captured (unrelated to MOUSE_GRABBED)</p>
<p>• <b>SDL_WINDOW_ALWAYS_ON_TOP</b>: window should always be above others</p>
<p>• <b>SDL_WINDOW_UTILITY</b>: window should be treated as a utility window, not showing in the task bar and window list</p>
<p>• <b>SDL_WINDOW_TOOLTIP</b>: window should be treated as a tooltip and does not get mouse or keyboard focus, requires a parent window</p>
<p>• <b>SDL_WINDOW_POPUP_MENU</b>: window should be treated as a popup menu, requires a parent window</p>
<p>• <b>SDL_WINDOW_KEYBOARD_GRABBED</b>: window has grabbed keyboard input</p>
<p>• <b>SDL_WINDOW_VULKAN</b>: window usable with a Vulkan instance</p>
<p>• <b>SDL_WINDOW_METAL</b>: window usable with a Metal instance</p>
<p>• <b>SDL_WINDOW_TRANSPARENT</b>: window with transparent buffer</p>
<p>• <b>SDL_WINDOW_NOT_FOCUSABLE</b>: window should not be focusable</p>
<p>The <b>SDL_Window</b> will be shown if <b>SDL_WINDOW_HIDDEN</b> is not set. If hidden at creation time, <b>SDL_ShowWindow</b>() can be used to show it later.</p>
<p>On Apple's macOS, you <b>must</b> set the NSHighResolutionCapable Info.plist property to YES, otherwise you will not receive a High-DPI OpenGL canvas.</p>
<p>The window pixel size may differ from its window coordinate size if the window is on a high pixel density display. Use <b>SDL_GetWindowSize</b>() to query the client area's size in window coordinates, and <b>SDL_GetWindowSizeInPixels</b>() or <b>SDL_GetRenderOutputSize</b>() to query the drawable size in pixels. Note that the drawable size can vary after the window is created and should be queried again if you get an <b>SDL_EVENT_WINDOW_PIXEL_SIZE_CHANGED</b> event.</p>
<p>If the window is created with any of the <b>SDL_WINDOW_OPENGL</b> or <b>SDL_WINDOW_VULKAN</b> flags, then the corresponding LoadLibrary function <b></b>(<b>SDL_GL_LoadLibrary</b> or <b>SDL_Vulkan_LoadLibrary</b>) is called and the corresponding UnloadLibrary function is called by <b>SDL_DestroyWindow</b>().</p>
<p>If <b>SDL_WINDOW_VULKAN</b> is specified and there isn't a working Vulkan driver, <b>SDL_CreateWindow</b>() will fail, because <b>SDL_Vulkan_LoadLibrary</b>() will fail.</p>
<p>If <b>SDL_WINDOW_METAL</b> is specified on an OS that does not support Metal, <b>SDL_CreateWindow</b>() will fail.</p>
<p>If you intend to use this window with an <b>SDL_Renderer</b>, you should use <b>SDL_CreateWindowAndRenderer</b>() instead of this function, to avoid window flicker.</p>
<p>On non-Apple devices, SDL requires you to either not link to the Vulkan loader or link to a dynamic library version. This limitation may be removed in a future version of SDL.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>title</i></dt> 
<dd>the title of the window, in UTF-8 encoding.</dd> 
<dt><i>w</i></dt> 
<dd>the width of the window.</dd> 
<dt><i>h</i></dt> 
<dd>the height of the window.</dd> 
<dt><i>flags</i></dt> 
<dd>0, or one or more <b>SDL_WindowFlags</b> OR'd together.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the window that was created or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateWindowAndRenderer</b>(3), <b>SDL_CreatePopupWindow</b>(3), <b>SDL_CreateWindowWithProperties</b>(3), <b>SDL_DestroyWindow</b>(3)</p>
