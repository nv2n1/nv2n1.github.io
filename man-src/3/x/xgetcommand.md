---
title: "xgetcommand(3)"
name: "xgetcommand"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgetcommand/"
description: "XSetCommand, XGetCommand – set or read a window's WM_COMMAND property"
---

<p>XSetCommand, XGetCommand – set or read a window's WM_COMMAND property</p> <h2>SYNTAX</h2>
<p>int XSetCommand(Display *<i>display</i>, Window <i>w</i>, char **<i>argv</i>, int <i>argc</i>);</p>
<p>Status XGetCommand(Display *<i>display</i>, Window <i>w</i>, char ***<i>argv_return</i>, int *<i>argc_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>argc</i></dt> 
<dd>Specifies the number of arguments.</dd> 
<dt><i>argc_return</i></dt> 
<dd>Returns the number of arguments returned.</dd> 
<dt><i>argv</i></dt> 
<dd>Specifies the application's argument list.</dd> 
<dt><i>argv_return</i></dt> 
<dd>Returns the application's argument list.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetCommand</b> function sets the command and arguments used to invoke the application. (Typically, argv is the argv array of your main program.) If the strings are not in the Host Portable Character Encoding, the result is implementation-dependent.</p>
<p><b>XSetCommand</b> can generate <b>BadAlloc</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XGetCommand</b> function reads the WM_COMMAND property from the specified window and returns a string list. If the WM_COMMAND property exists, it is of type STRING and format 8. If sufficient memory can be allocated to contain the string list, <b>XGetCommand</b> fills in the argv_return and argc_return arguments and returns a nonzero status. Otherwise, or if any other error is encountered, it returns a zero status. If the data returned by the server is in the Latin Portable Character Encoding, then the returned strings are in the Host Portable Character Encoding. Otherwise, the result is implementation-dependent. To free the memory allocated to the string list, use <b>XFreeStringList</b>.</p> <h2>PROPERTIES</h2>
<dl> 
<dt>WM_COMMAND</dt> 
<dd>The command and arguments, null-separated, used to invoke the application.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallocclasshint/">XAllocClassHint</a></b>(3), <b><a href="/docs/linux/man/3-xallociconsize/">XAllocIconSize</a></b>(3), <b><a href="/docs/linux/man/3-xallocsizehints/">XAllocSizeHints</a></b>(3), <b><a href="/docs/linux/man/3-xallocwmhints/">XAllocWMHints</a></b>(3), <b><a href="/docs/linux/man/3-xsettransientforhint/">XSetTransientForHint</a></b>(3), <b><a href="/docs/linux/man/3-xsettextproperty/">XSetTextProperty</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmclientmachine/">XSetWMClientMachine</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmcolormapwindows/">XSetWMColormapWindows</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmiconname/">XSetWMIconName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmname/">XSetWMName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmproperties/">XSetWMProperties</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmprotocols/">XSetWMProtocols</a></b>(3), <b><a href="/docs/linux/man/3-xstringlisttotextproperty/">XStringListToTextProperty</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
