---
title: "SDL_CreateWindowWithProperties(3)"
name: "sdl_createwindowwithproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createwindowwithproperties/"
description: "SDL_CreateWindowWithProperties – Create a window with the specified properties."
---

<p>SDL_CreateWindowWithProperties – Create a window with the specified properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_Window * SDL_CreateWindowWithProperties(SDL_PropertiesID props);</code></pre><h2>DESCRIPTION</h2>
<p>The window size is a request and may be different than expected based on the desktop layout and window manager policies. Your application should be prepared to handle a window of any size.</p>
<p>These are the supported properties:</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_ALWAYS_ON_TOP_BOOLEAN</b>: true if the window should be always on top</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_BORDERLESS_BOOLEAN</b>: true if the window has no window decoration</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_CONSTRAIN_POPUP_BOOLEAN</b>: true if the &quot;tooltip&quot; and &quot;menu&quot; window types should be automatically constrained to be entirely within display bounds (default), false if no constraints on the position are desired.</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_EXTERNAL_GRAPHICS_CONTEXT_BOOLEAN</b>: true if the window will be used with an externally managed graphics context.</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_FOCUSABLE_BOOLEAN</b>: true if the window should accept keyboard input (defaults true)</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_FULLSCREEN_BOOLEAN</b>: true if the window should start in fullscreen mode at desktop resolution</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_HEIGHT_NUMBER</b>: the height of the window</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_HIDDEN_BOOLEAN</b>: true if the window should start hidden</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_HIGH_PIXEL_DENSITY_BOOLEAN</b>: true if the window uses a high pixel density buffer if possible</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_MAXIMIZED_BOOLEAN</b>: true if the window should start maximized</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_MENU_BOOLEAN</b>: true if the window is a popup menu</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_METAL_BOOLEAN</b>: true if the window will be used with Metal rendering</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_MINIMIZED_BOOLEAN</b>: true if the window should start minimized</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_MODAL_BOOLEAN</b>: true if the window is modal to its parent</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_MOUSE_GRABBED_BOOLEAN</b>: true if the window starts with grabbed mouse focus</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_OPENGL_BOOLEAN</b>: true if the window will be used with OpenGL rendering</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_PARENT_POINTER</b>: an <b>SDL_Window</b> that will be the parent of this window, required for windows with the &quot;tooltip&quot;, &quot;menu&quot;, and &quot;modal&quot; properties</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_RESIZABLE_BOOLEAN</b>: true if the window should be resizable</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_TITLE_STRING</b>: the title of the window, in UTF-8 encoding</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_TRANSPARENT_BOOLEAN</b>: true if the window show transparent in the areas with alpha of 0</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_TOOLTIP_BOOLEAN</b>: true if the window is a tooltip</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_UTILITY_BOOLEAN</b>: true if the window is a utility window, not showing in the task bar and window list</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_VULKAN_BOOLEAN</b>: true if the window will be used with Vulkan rendering</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_WIDTH_NUMBER</b>: the width of the window</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_X_NUMBER</b>: the x position of the window, or <b>SDL_WINDOWPOS_CENTERED</b>, defaults to <b>SDL_WINDOWPOS_UNDEFINED</b>. This is relative to the parent for windows with the &quot;tooltip&quot; or &quot;menu&quot; property set.</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_Y_NUMBER</b>: the y position of the window, or <b>SDL_WINDOWPOS_CENTERED</b>, defaults to <b>SDL_WINDOWPOS_UNDEFINED</b>. This is relative to the parent for windows with the &quot;tooltip&quot; or &quot;menu&quot; property set.</p>
<p>These are additional supported properties on macOS:</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_COCOA_WINDOW_POINTER</b>: the <b>(__unsafe_unretained)</b> NSWindow associated with the window, if you want to wrap an existing window.</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_COCOA_VIEW_POINTER</b>: the <b>(__unsafe_unretained)</b> NSView associated with the window, defaults to <b>[window contentView]</b></p>
<p>These are additional supported properties on iOS, tvOS, and visionOS:</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_WINDOWSCENE_POINTER</b>: the <b>(__unsafe_unretained)</b> UIWindowScene associated with the window, defaults to the active window scene.</p>
<p>These are additional supported properties on Wayland:</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_WAYLAND_SURFACE_ROLE_CUSTOM_BOOLEAN</b> - true if the application wants to use the Wayland surface for a custom role and does not want it attached to an XDG toplevel window. See [README-wayland](README-wayland) for more information on using custom surfaces.</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_WAYLAND_CREATE_EGL_WINDOW_BOOLEAN</b> - true if the application wants an associated <b>wl_egl_window</b> object to be created and attached to the window, even if the window does not have the OpenGL property or <b>SDL_WINDOW_OPENGL</b> flag set.</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_WAYLAND_WL_SURFACE_POINTER</b> - the wl_surface associated with the window, if you want to wrap an existing window. See [README-wayland](README-wayland) for more information.</p>
<p>These are additional supported properties on Windows:</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_WIN32_HWND_POINTER</b>: the HWND associated with the window, if you want to wrap an existing window.</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_WIN32_PIXEL_FORMAT_HWND_POINTER</b>: optional, another window to share pixel format with, useful for OpenGL windows</p>
<p>These are additional supported properties with X11:</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_X11_WINDOW_NUMBER</b>: the X11 Window associated with the window, if you want to wrap an existing window.</p>
<p>The window is implicitly shown if the &quot;hidden&quot; property is not set.</p>
<p>These are additional supported properties with Emscripten:</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_EMSCRIPTEN_CANVAS_ID_STRING</b>: the id given to the canvas element. This should start with a '#' sign</p>
<p>• <b>SDL_PROP_WINDOW_CREATE_EMSCRIPTEN_KEYBOARD_ELEMENT_STRING</b>: override the binding element for keyboard inputs for this canvas. The variable can be one of:</p>
<p>• &quot;#window&quot;: the javascript window object (default)</p>
<p>• &quot;#document&quot;: the javascript document object</p>
<p>• &quot;#screen&quot;: the javascript window.screen object</p>
<p>• &quot;#canvas&quot;: the WebGL canvas element</p>
<p>• &quot;#none&quot;: Don't bind anything at all</p>
<p>• any other string without a leading # sign applies to the element on the page with that ID. Windows with the &quot;tooltip&quot; and &quot;menu&quot; properties are popup windows and have the behaviors and guidelines outlined in <b>SDL_CreatePopupWindow</b>().</p>
<p>If this window is being created to be used with an <b>SDL_Renderer</b>, you should not add a graphics API specific property <b></b>(<b>SDL_PROP_WINDOW_CREATE_OPENGL_BOOLEAN</b>, etc), as SDL will handle that internally when it chooses a renderer. However, SDL might need to recreate your window at that point, which may cause the window to appear briefly, and then flicker as it is recreated. The correct approach to this is to create the window with the <b>SDL_PROP_WINDOW_CREATE_HIDDEN_BOOLEAN</b> property set to true, then create the renderer, then show the window with <b>SDL_ShowWindow</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the window that was created or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateProperties</b>(3), <b>SDL_CreateWindow</b>(3), <b>SDL_DestroyWindow</b>(3)</p>
