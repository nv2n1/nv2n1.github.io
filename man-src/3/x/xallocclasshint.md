---
title: "xallocclasshint(3)"
name: "xallocclasshint"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xallocclasshint/"
description: "XAllocClassHint, XSetClassHint, XGetClassHint, XClassHint – allocate class hints structure and set or read a window's WM_CLASS property"
---

<p>XAllocClassHint, XSetClassHint, XGetClassHint, XClassHint – allocate class hints structure and set or read a window's WM_CLASS property</p> <h2>SYNTAX</h2>
<p>XClassHint *XAllocClassHint(void);</p>
<p>XSetClassHint(Display *<i>display</i>, Window <i>w</i>, XClassHint *<i>class_hints</i>);</p>
<p>Status XGetClassHint(Display *<i>display</i>, Window <i>w</i>, XClassHint *<i>class_hints_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>class_hints</i></dt> 
<dd>Specifies the <b>XClassHint</b> structure that is to be used.</dd> 
<dt><i>class_hints_return</i></dt> 
<dd>Returns the <b>XClassHint</b> structure.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XAllocClassHint</b> function allocates and returns a pointer to a <b>XClassHint</b> structure. Note that the pointer fields in the <b>XClassHint</b> structure are initially set to NULL. If insufficient memory is available, <b>XAllocClassHint</b> returns NULL. To free the memory allocated to this structure, use <b>XFree</b>.</p>
<p>The <b>XSetClassHint</b> function sets the class hint for the specified window. If the strings are not in the Host Portable Character Encoding, the result is implementation-dependent.</p>
<p><b>XSetClassHint</b> can generate <b>BadAlloc</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XGetClassHint</b> function returns the class hint of the specified window to the members of the supplied structure. If the data returned by the server is in the Latin Portable Character Encoding, then the returned strings are in the Host Portable Character Encoding. Otherwise, the result is implementation-dependent. It returns a nonzero status on success; otherwise, it returns a zero status. To free res_name and res_class when finished with the strings, use <b>XFree</b> on each individually.</p>
<p><b>XGetClassHint</b> can generate a <b>BadWindow</b> error.</p> <h2>PROPERTIES</h2>
<dl> 
<dt>WM_CLASS</dt> 
<dd>Set by application programs to allow window and session managers to obtain the application's resources from the resource database.</dd>
</dl> <h2>STRUCTURES</h2>
<p>The <b>XClassHint</b> structure contains:</p>

<pre>typedef struct {
        char *res_name;
        char *res_class;
} XClassHint;</pre>
<pre>The res_name member contains the application name,
and the res_class member contains the application class.
Note that the name set in this property may differ from the name set as WM_NAME.
That is, WM_NAME specifies what should be displayed in the title bar and,
therefore, can contain temporal information (for example, the name of
a file currently in an editor's buffer).
On the other hand,
the name specified as part of WM_CLASS is the formal name of the application
that should be used when retrieving the application's resources from the
resource database.</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallociconsize/">XAllocIconSize</a></b>(3), <b><a href="/docs/linux/man/3-xallocsizehints/">XAllocSizeHints</a></b>(3), <b><a href="/docs/linux/man/3-xallocwmhints/">XAllocWMHints</a></b>(3), <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3), <b><a href="/docs/linux/man/3-xsetcommand/">XSetCommand</a></b>(3), <b><a href="/docs/linux/man/3-xsettransientforhint/">XSetTransientForHint</a></b>(3), <b><a href="/docs/linux/man/3-xsettextproperty/">XSetTextProperty</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmclientmachine/">XSetWMClientMachine</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmcolormapwindows/">XSetWMColormapWindows</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmiconname/">XSetWMIconName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmname/">XSetWMName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmproperties/">XSetWMProperties</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmprotocols/">XSetWMProtocols</a></b>(3), <b><a href="/docs/linux/man/3-xstringlisttotextproperty/">XStringListToTextProperty</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
