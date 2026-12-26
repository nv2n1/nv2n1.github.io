---
title: "tk_setclass(3)"
name: "tk_setclass"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_setclass/"
description: "Tk_SetClass, Tk_Class – set or retrieve a window's class"
---

<p>Tk_SetClass, Tk_Class – set or retrieve a window's class</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_SetClass(tkwin, class)
Tk_Uid
Tk_Class(tkwin)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window.</dd> 
<dt>char <i>*class</i> (in)</dt> 
<dd>New class name for window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_SetClass</b> is called to associate a class with a particular window. The <i>class</i> string identifies the type of the window; all windows with the same general class of behavior (button, menu, etc.) should have the same class. By convention all class names start with a capital letter, and there exists a Tcl command with the same name as each class (except all in lower-case) which can be used to create and manipulate windows of that class. A window's class string is initialized to NULL when the window is created.</p>
<p>For main windows, Tk automatically propagates the name and class to the WM_CLASS property used by window managers. This happens either when a main window is actually created (e.g. in <b>Tk_MakeWindowExist</b>), or when <b>Tk_SetClass</b> is called, whichever occurs later. If a main window has not been assigned a class then Tk will not set the WM_CLASS property for the window.</p>
<p><b>Tk_Class</b> is a macro that returns the current value of <i>tkwin</i>'s class. The value is returned as a Tk_Uid, which may be used just like a string pointer but also has the properties of a unique identifier (see the manual entry for <b>Tk_GetUid</b> for details). If <i>tkwin</i> has not yet been given a class, then <b>Tk_Class</b> will return NULL.</p> <h2>KEYWORDS</h2>
<p>class, unique identifier, window, window manager</p>
