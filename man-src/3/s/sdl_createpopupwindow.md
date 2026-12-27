---
title: "SDL_CreatePopupWindow(3)"
name: "sdl_createpopupwindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createpopupwindow/"
description: "SDL_CreatePopupWindow – Create a child popup window of the specified parent window."
---

<p>SDL_CreatePopupWindow – Create a child popup window of the specified parent window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_Window * SDL_CreatePopupWindow(SDL_Window *parent, int offset_x, int offset_y, int w, int h, SDL_WindowFlags flags);</code></pre><h2>DESCRIPTION</h2>
<p>The window size is a request and may be different than expected based on the desktop layout and window manager policies. Your application should be prepared to handle a window of any size.</p>
<p>The flags parameter <b>must</b> contain at least one of the following:</p>
<p>• <b>SDL_WINDOW_TOOLTIP</b>: The popup window is a tooltip and will not pass any input events.</p>
<p>• <b>SDL_WINDOW_POPUP_MENU</b>: The popup window is a popup menu. The topmost popup menu will implicitly gain the keyboard focus.</p>
<p>The following flags are not relevant to popup window creation and will be ignored:</p>
<p>• <b>SDL_WINDOW_MINIMIZED</b></p>
<p>• <b>SDL_WINDOW_MAXIMIZED</b></p>
<p>• <b>SDL_WINDOW_FULLSCREEN</b></p>
<p>• <b>SDL_WINDOW_BORDERLESS</b></p>
<p>The following flags are incompatible with popup window creation and will cause it to fail:</p>
<p>• <b>SDL_WINDOW_UTILITY</b></p>
<p>• <b>SDL_WINDOW_MODAL</b></p>
<p>The parent parameter <b>must</b> be non-null and a valid window. The parent of a popup window can be either a regular, toplevel window, or another popup window.</p>
<p>Popup windows cannot be minimized, maximized, made fullscreen, raised, flash, be made a modal window, be the parent of a toplevel window, or grab the mouse and/or keyboard. Attempts to do so will fail.</p>
<p>Popup windows implicitly do not have a border/decorations and do not appear on the taskbar/dock or in lists of windows such as alt-tab menus.</p>
<p>By default, popup window positions will automatically be constrained to keep the entire window within display bounds. This can be overridden with the <b>SDL_PROP_WINDOW_CREATE_CONSTRAIN_POPUP_BOOLEAN</b> property.</p>
<p>By default, popup menus will automatically grab keyboard focus from the parent when shown. This behavior can be overridden by setting the <b>SDL_WINDOW_NOT_FOCUSABLE</b> flag, setting the <b>SDL_PROP_WINDOW_CREATE_FOCUSABLE_BOOLEAN</b> property to false, or toggling it after creation via the <b>SDL_SetWindowFocusable()</b> function.</p>
<p>If a parent window is hidden or destroyed, any child popup windows will be recursively hidden or destroyed as well. Child popup windows not explicitly hidden will be restored when the parent is shown.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>parent</i></dt> 
<dd>the parent of the window, must not be NULL.</dd> 
<dt><i>offset_x</i></dt> 
<dd>the x position of the popup window relative to the origin of the parent.</dd> 
<dt><i>offset_y</i></dt> 
<dd>the y position of the popup window relative to the origin of the parent window.</dd> 
<dt><i>w</i></dt> 
<dd>the width of the window.</dd> 
<dt><i>h</i></dt> 
<dd>the height of the window.</dd> 
<dt><i>flags</i></dt> 
<dd> <p><b>SDL_WINDOW_TOOLTIP</b> or <b>SDL_WINDOW_POPUP_MENU</b>, and zero or more additional <b>SDL_WindowFlags</b> OR'd together.</p> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the window that was created or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateWindow</b>(3), <b>SDL_CreateWindowWithProperties</b>(3), <b>SDL_DestroyWindow</b>(3), <b>SDL_GetWindowParent</b>(3)</p>
