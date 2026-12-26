---
title: "xgettextproperty(3)"
name: "xgettextproperty"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgettextproperty/"
description: "XSetTextProperty, XGetTextProperty – set and read text properties"
---

<p>XSetTextProperty, XGetTextProperty – set and read text properties</p> <h2>SYNTAX</h2>
<p>void XSetTextProperty(Display *<i>display</i>, Window <i>w</i>, XTextProperty *<i>text_prop</i>, Atom <i>property</i>);</p>
<p>Status XGetTextProperty(Display *<i>display</i>, Window <i>w</i>, XTextProperty *<i>text_prop_return</i>, Atom <i>property</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>property</i></dt> 
<dd>Specifies the property name.</dd> 
<dt><i>text_prop</i></dt> 
<dd>Specifies the <b>XTextProperty</b> structure to be used.</dd> 
<dt><i>text_prop_return</i></dt> 
<dd>Returns the <b>XTextProperty</b> structure.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetTextProperty</b> function replaces the existing specified property for the named window with the data, type, format, and number of items determined by the value field, the encoding field, the format field, and the nitems field, respectively, of the specified <b>XTextProperty</b> structure. If the property does not already exist, <b>XSetTextProperty</b> sets it for the specified window.</p>
<p><b>XSetTextProperty</b> can generate <b>BadAlloc</b>, <b>BadAtom</b>, <b>BadValue</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XGetTextProperty</b> function reads the specified property from the window and stores the data in the returned <b>XTextProperty</b> structure. It stores the data in the value field, the type of the data in the encoding field, the format of the data in the format field, and the number of items of data in the nitems field. An extra byte containing null (which is not included in the nitems member) is stored at the end of the value field of text_prop_return. The particular interpretation of the property's encoding and data as text is left to the calling application. If the specified property does not exist on the window, <b>XGetTextProperty</b> sets the value field to NULL, the encoding field to <b>None</b>, the format field to zero, and the nitems field to zero.</p>
<p>If it was able to read and store the data in the <b>XTextProperty</b> structure, <b>XGetTextProperty</b> returns a nonzero status; otherwise, it returns a zero status.</p>
<p><b>XGetTextProperty</b> can generate <b>BadAtom</b> and <b>BadWindow</b> errors.</p> <h2>PROPERTIES</h2>
<dl> 
<dt>WM_CLIENT_MACHINE</dt> 
<dd>The string name of the machine on which the client application is running.</dd> 
<dt>WM_COMMAND</dt> 
<dd>The command and arguments, null-separated, used to invoke the application.</dd> 
<dt>WM_ICON_NAME</dt> 
<dd>The name to be used in an icon.</dd> 
<dt>WM_NAME</dt> 
<dd>The name of the application.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadAtom</b></dt> 
<dd>A value for an Atom argument does not name a defined Atom.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallocclasshint/">XAllocClassHint</a></b>(3), <b><a href="/docs/linux/man/3-xallociconsize/">XAllocIconSize</a></b>(3), <b><a href="/docs/linux/man/3-xallocsizehints/">XAllocSizeHints</a></b>(3), <b><a href="/docs/linux/man/3-xallocwmhints/">XAllocWMHints</a></b>(3), <b><a href="/docs/linux/man/3-xsetcommand/">XSetCommand</a></b>(3), <b><a href="/docs/linux/man/3-xsettransientforhint/">XSetTransientForHint</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmclientmachine/">XSetWMClientMachine</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmcolormapwindows/">XSetWMColormapWindows</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmiconname/">XSetWMIconName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmname/">XSetWMName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmproperties/">XSetWMProperties</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmprotocols/">XSetWMProtocols</a></b>(3), <b><a href="/docs/linux/man/3-xstringlisttotextproperty/">XStringListToTextProperty</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
