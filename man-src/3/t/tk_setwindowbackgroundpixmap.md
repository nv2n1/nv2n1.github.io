---
title: "tk_setwindowbackgroundpixmap(3)"
name: "tk_setwindowbackgroundpixmap"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_setwindowbackgroundpixmap/"
description: "Tk_ConfigureWindow, Tk_MoveWindow, Tk_ResizeWindow, Tk_MoveResizeWindow, Tk_SetWindowBorderWidth, Tk_ChangeWindowAttributes, Tk_SetWindowBackground, Tk_SetWindowBackgroundPixmap, Tk_SetWindowBorder, Tk_SetWindowBorderPixmap, Tk_SetWindowColormap, Tk_DefineCursor, Tk_UndefineCursor – change window configuration or attributes"
---

<p>Tk_ConfigureWindow, Tk_MoveWindow, Tk_ResizeWindow, Tk_MoveResizeWindow, Tk_SetWindowBorderWidth, Tk_ChangeWindowAttributes, Tk_SetWindowBackground, Tk_SetWindowBackgroundPixmap, Tk_SetWindowBorder, Tk_SetWindowBorderPixmap, Tk_SetWindowColormap, Tk_DefineCursor, Tk_UndefineCursor - change window configuration or attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_ConfigureWindow(tkwin, valueMask, valuePtr)
Tk_MoveWindow(tkwin, x, y)
Tk_ResizeWindow(tkwin, width, height)
Tk_MoveResizeWindow(tkwin, x,  y, width, height)
Tk_SetWindowBorderWidth(tkwin, borderWidth)
Tk_ChangeWindowAttributes(tkwin, valueMask, attsPtr)
Tk_SetWindowBackground(tkwin, pixel)
Tk_SetWindowBackgroundPixmap(tkwin, pixmap)
Tk_SetWindowBorder(tkwin, pixel)
Tk_SetWindowBorderPixmap(tkwin, pixmap)
Tk_SetWindowColormap(tkwin, colormap)
Tk_DefineCursor(tkwin, cursor)
Tk_UndefineCursor(tkwin)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window.</dd> 
<dt>unsigned int <i>valueMask</i> (in)</dt> 
<dd>OR-ed mask of values like <b>CWX</b> or <b>CWBorderPixel</b>, indicating which fields of <i>*valuePtr</i> or <i>*attsPtr</i> to use.</dd> 
<dt>XWindowChanges <i>*valuePtr</i> (in)</dt> 
<dd>Points to a structure containing new values for the configuration parameters selected by <i>valueMask</i>. Fields not selected by <i>valueMask</i> are ignored.</dd> 
<dt>int <i>x</i> (in)</dt> 
<dd>New x-coordinate for <i>tkwin</i>'s top left pixel (including border, if any) within tkwin's parent.</dd> 
<dt>int <i>y</i> (in)</dt> 
<dd>New y-coordinate for <i>tkwin</i>'s top left pixel (including border, if any) within tkwin's parent.</dd> 
<dt>int <i>width</i> (in)</dt> 
<dd>New width for <i>tkwin</i> (interior, not including border).</dd> 
<dt>int <i>height</i> (in)</dt> 
<dd>New height for <i>tkwin</i> (interior, not including border).</dd> 
<dt>int <i>borderWidth</i> (in)</dt> 
<dd>New width for <i>tkwin</i>'s border.</dd> 
<dt>XSetWindowAttributes <i>*attsPtr</i> (in)</dt> 
<dd>Points to a structure containing new values for the attributes given by the <i>valueMask</i> argument. Attributes not selected by <i>valueMask</i> are ignored.</dd> 
<dt>unsigned long <i>pixel</i> (in)</dt> 
<dd>New background or border color for window.</dd> 
<dt>Pixmap <i>pixmap</i> (in)</dt> 
<dd>New pixmap to use for background or border of <i>tkwin</i>. WARNING: cannot necessarily be deleted immediately, as for Xlib calls. See note below.</dd> 
<dt>Colormap <i>colormap</i> (in)</dt> 
<dd>New colormap to use for <i>tkwin</i>.</dd> 
<dt>Tk_Cursor <i>cursor</i> (in)</dt> 
<dd>New cursor to use for <i>tkwin</i>. If <b>None</b> is specified, then <i>tkwin</i> will not have its own cursor; it will use the cursor of its parent.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures are analogous to the X library procedures with similar names, such as <b>XConfigureWindow</b>. Each one of the above procedures calls the corresponding X procedure and also saves the configuration information in Tk's local structure for the window. This allows the information to be retrieved quickly by the application (using macros such as <b>Tk_X</b> and <b>Tk_Height</b>) without having to contact the X server. In addition, if no X window has actually been created for <i>tkwin</i> yet, these procedures do not issue X operations or cause event handlers to be invoked; they save the information in Tk's local structure for the window; when the window is created later, the saved information will be used to configure the window.</p>
<p>See the X library documentation for details on what these procedures do and how they use their arguments.</p>
<p>In the procedures <b>Tk_ConfigureWindow</b>, <b>Tk_MoveWindow</b>, <b>Tk_ResizeWindow</b>, <b>Tk_MoveResizeWindow</b>, and <b>Tk_SetWindowBorderWidth</b>, if <i>tkwin</i> is an internal window then event handlers interested in configure events are invoked immediately, before the procedure returns. If <i>tkwin</i> is a top-level window then the event handlers will be invoked later, after X has seen the request and returned an event for it.</p>
<p>Applications using Tk should never call procedures like <b>XConfigureWindow</b> directly; they should always use the corresponding Tk procedures.</p>
<p>The size and location of a window should only be modified by the appropriate geometry manager for that window and never by a window itself (but see <b>Tk_MoveToplevelWindow</b> for moving a top-level window).</p>
<p>You may not use <b>Tk_ConfigureWindow</b> to change the stacking order of a window (<i>valueMask</i> may not contain the <b>CWSibling</b> or <b>CWStackMode</b> bits). To change the stacking order, use the procedure <b>Tk_RestackWindow</b>.</p>
<p>The procedure <b>Tk_SetWindowColormap</b> will automatically add <i>tkwin</i> to the <b>TK_COLORMAP_WINDOWS</b> property of its nearest top-level ancestor if the new colormap is different from that of <i>tkwin</i>'s parent and <i>tkwin</i> is not already in the <b>TK_COLORMAP_WINDOWS</b> property.</p> <h2>BUGS</h2>
<p><b>Tk_SetWindowBackgroundPixmap</b> and <b>Tk_SetWindowBorderPixmap</b> differ slightly from their Xlib counterparts in that the <i>pixmap</i> argument may not necessarily be deleted immediately after calling one of these procedures. This is because <i>tkwin</i>'s window may not exist yet at the time of the call, in which case <i>pixmap</i> is merely saved and used later when <i>tkwin</i>'s window is actually created. If you wish to delete <i>pixmap</i>, then call <b>Tk_MakeWindowExist</b> first to be sure that <i>tkwin</i>'s window exists and <i>pixmap</i> has been passed to the X server.</p>
<p>A similar problem occurs for the <i>cursor</i> argument passed to <b>Tk_DefineCursor</b>. The solution is the same as for pixmaps above: call <b>Tk_MakeWindowExist</b> before freeing the cursor.</p> <h2>SEE ALSO</h2>
<p>Tk_MoveToplevelWindow, Tk_RestackWindow</p> <h2>KEYWORDS</h2>
<p>attributes, border, color, configure, height, pixel, pixmap, width, window, x, y</p>
