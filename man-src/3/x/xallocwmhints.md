---
title: "xallocwmhints(3)"
name: "xallocwmhints"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xallocwmhints/"
description: "XAllocWMHints, XSetWMHints, XGetWMHints, XWMHints – allocate window manager hints structure and set or read a window's WM_HINTS property"
---

<p>XAllocWMHints, XSetWMHints, XGetWMHints, XWMHints – allocate window manager hints structure and set or read a window's WM_HINTS property</p> <h2>SYNTAX</h2>
<p>XWMHints *XAllocWMHints(void);</p>
<p>int XSetWMHints(Display *<i>display</i>, Window <i>w</i>, XWMHints *<i>wmhints</i>);</p>
<p>XWMHints *XGetWMHints(Display *<i>display</i>, Window <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd> 
<dt><i>wmhints</i></dt> 
<dd>Specifies the <b>XWMHints</b> structure to be used.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XAllocWMHints</b> function allocates and returns a pointer to a <b>XWMHints</b> structure. Note that all fields in the <b>XWMHints</b> structure are initially set to zero. If insufficient memory is available, <b>XAllocWMHints</b> returns NULL. To free the memory allocated to this structure, use <b>XFree</b>.</p>
<p>The <b>XSetWMHints</b> function sets the window manager hints that include icon information and location, the initial state of the window, and whether the application relies on the window manager to get keyboard input.</p>
<p><b>XSetWMHints</b> can generate <b>BadAlloc</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XGetWMHints</b> function reads the window manager hints and returns NULL if no WM_HINTS property was set on the window or returns a pointer to a <b>XWMHints</b> structure if it succeeds. When finished with the data, free the space used for it by calling <b>XFree</b>.</p>
<p><b>XGetWMHints</b> can generate a <b>BadWindow</b> error.</p> <h2>PROPERTIES</h2>
<dl> 
<dt>WM_HINTS</dt> 
<dd>Additional hints set by the client for use by the window manager. The C type of this property is <b>XWMHints</b>.</dd>
</dl> <h2>STRUCTURES</h2>
<p>The <b>XWMHints</b> structure contains:</p>
<p>/* Window manager hints mask bits */</p>
<table> <tr> <td>#define</td> <td>InputHint</td> <td>(1L &lt;&lt; 0)</td> </tr> <tr> <td>#define</td> <td>StateHint</td> <td>(1L &lt;&lt; 1)</td> </tr> <tr> <td>#define</td> <td>IconPixmapHint</td> <td>(1L &lt;&lt; 2)</td> </tr> <tr> <td>#define</td> <td>IconWindowHint</td> <td>(1L &lt;&lt; 3)</td> </tr> <tr> <td>#define</td> <td>IconPositionHint</td> <td>(1L &lt;&lt; 4)</td> </tr> <tr> <td>#define</td> <td>IconMaskHint</td> <td>(1L &lt;&lt; 5)</td> </tr> <tr> <td>#define</td> <td>WindowGroupHint</td> <td>(1L &lt;&lt; 6)</td> </tr> <tr> <td>#define</td> <td>XUrgencyHint</td> <td>(1L &lt;&lt; 8)</td> </tr> <tr> <td>#define</td> <td>AllHints</td> <td>(InputHint| StateHint| IconPixmapHint| IconWindowHint| IconPositionHint| IconMaskHint| WindowGroupHint)</td> </tr>
</table>
<pre>/* Values */
typedef struct {
        long flags;     /* marks which fields in this structure are defined */
        Bool input;     /* does this application rely on the window manager to
                        get keyboard input? */
        int initial_state;      /* see below */
        Pixmap icon_pixmap;     /* pixmap to be used as icon */
        Window icon_window;     /* window to be used as icon */
        int icon_x, icon_y;     /* initial position of icon */
        Pixmap icon_mask;       /* pixmap to be used as mask for icon_pixmap */
        XID window_group;       /* id of related window group */
        /* this structure may be extended in the future */
} XWMHints;
</pre>
<p>The input member is used to communicate to the window manager the input focus model used by the application. Applications that expect input but never explicitly set focus to any of their subwindows (that is, use the push model of focus management), such as X Version 10 style applications that use real-estate driven focus, should set this member to <b>True</b>. Similarly, applications that set input focus to their subwindows only when it is given to their top-level window by a window manager should also set this member to <b>True</b>. Applications that manage their own input focus by explicitly setting focus to one of their subwindows whenever they want keyboard input (that is, use the pull model of focus management) should set this member to <b>False</b>. Applications that never expect any keyboard input also should set this member to <b>False</b>.</p>
<p>Pull model window managers should make it possible for push model applications to get input by setting input focus to the top-level windows of applications whose input member is <b>True</b>. Push model window managers should make sure that pull model applications do not break them by resetting input focus to <b>PointerRoot</b> when it is appropriate (for example, whenever an application whose input member is <b>False</b> sets input focus to one of its subwindows).</p>
<p>The definitions for the initial_state flag are:</p>
<table> <tr> <td>#define</td> <td>WithdrawnState</td> <td>0</td> <td></td> </tr> <tr> <td>#define</td> <td>NormalState</td> <td>1</td> <td>/* most applications start this way */</td> </tr> <tr> <td>#define</td> <td>IconicState</td> <td>3</td> <td>/* application wants to start as an icon */</td> </tr>
</table><p>The icon_mask specifies which pixels of the icon_pixmap should be used as the icon. This allows for nonrectangular icons. Both icon_pixmap and icon_mask must be bitmaps. The icon_window lets an application provide a window for use as an icon for window managers that support such use. The window_group lets you specify that this window belongs to a group of other windows. For example, if a single application manipulates multiple top-level windows, this allows you to provide enough information that a window manager can iconify all of the windows rather than just the one window.</p><p>The <b>UrgencyHint</b> flag, if set in the flags field, indicates that the client deems the window contents to be urgent, requiring the timely response of the user. The window manager will make some effort to draw the user's attention to this window while this flag is set. The client must provide some means by which the user can cause the urgency flag to be cleared (either mitigating the condition that made the window urgent or merely shutting off the alarm) or the window to be withdrawn.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallocclasshint/">XAllocClassHint</a></b>(3), <b><a href="/docs/linux/man/3-xallociconsize/">XAllocIconSize</a></b>(3), <b><a href="/docs/linux/man/3-xallocsizehints/">XAllocSizeHints</a></b>(3), <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3), <b><a href="/docs/linux/man/3-xsetcommand/">XSetCommand</a></b>(3), <b><a href="/docs/linux/man/3-xsettransientforhint/">XSetTransientForHint</a></b>(3), <b><a href="/docs/linux/man/3-xsettextproperty/">XSetTextProperty</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmclientmachine/">XSetWMClientMachine</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmcolormapwindows/">XSetWMColormapWindows</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmiconname/">XSetWMIconName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmname/">XSetWMName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmproperties/">XSetWMProperties</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmprotocols/">XSetWMProtocols</a></b>(3), <b><a href="/docs/linux/man/3-xstringlisttotextproperty/">XStringListToTextProperty</a></b>(3) <br/> <i>Xlib - C Language X Interface, </i>O'Reilly and Associates, Sebastopol, 1991.<i></i></p>
