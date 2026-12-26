---
title: "xquerypointer(3)"
name: "xquerypointer"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xquerypointer/"
description: "XQueryPointer – get pointer coordinates"
---

<p>XQueryPointer – get pointer coordinates</p> <h2>SYNTAX</h2>
<p>Bool XQueryPointer(Display *<i>display</i>, Window <i>w</i>, Window *<i>root_return</i>, Window *<i>child_return</i>, int *<i>root_x_return</i>, int *<i>root_y_return</i>, int *<i>win_x_return</i>, int *<i>win_y_return</i>, unsigned int *<i>mask_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>child_return</i></dt> 
<dd>Returns the child window that the pointer is located in, if any.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>mask_return</i></dt> 
<dd>Returns the current state of the modifier keys and pointer buttons.</dd> 
<dt><i>root_return</i></dt> 
<dd>Returns the root window that the pointer is in.</dd> 
<dt><i>root_x_return</i></dt> 
<dd></dd> 
<dt><i>root_y_return</i></dt> 
<dd>Return the pointer coordinates relative to the root window's origin.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd> 
<dt><i>win_x_return</i></dt> 
<dd></dd> 
<dt><i>win_y_return</i></dt> 
<dd>Return the pointer coordinates relative to the specified window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XQueryPointer</b> function returns the root window the pointer is logically on and the pointer coordinates relative to the root window's origin. If <b>XQueryPointer</b> returns <b>False</b>, the pointer is not on the same screen as the specified window, and <b>XQueryPointer</b> returns <b>None</b> to child_return and zero to win_x_return and win_y_return. If <b>XQueryPointer</b> returns <b>True</b>, the pointer coordinates returned to win_x_return and win_y_return are relative to the origin of the specified window. In this case, <b>XQueryPointer</b> returns the child that contains the pointer, if any, or else <b>None</b> to child_return.</p>
<p><b>XQueryPointer</b> returns the current logical state of the keyboard buttons and the modifier keys in mask_return. It sets mask_return to the bitwise inclusive OR of one or more of the button or modifier key bitmasks to match the current state of the mouse buttons and the modifier keys.</p>
<p><b>XQueryPointer</b> can generate a <b>BadWindow</b> error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xgetwindowattributes/">XGetWindowAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xquerytree/">XQueryTree</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
