---
title: "SDL_GetWindowProperties(3)"
name: "sdl_getwindowproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowproperties/"
description: "SDL_GetWindowProperties – Get the properties associated with a window."
---

<p>SDL_GetWindowProperties – Get the properties associated with a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_PropertiesID SDL_GetWindowProperties(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>The following read-only properties are provided by SDL:</p>
<p>• <b>SDL_PROP_WINDOW_SHAPE_POINTER</b>: the surface associated with a shaped window</p>
<p>• <b>SDL_PROP_WINDOW_HDR_ENABLED_BOOLEAN</b>: true if the window has HDR headroom above the SDR white point. This property can change dynamically when <b>SDL_EVENT_WINDOW_HDR_STATE_CHANGED</b> is sent.</p>
<p>• <b>SDL_PROP_WINDOW_SDR_WHITE_LEVEL_FLOAT</b>: the value of SDR white in the <b>SDL_COLORSPACE_SRGB_LINEAR</b> colorspace. On Windows this corresponds to the SDR white level in scRGB colorspace, and on Apple platforms this is always 1.0 for EDR content. This property can change dynamically when <b>SDL_EVENT_WINDOW_HDR_STATE_CHANGED</b> is sent.</p>
<p>• <b>SDL_PROP_WINDOW_HDR_HEADROOM_FLOAT</b>: the additional high dynamic range that can be displayed, in terms of the SDR white point. When HDR is not enabled, this will be 1.0. This property can change dynamically when <b>SDL_EVENT_WINDOW_HDR_STATE_CHANGED</b> is sent.</p>
<p>On Android:</p>
<p>• <b>SDL_PROP_WINDOW_ANDROID_WINDOW_POINTER</b>: the ANativeWindow associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_ANDROID_SURFACE_POINTER</b>: the EGLSurface associated with the window</p>
<p>On iOS:</p>
<p>• <b>SDL_PROP_WINDOW_UIKIT_WINDOW_POINTER</b>: the <b>(__unsafe_unretained)</b> UIWindow associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_UIKIT_METAL_VIEW_TAG_NUMBER</b>: the NSInteger tag associated with metal views on the window</p>
<p>• <b>SDL_PROP_WINDOW_UIKIT_OPENGL_FRAMEBUFFER_NUMBER</b>: the OpenGL view's framebuffer object. It must be bound when rendering to the screen using OpenGL.</p>
<p>• <b>SDL_PROP_WINDOW_UIKIT_OPENGL_RENDERBUFFER_NUMBER</b>: the OpenGL view's renderbuffer object. It must be bound when <b>SDL_GL_SwapWindow</b> is called.</p>
<p>• <b>SDL_PROP_WINDOW_UIKIT_OPENGL_RESOLVE_FRAMEBUFFER_NUMBER</b>: the OpenGL view's resolve framebuffer, when MSAA is used.</p>
<p>On KMS/DRM:</p>
<p>• <b>SDL_PROP_WINDOW_KMSDRM_DEVICE_INDEX_NUMBER</b>: the device index associated with the window (e.g. the X in /dev/dri/cardX)</p>
<p>• <b>SDL_PROP_WINDOW_KMSDRM_DRM_FD_NUMBER</b>: the DRM FD associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_KMSDRM_GBM_DEVICE_POINTER</b>: the GBM device associated with the window</p>
<p>On macOS:</p>
<p>• <b>SDL_PROP_WINDOW_COCOA_WINDOW_POINTER</b>: the <b>(__unsafe_unretained)</b> NSWindow associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_COCOA_METAL_VIEW_TAG_NUMBER</b>: the NSInteger tag associated with metal views on the window</p>
<p>On OpenVR:</p>
<p>• <b>SDL_PROP_WINDOW_OPENVR_OVERLAY_ID_NUMBER</b>: the OpenVR Overlay Handle ID for the associated overlay window.</p>
<p>On Vivante:</p>
<p>• <b>SDL_PROP_WINDOW_VIVANTE_DISPLAY_POINTER</b>: the EGLNativeDisplayType associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_VIVANTE_WINDOW_POINTER</b>: the EGLNativeWindowType associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_VIVANTE_SURFACE_POINTER</b>: the EGLSurface associated with the window</p>
<p>On Windows:</p>
<p>• <b>SDL_PROP_WINDOW_WIN32_HWND_POINTER</b>: the HWND associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_WIN32_HDC_POINTER</b>: the HDC associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_WIN32_INSTANCE_POINTER</b>: the HINSTANCE associated with the window</p>
<p>On Wayland:</p>
<p>Note: The <b>xdg_*</b> window objects do not internally persist across window show/hide calls. They will be null if the window is hidden and must be queried each time it is shown.</p>
<p>• <b>SDL_PROP_WINDOW_WAYLAND_DISPLAY_POINTER</b>: the wl_display associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_WAYLAND_SURFACE_POINTER</b>: the wl_surface associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_WAYLAND_VIEWPORT_POINTER</b>: the wp_viewport associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_WAYLAND_EGL_WINDOW_POINTER</b>: the wl_egl_window associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_WAYLAND_XDG_SURFACE_POINTER</b>: the xdg_surface associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_WAYLAND_XDG_TOPLEVEL_POINTER</b>: the xdg_toplevel role associated with the window</p>
<p>• <b></b>'<b>SDL_PROP_WINDOW_WAYLAND_XDG_TOPLEVEL_EXPORT_HANDLE_STRING</b>': the export handle associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_WAYLAND_XDG_POPUP_POINTER</b>: the xdg_popup role associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_WAYLAND_XDG_POSITIONER_POINTER</b>: the xdg_positioner associated with the window, in popup mode</p>
<p>On X11:</p>
<p>• <b>SDL_PROP_WINDOW_X11_DISPLAY_POINTER</b>: the X11 Display associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_X11_SCREEN_NUMBER</b>: the screen number associated with the window</p>
<p>• <b>SDL_PROP_WINDOW_X11_WINDOW_NUMBER</b>: the X11 Window associated with the window</p>
<p>On Emscripten:</p>
<p>• <b>SDL_PROP_WINDOW_EMSCRIPTEN_CANVAS_ID_STRING</b>: the id the canvas element will have</p>
<p>• <b>SDL_PROP_WINDOW_EMSCRIPTEN_KEYBOARD_ELEMENT_STRING</b>: the keyboard element that associates keyboard events to this window</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
