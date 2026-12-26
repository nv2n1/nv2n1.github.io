---
title: "xgetwmnormalhints(3)"
name: "xgetwmnormalhints"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgetwmnormalhints/"
description: "XAllocSizeHints, XSetWMNormalHints, XGetWMNormalHints, XSetWMSizeHints, XGetWMSizeHints, XSizeHints – allocate size hints structure and set or read a window's WM_NORMAL_HINTS property"
---

<p>XAllocSizeHints, XSetWMNormalHints, XGetWMNormalHints, XSetWMSizeHints, XGetWMSizeHints, XSizeHints – allocate size hints structure and set or read a window's WM_NORMAL_HINTS property</p> <h2>SYNTAX</h2>
<p>XSizeHints *XAllocSizeHints(void);</p>
<p>void XSetWMNormalHints(Display *<i>display</i>, Window <i>w</i>, XSizeHints *<i>hints</i>);</p>
<p>Status XGetWMNormalHints(Display *<i>display</i>, Window <i>w</i>, XSizeHints *<i>hints_return</i>, long *<i>supplied_return</i>);</p>
<p>void XSetWMSizeHints(Display *<i>display</i>, Window <i>w</i>, XSizeHints *<i>hints</i>, Atom <i>property</i>);</p>
<p>Status XGetWMSizeHints(Display *<i>display</i>, Window <i>w</i>, XSizeHints *<i>hints_return</i>, long *<i>supplied_return</i>, Atom <i>property</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>hints</i></dt> 
<dd>Specifies the size hints for the window in its normal state.</dd> 
<dt><i>hints</i></dt> 
<dd>Specifies the <b>XSizeHints</b> structure to be used.</dd> 
<dt><i>hints_return</i></dt> 
<dd>Returns the size hints for the window in its normal state.</dd> 
<dt><i>property</i></dt> 
<dd>Specifies the property name.</dd> 
<dt><i>supplied_return</i></dt> 
<dd>Returns the hints that were supplied by the user.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XAllocSizeHints</b> function allocates and returns a pointer to a <b>XSizeHints</b> structure. Note that all fields in the <b>XSizeHints</b> structure are initially set to zero. If insufficient memory is available, <b>XAllocSizeHints</b> returns NULL. To free the memory allocated to this structure, use <b>XFree</b>.</p>
<p>The <b>XSetWMNormalHints</b> function replaces the size hints for the WM_NORMAL_HINTS property on the specified window. If the property does not already exist, <b>XSetWMNormalHints</b> sets the size hints for the WM_NORMAL_HINTS property on the specified window. The property is stored with a type of WM_SIZE_HINTS and a format of 32.</p>
<p><b>XSetWMNormalHints</b> can generate <b>BadAlloc</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XGetWMNormalHints</b> function returns the size hints stored in the WM_NORMAL_HINTS property on the specified window. If the property is of type WM_SIZE_HINTS, is of format 32, and is long enough to contain either an old (pre-ICCCM) or new size hints structure, <b>XGetWMNormalHints</b> sets the various fields of the <b>XSizeHints</b> structure, sets the supplied_return argument to the list of fields that were supplied by the user (whether or not they contained defined values), and returns a nonzero status. Otherwise, it returns a zero status.</p>
<p>If <b>XGetWMNormalHints</b> returns successfully and a pre-ICCCM size hints property is read, the supplied_return argument will contain the following bits:</p>

<pre>(USPosition|USSize|PPosition|PSize|PMinSize|
 PMaxSize|PResizeInc|PAspect)
</pre>
<p>If the property is large enough to contain the base size and window gravity fields as well, the supplied_return argument will also contain the following bits:</p>

<pre>PBaseSize|PWinGravity
</pre>
<p><b>XGetWMNormalHints</b> can generate a PN BadWindow error.</p>
<p>The <b>XSetWMSizeHints</b> function replaces the size hints for the specified property on the named window. If the specified property does not already exist, <b>XSetWMSizeHints</b> sets the size hints for the specified property on the named window. The property is stored with a type of WM_SIZE_HINTS and a format of 32. To set a window's normal size hints, you can use the <b>XSetWMNormalHints</b> function.</p>
<p><b>XSetWMSizeHints</b> can generate <b>BadAlloc</b>, <b>BadAtom</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XGetWMSizeHints</b> function returns the size hints stored in the specified property on the named window. If the property is of type WM_SIZE_HINTS, is of format 32, and is long enough to contain either an old (pre-ICCCM) or new size hints structure, <b>XGetWMSizeHints</b> sets the various fields of the <b>XSizeHints</b> structure, sets the supplied_return argument to the list of fields that were supplied by the user (whether or not they contained defined values), and returns a nonzero status. Otherwise, it returns a zero status. To get a window's normal size hints, you can use the <b>XGetWMNormalHints</b> function.</p>
<p>If <b>XGetWMSizeHints</b> returns successfully and a pre-ICCCM size hints property is read, the supplied_return argument will contain the following bits:</p>

<pre>(USPosition|USSize|PPosition|PSize|PMinSize|
 PMaxSize|PResizeInc|PAspect)
</pre>
<p>If the property is large enough to contain the base size and window gravity fields as well, the supplied_return argument will also contain the following bits:</p>

<pre>PBaseSize|PWinGravity
</pre>
<p><b>XGetWMSizeHints</b> can generate <b>BadAtom</b> and <b>BadWindow</b> errors.</p> <h2>PROPERTIES</h2>
<dl> 
<dt>WM_NORMAL_HINTS</dt> 
<dd>Size hints for a window in its normal state. The C type of this property is <b>XSizeHints</b>.</dd>
</dl> <h2>STRUCTURES</h2>
<p>The <b>XSizeHints</b> structure contains:</p>
<p>/* Size hints mask bits */</p>
<table> <tr> <td>#define</td> <td>USPosition</td> <td>(1L &lt;&lt; 0)</td> <td>/* user specified x, y */</td> </tr> <tr> <td>#define</td> <td>USSize</td> <td>(1L &lt;&lt; 1)</td> <td>/* user specified width, height */</td> </tr> <tr> <td>#define</td> <td>PPosition</td> <td>(1L &lt;&lt; 2)</td> <td>/* program specified position */</td> </tr> <tr> <td>#define</td> <td>PSize</td> <td>(1L &lt;&lt; 3)</td> <td>/* program specified size */</td> </tr> <tr> <td>#define</td> <td>PMinSize</td> <td>(1L &lt;&lt; 4)</td> <td>/* program specified minimum size */</td> </tr> <tr> <td>#define</td> <td>PMaxSize</td> <td>(1L &lt;&lt; 5)</td> <td>/* program specified maximum size */</td> </tr> <tr> <td>#define</td> <td>PResizeInc</td> <td>(1L &lt;&lt; 6)</td> <td>/* program specified resize increments */</td> </tr> <tr> <td>#define</td> <td>PAspect</td> <td>(1L &lt;&lt; 7)</td> <td>/* program specified min and max aspect ratios */</td> </tr> <tr> <td>#define</td> <td>PBaseSize</td> <td>(1L &lt;&lt; 8)</td> </tr> <tr> <td>#define</td> <td>PWinGravity</td> <td>(1L &lt;&lt; 9)</td> </tr> <tr> <td>#define</td> <td>PAllHints</td> <td>(PPosition| PSize| PMinSize| PMaxSize| PResizeInc| PAspect)</td> <td></td> </tr>
</table>
<pre>/* Values */
typedef struct {
        long flags;     /* marks which fields in this structure are defined */
        int x, y;       /* Obsolete */
        int width, height;      /* Obsolete */
        int min_width, min_height;
        int max_width, max_height;
        int width_inc, height_inc;
        struct {
               int x;   /* numerator */
               int y;   /* denominator */
        } min_aspect, max_aspect;
        int base_width, base_height;
        int win_gravity;
        /* this structure may be extended in the future */
} XSizeHints;
</pre>
<p>The x, y, width, and height members are now obsolete and are left solely for compatibility reasons. The min_width and min_height members specify the minimum window size that still allows the application to be useful. The max_width and max_height members specify the maximum window size. The width_inc and height_inc members define an arithmetic progression of sizes (minimum to maximum) into which the window prefers to be resized. The min_aspect and max_aspect members are expressed as ratios of x and y, and they allow an application to specify the range of aspect ratios it prefers. The base_width and base_height members define the desired size of the window. The window manager will interpret the position of the window and its border width to position the point of the outer rectangle of the overall window specified by the win_gravity member. The outer rectangle of the window includes any borders or decorations supplied by the window manager. In other words, if the window manager decides to place the window where the client asked, the position on the parent window's border named by the win_gravity will be placed where the client window would have been placed in the absence of a window manager.</p>
<p>Note that use of the <b>PAllHints</b> macro is highly discouraged.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadAtom</b></dt> 
<dd>A value for an Atom argument does not name a defined Atom.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallocclasshint/">XAllocClassHint</a></b>(3), <b><a href="/docs/linux/man/3-xallociconsize/">XAllocIconSize</a></b>(3), <b><a href="/docs/linux/man/3-xallocwmhints/">XAllocWMHints</a></b>(3), <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3), <b><a href="/docs/linux/man/3-xsetcommand/">XSetCommand</a></b>(3), <b><a href="/docs/linux/man/3-xsettransientforhint/">XSetTransientForHint</a></b>(3), <b><a href="/docs/linux/man/3-xsettextproperty/">XSetTextProperty</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmclientmachine/">XSetWMClientMachine</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmcolormapwindows/">XSetWMColormapWindows</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmiconname/">XSetWMIconName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmname/">XSetWMName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmproperties/">XSetWMProperties</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmprotocols/">XSetWMProtocols</a></b>(3), <b><a href="/docs/linux/man/3-xstringlisttotextproperty/">XStringListToTextProperty</a></b>(3) <br/> <i>Xlib - C Language X Interface, </i>O'Reilly and Associates,<i></i></p>
