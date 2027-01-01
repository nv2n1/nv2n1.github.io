---
title: "caca_create_display_with_driver(3)"
name: "caca_create_display_with_driver"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_create_display_with_driver/"
description: "caca_display – libcaca display functions"
---

<p>caca_display – libcaca display functions</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>libcaca event handling</p><h3>Functions</h3><pre><code>__extern caca_display_t * caca_create_display (caca_canvas_t *)
Attach a caca graphical context to a caca canvas. __extern caca_display_t * caca_create_display_with_driver (caca_canvas_t *, char const *)
Attach a specific caca graphical context to a caca canvas. __extern char const *const * caca_get_display_driver_list (void)
Get available display drivers. __extern char const * caca_get_display_driver (caca_display_t *)
Return a caca graphical context's current output driver. __extern int caca_set_display_driver (caca_display_t *, char const *)
Set the output driver. __extern int caca_free_display (caca_display_t *)
Detach a caca graphical context from a caca backend context. __extern caca_canvas_t * caca_get_canvas (caca_display_t *)
Get the canvas attached to a caca graphical context. __extern int caca_refresh_display (caca_display_t *)
Flush pending changes and redraw the screen. __extern int caca_set_display_time (caca_display_t *, int)
Set the refresh delay. __extern int caca_get_display_time (caca_display_t const *)
Get the display's average rendering time. __extern int caca_get_display_width (caca_display_t const *)
Get the display width. __extern int caca_get_display_height (caca_display_t const *)
Get the display height. __extern int caca_set_display_title (caca_display_t *, char const *)
Set the display title. __extern int caca_set_mouse (caca_display_t *, int)
Show or hide the mouse pointer. __extern int caca_set_cursor (caca_display_t *, int)
Show or hide the cursor.</code></pre><h2>Detailed Description</h2>
<p>These functions provide the basic <i>libcaca</i> routines for display initialisation, system information retrieval and configuration.</p> <h2>Function Documentation</h2> <h3>__extern <b>caca_display_t</b> * caca_create_display (<b>caca_canvas_t</b> * cv)</h3>
<p>Create a graphical context using device-dependent features (ncurses for terminals, an X11 window, a DOS command window...) that attaches to a libcaca canvas. Everything that gets drawn in the libcaca canvas can then be displayed by the libcaca driver.</p>

<p>If no caca canvas is provided, a new one is created. Its handle can be retrieved using <b>caca_get_canvas()</b> and it is automatically destroyed when <b>caca_free_display()</b> is called.</p>

<p>Note that in order to achieve maximum Unicode compatibility, the driver initialisation code may temporarily change the program’s global LC_CTYPE locale using setlocale(). It is advised not to call LC_CTYPE-dependent functions from other threads during the call to <b>caca_create_display()</b>. The locale settings are restored when the function returns.</p>

<p>See also <b>caca_create_display_with_driver()</b>.</p>

<p>If an error occurs, NULL is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>ENOMEM Not enough memory.</li> <li>ENODEV Graphical device could not be initialised.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>cv</i> The caca canvas or NULL to create a canvas automatically.</p>
<p><b>Returns</b></p>
<p>The caca graphical context or NULL if an error occurred.</p>
<p>References <b>caca_create_display_with_driver()</b>.</p> <h3>__extern <b>caca_display_t</b> * caca_create_display_with_driver (<b>caca_canvas_t</b> * cv, char const * driver)</h3>
<p>Create a graphical context using device-dependent features (ncurses for terminals, an X11 window, a DOS command window...) that attaches to a libcaca canvas. Everything that gets drawn in the libcaca canvas can then be displayed by the libcaca driver.</p>

<p>If no caca canvas is provided, a new one is created. Its handle can be retrieved using <b>caca_get_canvas()</b> and it is automatically destroyed when <b>caca_free_display()</b> is called.</p>

<p>If no driver name is provided, <i>libcaca</i> will try to autodetect the best output driver it can.</p>

<p>See also <b>caca_create_display()</b>.</p>

<p>If an error occurs, NULL is returned and <b>errno</b> is set accordingly:</p>
<ul> <li>ENOMEM Not enough memory.</li> <li>ENODEV Graphical device could not be initialised.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>cv</i> The caca canvas or NULL to create a canvas automatically.
<br/>
<i>driver</i> A string describing the desired output driver or NULL to choose the best driver automatically.</p>
<p><b>Returns</b></p>
<p>The caca graphical context or NULL if an error occurred.</p>
<p>References <b>caca_create_canvas()</b>, <b>caca_free_canvas()</b>, <b>caca_manage_canvas()</b>, and <b>caca_unmanage_canvas()</b>.</p>
<p>Referenced by <b>caca_create_display()</b>.</p> <h3>__extern char const *const * caca_get_display_driver_list (void )</h3>
<p>Return a list of available display drivers. The list is a NULL-terminated array of strings, interleaving a string containing the internal value for the display driver, and a string containing the natural language description for that driver.</p>

<p>This function never fails.</p>

<p><b>Returns</b></p>
<p>An array of strings.</p> <h3>__extern char const * caca_get_display_driver (<b>caca_display_t</b> * dp)</h3>
<p>Return the given display's current output driver.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>dp</i> The caca display.</p>
<p><b>Returns</b></p>
<p>A static string.</p> <h3>__extern int caca_set_display_driver (<b>caca_display_t</b> * dp, char const * driver)</h3>
<p>Dynamically change the given display's output driver.</p>

<p>FIXME: decide what to do in case of failure</p>

<p><b>Parameters</b></p>
<p><i>dp</i> The caca display.
<br/>
<i>driver</i> A string describing the desired output driver or NULL to choose the best driver automatically.</p>
<p><b>Returns</b></p>
<p>0 in case of success, -1 if an error occurred.</p> <h3>__extern int caca_free_display (<b>caca_display_t</b> * dp)</h3>
<p>Detach a graphical context from its caca backend and destroy it. The libcaca canvas continues to exist and other graphical contexts can be attached to it afterwards.</p>

<p>If the caca canvas was automatically created by <b>caca_create_display()</b>, it is automatically destroyed and any handle to it becomes invalid.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>dp</i> The libcaca graphical context.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>References <b>caca_free_canvas()</b>, and <b>caca_unmanage_canvas()</b>.</p> <h3>__extern <b>caca_canvas_t</b> * caca_get_canvas (<b>caca_display_t</b> * dp)</h3>
<p>Return a handle on the <i></i><b>caca_canvas_t</b><i></i><b> object that was either attached or created by </b><b>caca_create_display()</b><b>.</b></p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>dp</i> The libcaca graphical context.</p>
<p><b>Returns</b></p>
<p>The libcaca canvas.</p> <h3>__extern int caca_refresh_display (<b>caca_display_t</b> * dp)</h3>
<p>Flush all graphical operations and print them to the display device. Nothing will show on the screen until this function is called.</p>

<p>If <b>caca_set_display_time()</b> was called with a non-zero value, <b>caca_refresh_display()</b> will use that value to achieve constant framerate: if two consecutive calls to <b>caca_refresh_display()</b> are within a time range shorter than the value set with <b>caca_set_display_time()</b>, the second call will be delayed before performing the screen refresh.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>dp</i> The libcaca display context.</p>
<p><b>Returns</b></p>
<p>This function always returns 0.</p>
<p>References <b>caca_clear_dirty_rect_list()</b>.</p> <h3>__extern int caca_set_display_time (<b>caca_display_t</b> * dp, int usec)</h3>
<p>Set the refresh delay in microseconds. The refresh delay is used by <b>caca_refresh_display()</b> to achieve constant framerate. See the <b>caca_refresh_display()</b> documentation for more details.</p>

<p>If the argument is zero, constant framerate is disabled. This is the default behaviour.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>EINVAL Refresh delay value is invalid.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>dp</i> The libcaca display context.
<br/>
<i>usec</i> The refresh delay in microseconds.</p>
<p><b>Returns</b></p>
<p>0 upon success, -1 if an error occurred.</p> <h3>__extern int caca_get_display_time (<b>caca_display_t</b> const * dp)</h3>
<p>Get the average rendering time, which is the average measured time between two <b>caca_refresh_display()</b> calls, in microseconds. If constant framerate was activated by calling <b>caca_set_display_time()</b>, the average rendering time will be close to the requested delay even if the real rendering time was shorter.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>dp</i> The libcaca display context.</p>
<p><b>Returns</b></p>
<p>The render time in microseconds.</p> <h3>__extern int caca_get_display_width (<b>caca_display_t</b> const * dp)</h3>
<p>If libcaca runs in a window, get the usable window width. This value can be used for aspect ratio calculation. If libcaca does not run in a window or if there is no way to know the font size, most drivers will assume a 6x10 font is being used. Note that the units are not necessarily pixels.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>dp</i> The libcaca display context.</p>
<p><b>Returns</b></p>
<p>The display width.</p> <h3>__extern int caca_get_display_height (<b>caca_display_t</b> const * dp)</h3>
<p>If libcaca runs in a window, get the usable window height. This value can be used for aspect ratio calculation. If libcaca does not run in a window or if there is no way to know the font size, assume a 6x10 font is being used. Note that the units are not necessarily pixels.</p>

<p>This function never fails.</p>

<p><b>Parameters</b></p>
<p><i>dp</i> The libcaca display context.</p>
<p><b>Returns</b></p>
<p>The display height.</p> <h3>__extern int caca_set_display_title (<b>caca_display_t</b> * dp, char const * title)</h3>
<p>If libcaca runs in a window, try to change its title. This works with the ncurses, S-Lang, OpenGL, X11 and Win32 drivers.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>ENOSYS Display driver does not support setting the window title.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>dp</i> The libcaca display context.
<br/>
<i>title</i> The desired display title.</p>
<p><b>Returns</b></p>
<p>0 upon success, -1 if an error occurred.</p> <h3>__extern int caca_set_mouse (<b>caca_display_t</b> * dp, int flag)</h3>
<p>Show or hide the mouse pointer. This function works with the ncurses, S-Lang and X11 drivers.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>ENOSYS Display driver does not support hiding the mouse pointer.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>dp</i> The libcaca display context.
<br/>
<i>flag</i> 0 hides the pointer, 1 shows the system's default pointer (usually an arrow). Other values are reserved for future use.</p>
<p><b>Returns</b></p>
<p>0 upon success, -1 if an error occurred.</p> <h3>__extern int caca_set_cursor (<b>caca_display_t</b> * dp, int flag)</h3>
<p>Show or hide the cursor, for devices that support such a feature.</p>

<p>If an error occurs, -1 is returned and <b>errno</b> is set accordingly:</p>
<dl> 
<dt>•</dt> 
<dd>ENOSYS Display driver does not support showing the cursor.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>dp</i> The libcaca display context.
<br/>
<i>flag</i> 0 hides the cursor, 1 shows the system's default cursor (usually a white rectangle). Other values are reserved for future use.</p>
<p><b>Returns</b></p>
<p>0 upon success, -1 if an error occurred.</p>
<p>Referenced by <b>caca_conio__setcursortype()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
