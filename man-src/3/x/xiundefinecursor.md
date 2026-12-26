---
title: "xiundefinecursor(3)"
name: "xiundefinecursor"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xiundefinecursor/"
description: "XIDefineCursor, XIUndefineCursor – define device cursors."
---

<p>XIDefineCursor, XIUndefineCursor – define device cursors.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/XInput2.h&gt;
int XIDefineCursor( Display *display,
                    int deviceid,
                    Window win,
                    Cursor cursor);
int XIUndefineCursor( Display *display,
                      int deviceid,
                      Window win);
cursor
       Specifies the cursor that is to be displayed or None.
deviceid
       Specifies the device whose cursor is to change.
display
       Specifies the connection to the X server.
win
       Specifies the window.</code></pre><h2>DESCRIPTION</h2> <pre>If a cursor is set, it will be used when the device's pointer
is in the window. If the cursor is None, it is equivalent to
XIUndefineCursor.</pre>  <pre>The deviceid must be a master pointer device or a BadDevice error is
returned.</pre>  <pre>XIDefineCursor can generate BadDevice, BadCursor and BadWindow.</pre>  <pre>The XIUndefineCursor function undoes the effect of a previous
XIDefineCursor for this window. When the pointer is in the
window, the window's default cursor will now be used. If no
default cursor is defined, the parent's cursor for this device
will be used (if defined) or the parent's default cursor will
be used.</pre>  <pre>XIDefineCursor and XIUndefineCursor are identical to
XDefineCursor and XUndefineCursor but specify the device
explicitly.</pre>  <pre>XIUndefineCursor can generate a BadDevice and a BadWindow
error.</pre> <h2>DIAGNOSTICS</h2> <pre>BadCursor
       A value for a cursor argument does not name a defined
       cursor.</pre>  <pre>BadDevice
       An invalid device was specified. The device does not
       exist or is not a pointer device.</pre>  <pre>BadWindow
       A value for a Window argument does not name a defined
       window.</pre> <p>See also</p>
 <pre>XDefineCursor, XUndefineCursor</pre>
