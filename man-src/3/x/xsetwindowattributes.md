---
title: "xsetwindowattributes(3)"
name: "xsetwindowattributes"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsetwindowattributes/"
description: "XCreateWindow, XCreateSimpleWindow, XSetWindowAttributes – create windows and window attributes structure"
---

<p>XCreateWindow, XCreateSimpleWindow, XSetWindowAttributes – create windows and window attributes structure</p> <h2>SYNTAX</h2>
<p>Window XCreateWindow(Display *<i>display</i>, Window <i>parent</i>, int <i>x</i>, int <i>y</i>, unsigned int <i>width</i>, unsigned int <i>height</i>, unsigned int <i>border_width</i>, int <i>depth</i>, unsigned int <i>class</i>, Visual *<i>visual</i>, unsigned long <i>valuemask</i>, XSetWindowAttributes *<i>attributes</i>);</p>
<p>Window XCreateSimpleWindow(Display *<i>display</i>, Window <i>parent</i>, int <i>x</i>, int <i>y</i>, unsigned int <i>width</i>, unsigned int <i>height</i>, unsigned int <i>border_width</i>, unsigned long <i>border</i>, unsigned long <i>background</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>attributes</i></dt> 
<dd>Specifies the structure from which the values (as specified by the value mask) are to be taken. The value mask should have the appropriate bits set to indicate which attributes have been set in the structure.</dd> 
<dt><i>background</i></dt> 
<dd>Specifies the background pixel value of the window.  </dd> 
<dt><i>border</i></dt> 
<dd>Specifies the border pixel value of the window.</dd> 
<dt><i>border_width</i></dt> 
<dd>Specifies the width of the created window's border in pixels.</dd> 
<dt><i>class</i></dt> 
<dd>Specifies the created window's class. You can pass <b>InputOutput</b>, <b>InputOnly</b>, or <b>CopyFromParent</b>. A class of <b>CopyFromParent</b> means the class is taken from the parent.</dd> 
<dt><i>depth</i></dt> 
<dd>Specifies the window's depth. A depth of <b>CopyFromParent</b> means the depth is taken from the parent.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent window.</dd> 
<dt><i>valuemask</i></dt> 
<dd>Specifies which window attributes are defined in the attributes argument. This mask is the bitwise inclusive OR of the valid attribute mask bits. If valuemask is zero, the attributes are ignored and are not referenced.</dd> 
<dt><i>visual</i></dt> 
<dd>Specifies the visual type. A visual of <b>CopyFromParent</b> means the visual type is taken from the parent.</dd> 
<dt><i>width</i></dt> 
<dd></dd> 
<dt><i>height</i></dt> 
<dd>Specify the width and height, which are the created window's inside dimensions and do not include the created window's borders.</dd> 
<dt><i>x</i></dt> 
<dd></dd> 
<dt><i>y</i></dt> 
<dd>Specify the x and y coordinates, which are the top-left outside corner of the window's borders and are relative to the inside of the parent window's borders.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XCreateWindow</b> function creates an unmapped subwindow for a specified parent window, returns the window ID of the created window, and causes the X server to generate a <b>CreateNotify</b> event. The created window is placed on top in the stacking order with respect to siblings.</p>
<p>The coordinate system has the X axis horizontal and the Y axis vertical with the origin [0, 0] at the upper-left corner. Coordinates are integral, in terms of pixels, and coincide with pixel centers. Each window and pixmap has its own coordinate system. For a window, the origin is inside the border at the inside, upper-left corner.</p>
<p>The border_width for an <b>InputOnly</b> window must be zero, or a <b>BadMatch</b> error results. For class <b>InputOutput</b>, the visual type and depth must be a combination supported for the screen, or a <b>BadMatch</b> error results. The depth need not be the same as the parent, but the parent must not be a window of class <b>InputOnly</b>, or a <b>BadMatch</b> error results. For an <b>InputOnly</b> window, the depth must be zero, and the visual must be one supported by the screen. If either condition is not met, a <b>BadMatch</b> error results. The parent window, however, may have any depth and class. If you specify any invalid window attribute for a window, a <b>BadMatch</b> error results.</p>
<p>The created window is not yet displayed (mapped) on the user's display. To display the window, call <b>XMapWindow</b>. The new window initially uses the same cursor as its parent. A new cursor can be defined for the new window by calling <b>XDefineCursor</b>. The window will not be visible on the screen unless it and all of its ancestors are mapped and it is not obscured by any of its ancestors.</p>
<p><b>XCreateWindow</b> can generate <b>BadAlloc</b> <b>BadColor</b>, <b>BadCursor</b>, <b>BadMatch</b>, <b>BadPixmap</b>, <b>BadValue</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XCreateSimpleWindow</b> function creates an unmapped <b>InputOutput</b> subwindow for a specified parent window, returns the window ID of the created window, and causes the X server to generate a <b>CreateNotify</b> event. The created window is placed on top in the stacking order with respect to siblings. Any part of the window that extends outside its parent window is clipped. The border_width for an <b>InputOnly</b> window must be zero, or a <b>BadMatch</b> error results. <b>XCreateSimpleWindow</b> inherits its depth, class, and visual from its parent. All other window attributes, except background and border, have their default values.</p>
<p><b>XCreateSimpleWindow</b> can generate <b>BadAlloc</b>, <b>BadMatch</b>, <b>BadValue</b>, and <b>BadWindow</b> errors.</p> <h2>STRUCTURES</h2>
<p>The <b>XSetWindow</b>Attributes structure contains:</p>
<p>/* Window attribute value mask bits */</p>
<table> <tr> <td>#define</td> <td>CWBackPixmap</td> <td>(1L&lt;&lt;0)</td> </tr> <tr> <td>#define</td> <td>CWBackPixel</td> <td>(1L&lt;&lt;1)</td> </tr> <tr> <td>#define</td> <td>CWBorderPixmap</td> <td>(1L&lt;&lt;2)</td> </tr> <tr> <td>#define</td> <td>CWBorderPixel</td> <td>(1L&lt;&lt;3)</td> </tr> <tr> <td>#define</td> <td>CWBitGravity</td> <td>(1L&lt;&lt;4)</td> </tr> <tr> <td>#define</td> <td>CWWinGravity</td> <td>(1L&lt;&lt;5)</td> </tr> <tr> <td>#define</td> <td>CWBackingStore</td> <td>(1L&lt;&lt;6)</td> </tr> <tr> <td>#define</td> <td>CWBackingPlanes</td> <td>(1L&lt;&lt;7)</td> </tr> <tr> <td>#define</td> <td>CWBackingPixel</td> <td>(1L&lt;&lt;8)</td> </tr> <tr> <td>#define</td> <td>CWOverrideRedirect</td> <td>(1L&lt;&lt;9)</td> </tr> <tr> <td>#define</td> <td>CWSaveUnder</td> <td>(1L&lt;&lt;10)</td> </tr> <tr> <td>#define</td> <td>CWEventMask</td> <td>(1L&lt;&lt;11)</td> </tr> <tr> <td>#define</td> <td>CWDontPropagate</td> <td>(1L&lt;&lt;12)</td> </tr> <tr> <td>#define</td> <td>CWColormap</td> <td>(1L&lt;&lt;13)</td> </tr> <tr> <td>#define</td> <td>CWCursor</td> <td>(1L&lt;&lt;14)</td> </tr>
</table>
<pre>/* Values */
typedef struct {
        Pixmap background_pixmap;       /* background, None, or ParentRelative */
        unsigned long background_pixel; /* background pixel */
        Pixmap border_pixmap;           /* border of the window or CopyFromParent */
        unsigned long border_pixel;     /* border pixel value */
        int bit_gravity;        /* one of bit gravity values */
        int win_gravity;        /* one of the window gravity values */
        int backing_store;      /* NotUseful, WhenMapped, Always */
        unsigned long backing_planes;   /* planes to be preserved if possible */
        unsigned long backing_pixel;    /* value to use in restoring planes */
        Bool save_under;        /* should bits under be saved? (popups) */
        long event_mask;        /* set of events that should be saved */
        long do_not_propagate_mask;     /* set of events that should not propagate */
        Bool override_redirect; /* boolean value for override_redirect */
        Colormap colormap;      /* color map to be associated with window */
        Cursor cursor;          /* cursor to be displayed (or None) */
} XSetWindowAttributes;
</pre>
<p>For a detailed explanation of the members of this structure, see <i>Xlib - C Language X Interface</i>.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadColor</b></dt> 
<dd>A value for a Colormap argument does not name a defined Colormap.</dd> 
<dt><b>BadCursor</b></dt> 
<dd>A value for a Cursor argument does not name a defined Cursor.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>The values do not exist for an <b>InputOnly</b> window.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>Some argument or pair of arguments has the correct type and range but fails to match in some other way required by the request.</dd> 
<dt><b>BadPixmap</b></dt> 
<dd>A value for a Pixmap argument does not name a defined Pixmap.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xchangewindowattributes/">XChangeWindowAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xconfigurewindow/">XConfigureWindow</a></b>(3), <b><a href="/docs/linux/man/3-xdefinecursor/">XDefineCursor</a></b>(3), <b><a href="/docs/linux/man/3-xdestroywindow/">XDestroyWindow</a></b>(3), <b><a href="/docs/linux/man/3-xmapwindow/">XMapWindow</a></b>(3), <b><a href="/docs/linux/man/3-xraisewindow/">XRaiseWindow</a></b>(3), <b><a href="/docs/linux/man/3-xunmapwindow/">XUnmapWindow</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
