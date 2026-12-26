---
title: "xsetwindowborderwidth(3)"
name: "xsetwindowborderwidth"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsetwindowborderwidth/"
description: "XConfigureWindow, XMoveWindow, XResizeWindow, XMoveResizeWindow, XSetWindowBorderWidth, XWindowChanges – configure windows and window changes structure"
---

<p>XConfigureWindow, XMoveWindow, XResizeWindow, XMoveResizeWindow, XSetWindowBorderWidth, XWindowChanges – configure windows and window changes structure</p> <h2>SYNTAX</h2>
<p>int XConfigureWindow(Display *<i>display</i>, Window <i>w</i>, unsigned <i>value_mask</i>, XWindowChanges *<i>changes</i>);</p>
<p>int XMoveWindow(Display *<i>display</i>, Window <i>w</i>, int <i>x</i>, <i>y</i>);</p>
<p>int XResizeWindow(Display *<i>display</i>, Window <i>w</i>, unsigned <i>width</i>, unsigned <i>height</i>);</p>
<p>int XMoveResizeWindow(Display *<i>display</i>, Window <i>w</i>, int <i>x</i>, int <i>y</i>, unsigned <i>width</i>, unsigned <i>height</i>);</p>
<p>int XSetWindowBorderWidth(Display *<i>display</i>, Window <i>w</i>, unsigned <i>width</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>value_mask</i></dt> 
<dd>Specifies which values are to be set using information in the values structure. This mask is the bitwise inclusive OR of the valid configure window values bits.</dd> 
<dt><i>values</i></dt> 
<dd>Specifies the <b>XWindowChanges</b> structure.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window to be reconfigured, moved, or resized..</dd> 
<dt><i>width</i></dt> 
<dd>Specifies the width of the window border.</dd> 
<dt><i>width</i></dt> 
<dd></dd> 
<dt><i>height</i></dt> 
<dd>Specify the width and height, which are the interior dimensions of the window.</dd> 
<dt><i>x</i></dt> 
<dd></dd> 
<dt><i>y</i></dt> 
<dd>Specify the x and y coordinates, which define the new location of the top-left pixel of the window's border or the window itself if it has no border or define the new position of the window relative to its parent.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XConfigureWindow</b> function uses the values specified in the <b>XWindowChanges</b> structure to reconfigure a window's size, position, border, and stacking order. Values not specified are taken from the existing geometry of the window.</p>
<p>If a sibling is specified without a stack_mode or if the window is not actually a sibling, a <b>BadMatch</b> error results. Note that the computations for <b>BottomIf</b>, <b>TopIf</b>, and <b>Opposite</b> are performed with respect to the window's final geometry (as controlled by the other arguments passed to <b>XConfigureWindow</b>), not its initial geometry. Any backing store contents of the window, its inferiors, and other newly visible windows are either discarded or changed to reflect the current screen contents (depending on the implementation).</p>
<p><b>XConfigureWindow</b> can generate <b>BadMatch</b>, <b>BadValue</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XMoveWindow</b> function moves the specified window to the specified x and y coordinates, but it does not change the window's size, raise the window, or change the mapping state of the window. Moving a mapped window may or may not lose the window's contents depending on if the window is obscured by nonchildren and if no backing store exists. If the contents of the window are lost, the X server generates <b>Expose</b> events. Moving a mapped window generates <b>Expose</b> events on any formerly obscured windows.</p>
<p>If the override-redirect flag of the window is <b>False</b> and some other client has selected <b>SubstructureRedirectMask</b> on the parent, the X server generates a <b>ConfigureRequest</b> event, and no further processing is performed. Otherwise, the window is moved.</p>
<p><b>XMoveWindow</b> can generate a <b>BadWindow</b> error.</p>
<p>The <b>XResizeWindow</b> function changes the inside dimensions of the specified window, not including its borders. This function does not change the window's upper-left coordinate or the origin and does not restack the window. Changing the size of a mapped window may lose its contents and generate <b>Expose</b> events. If a mapped window is made smaller, changing its size generates <b>Expose</b> events on windows that the mapped window formerly obscured.</p>
<p>If the override-redirect flag of the window is <b>False</b> and some other client has selected <b>SubstructureRedirectMask</b> on the parent, the X server generates a <b>ConfigureRequest</b> event, and no further processing is performed. If either width or height is zero, a <b>BadValue</b> error results.</p>
<p><b>XResizeWindow</b> can generate <b>BadValue</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XMoveResizeWindow</b> function changes the size and location of the specified window without raising it. Moving and resizing a mapped window may generate an <b>Expose</b> event on the window. Depending on the new size and location parameters, moving and resizing a window may generate <b>Expose</b> events on windows that the window formerly obscured.</p>
<p>If the override-redirect flag of the window is <b>False</b> and some other client has selected <b>SubstructureRedirectMask</b> on the parent, the X server generates a <b>ConfigureRequest</b> event, and no further processing is performed. Otherwise, the window size and location are changed.</p>
<p><b>XMoveResizeWindow</b> can generate <b>BadValue</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XSetWindowBorderWidth</b> function sets the specified window's border width to the specified width.</p>
<p><b>XSetWindowBorderWidth</b> can generate a <b>BadWindow</b> error.</p> <h2>STRUCTURES</h2>
<p>The <b>XWindowChanges</b> structure contains:</p>
<p>/* Configure window value mask bits */</p>
<table> <tr> <td>#define</td> <td>CWX</td> <td>(1&lt;&lt;0)</td> </tr> <tr> <td>#define</td> <td>CWY</td> <td>(1&lt;&lt;1)</td> </tr> <tr> <td>#define</td> <td>CWWidth</td> <td>(1&lt;&lt;2)</td> </tr> <tr> <td>#define</td> <td>CWHeight</td> <td>(1&lt;&lt;3)</td> </tr> <tr> <td>#define</td> <td>CWBorderWidth</td> <td>(1&lt;&lt;4)</td> </tr> <tr> <td>#define</td> <td>CWSibling</td> <td>(1&lt;&lt;5)</td> </tr> <tr> <td>#define</td> <td>CWStackMode</td> <td>(1&lt;&lt;6)</td> </tr>
</table>
<pre>/* Values */
typedef struct {
        int x, y;
        int width, height;
        int border_width;
        Window sibling;
        int stack_mode;
} XWindowChanges;
</pre>
<p>The x and y members are used to set the window's x and y coordinates, which are relative to the parent's origin and indicate the position of the upper-left outer corner of the window. The width and height members are used to set the inside size of the window, not including the border, and must be nonzero, or a <b>BadValue</b> error results. Attempts to configure a root window have no effect.</p>
<p>The border_width member is used to set the width of the border in pixels. Note that setting just the border width leaves the outer-left corner of the window in a fixed position but moves the absolute position of the window's origin. If you attempt to set the border-width attribute of an <b>InputOnly</b> window nonzero, a <b>BadMatch</b> error results.</p>
<p>The sibling member is used to set the sibling window for stacking operations. The stack_mode member is used to set how the window is to be restacked and can be set to <b>Above</b>, <b>Below</b>, <b>TopIf</b>, <b>BottomIf</b>, or <b>Opposite</b>.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadMatch</b></dt> 
<dd>An <b>InputOnly</b> window is used as a Drawable.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>Some argument or pair of arguments has the correct type and range but fails to match in some other way required by the request.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xchangewindowattributes/">XChangeWindowAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xcreatewindow/">XCreateWindow</a></b>(3), <b><a href="/docs/linux/man/3-xdestroywindow/">XDestroyWindow</a></b>(3), <b><a href="/docs/linux/man/3-xmapwindow/">XMapWindow</a></b>(3), <b><a href="/docs/linux/man/3-xraisewindow/">XRaiseWindow</a></b>(3), <b><a href="/docs/linux/man/3-xunmapwindow/">XUnmapWindow</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
