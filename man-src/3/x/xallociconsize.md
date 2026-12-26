---
title: "xallociconsize(3)"
name: "xallociconsize"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xallociconsize/"
description: "XAllocIconSize, XSetIconSizes, XGetIconSizes, XIconSize – allocate icon size structure and set or read a window's WM_ICON_SIZES property"
---

<p>XAllocIconSize, XSetIconSizes, XGetIconSizes, XIconSize – allocate icon size structure and set or read a window's WM_ICON_SIZES property</p> <h2>SYNTAX</h2>
<p>XIconSize *XAllocIconSize(void);</p>
<p>int XSetIconSizes(Display *<i>display</i>, Window <i>w</i>, XIconSize *<i>size_list</i>, int <i>count</i>);</p>
<p>Status XGetIconSizes(Display *<i>display</i>, Window <i>w</i>, XIconSize **<i>size_list_return</i>, int *<i>count_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>count</i></dt> 
<dd>Specifies the number of items in the size list.</dd> 
<dt><i>count_return</i></dt> 
<dd>Returns the number of items in the size list.</dd> 
<dt><i>size_list</i></dt> 
<dd>Specifies the size list.</dd> 
<dt><i>size_list_return</i></dt> 
<dd>Returns the size list.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XAllocIconSize</b> function allocates and returns a pointer to a <b>XIconSize</b> structure. Note that all fields in the <b>XIconSize</b> structure are initially set to zero. If insufficient memory is available, <b>XAllocIconSize</b> returns NULL. To free the memory allocated to this structure, use <b>XFree</b>.</p>
<p>The <b>XSetIconSizes</b> function is used only by window managers to set the supported icon sizes.</p>
<p><b>XSetIconSizes</b> can generate <b>BadAlloc</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XGetIconSizes</b> function returns zero if a window manager has not set icon sizes; otherwise, it return nonzero. <b>XGetIconSizes</b> should be called by an application that wants to find out what icon sizes would be most appreciated by the window manager under which the application is running. The application should then use <b>XSetWMHints</b> to supply the window manager with an icon pixmap or window in one of the supported sizes. To free the data allocated in size_list_return, use <b>XFree</b>.</p>
<p><b>XGetIconSizes</b> can generate a <b>BadWindow</b> error.</p> <h2>PROPERTIES</h2>
<dl> 
<dt>WM_ICON_SIZES</dt> 
<dd>The window manager may set this property on the root window to specify the icon sizes it supports. The C type of this property is <b>XIconSize</b>.</dd>
</dl> <h2>STRUCTURES</h2>
<p>The <b>XIconSize</b> structure contains:</p>

<pre>typedef struct {
        int min_width, min_height;
        int max_width, max_height;
        int width_inc, height_inc;
} XIconSize;
</pre>
<p>The width_inc and height_inc members define an arithmetic progression of sizes (minimum to maximum) that represent the supported icon sizes.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallocclasshint/">XAllocClassHint</a></b>(3), <b><a href="/docs/linux/man/3-xallocsizehints/">XAllocSizeHints</a></b>(3), <b><a href="/docs/linux/man/3-xallocwmhints/">XAllocWMHints</a></b>(3), <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3), <b><a href="/docs/linux/man/3-xsetcommand/">XSetCommand</a></b>(3), <b><a href="/docs/linux/man/3-xsettransientforhint/">XSetTransientForHint</a></b>(3), <b><a href="/docs/linux/man/3-xsettextproperty/">XSetTextProperty</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmclientmachine/">XSetWMClientMachine</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmcolormapwindows/">XSetWMColormapWindows</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmiconname/">XSetWMIconName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmname/">XSetWMName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmproperties/">XSetWMProperties</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmprotocols/">XSetWMProtocols</a></b>(3), <b><a href="/docs/linux/man/3-xstringlisttotextproperty/">XStringListToTextProperty</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
