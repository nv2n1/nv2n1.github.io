---
title: "xcb_get_geometry_unchecked(3)"
name: "xcb_get_geometry_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_get_geometry_unchecked/"
description: "xcb_get_geometry – Get current window geometry"
---

<p>xcb_get_geometry – Get current window geometry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_get_geometry_cookie_t xcb_get_geometry(xcb_connection_t *conn, xcb_drawable_t drawable);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_get_geometry_reply_t {
    uint8_t      response_type;
    uint8_t      depth;
    uint16_t     sequence;
    uint32_t     length;
    xcb_window_t root;
    int16_t      x;
    int16_t      y;
    uint16_t     width;
    uint16_t     height;
    uint16_t     border_width;
    uint8_t      pad0[2];
} xcb_get_geometry_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_get_geometry_reply_t *xcb_get_geometry_reply(xcb_connection_t *conn, xcb_get_geometry_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>drawable</i></dt> 
<dd>The drawable (<i>Window</i> or <i>Pixmap</i>) of which the geometry will be received.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_GET_GEOMETRY</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>depth</i></dt> 
<dd>The depth of the drawable (bits per pixel for the object).</dd> 
<dt><i>root</i></dt> 
<dd>Root window of the screen containing <i>drawable</i>.</dd> 
<dt><i>x</i></dt> 
<dd>The X coordinate of <i>drawable</i>. If <i>drawable</i> is a window, the coordinate specifies the upper-left outer corner relative to its parent's origin. If <i>drawable</i> is a pixmap, the X coordinate is always 0.</dd> 
<dt><i>y</i></dt> 
<dd>The Y coordinate of <i>drawable</i>. If <i>drawable</i> is a window, the coordinate specifies the upper-left outer corner relative to its parent's origin. If <i>drawable</i> is a pixmap, the Y coordinate is always 0.</dd> 
<dt><i>width</i></dt> 
<dd>The width of <i>drawable</i>.</dd> 
<dt><i>height</i></dt> 
<dd>The height of <i>drawable</i>.</dd> 
<dt><i>border_width</i></dt> 
<dd>The border width (in pixels).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Gets the current geometry of the specified drawable (either <i>Window</i> or <i>Pixmap</i>).</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_get_geometry_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_get_geometry_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_get_geometry_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_drawable_error_t</i></dt> 
<dd>TODO: reasons?</dd> 
<dt><i>xcb_window_error_t</i></dt> 
<dd>TODO: reasons?</dd>
</dl> <h2>EXAMPLE</h2>
<pre>/*
 * Displays the x and y position of the given window.
 *
 */
void my_example(xcb_connection_t *c, xcb_window_t window) {
    xcb_get_geometry_cookie_t cookie;
    xcb_get_geometry_reply_t *reply;
    cookie = xcb_get_geometry(c, window);
    /* ... do other work here if possible ... */
    if ((reply = xcb_get_geometry_reply(c, cookie, NULL))) {
        printf(&quot;This window is at %d, %d\n&quot;, reply-&gt;x, reply-&gt;y);
    }
    free(reply);
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3), <b><a href="/docs/linux/man/3-xcb-examples/">xcb-examples</a></b>(3), <b><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
