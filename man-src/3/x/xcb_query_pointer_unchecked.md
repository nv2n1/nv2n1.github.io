---
title: "xcb_query_pointer_unchecked(3)"
name: "xcb_query_pointer_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_query_pointer_unchecked/"
description: "xcb_query_pointer – get pointer coordinates"
---

<p>xcb_query_pointer – get pointer coordinates</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_query_pointer_cookie_t xcb_query_pointer(xcb_connection_t *conn, xcb_window_t window);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_query_pointer_reply_t {
    uint8_t      response_type;
    uint8_t      same_screen;
    uint16_t     sequence;
    uint32_t     length;
    xcb_window_t root;
    xcb_window_t child;
    int16_t      root_x;
    int16_t      root_y;
    int16_t      win_x;
    int16_t      win_y;
    uint16_t     mask;
    uint8_t      pad0[2];
} xcb_query_pointer_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_query_pointer_reply_t *xcb_query_pointer_reply(xcb_connection_t *conn, xcb_query_pointer_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>window</i></dt> 
<dd>A window to check if the pointer is on the same screen as <i>window</i> (see the <i>same_screen</i> field in the reply).</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_QUERY_POINTER</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>same_screen</i></dt> 
<dd>If <i>same_screen</i> is False, then the pointer is not on the same screen as the argument window, <i>child</i> is None, and <i>win_x</i> and <i>win_y</i> are zero. If <i>same_screen</i> is True, then <i>win_x</i> and <i>win_y</i> are the pointer coordinates relative to the argument window's origin, and child is the child containing the pointer, if any.</dd> 
<dt><i>root</i></dt> 
<dd>The root window the pointer is logically on.</dd> 
<dt><i>child</i></dt> 
<dd>The child window containing the pointer, if any, if <i>same_screen</i> is true. If <i>same_screen</i> is false, <i>XCB_NONE</i> is returned.</dd> 
<dt><i>root_x</i></dt> 
<dd>The pointer X position, relative to <i>root</i>.</dd> 
<dt><i>root_y</i></dt> 
<dd>The pointer Y position, relative to <i>root</i>.</dd> 
<dt><i>win_x</i></dt> 
<dd>The pointer X coordinate, relative to <i>child</i>, if <i>same_screen</i> is true. Zero otherwise.</dd> 
<dt><i>win_y</i></dt> 
<dd>The pointer Y coordinate, relative to <i>child</i>, if <i>same_screen</i> is true. Zero otherwise.</dd> 
<dt><i>mask</i></dt> 
<dd>The current logical state of the modifier keys and the buttons. Note that the logical state of a device (as seen by means of the protocol) may lag the physical state if device event processing is frozen.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Gets the root window the pointer is logically on and the pointer coordinates relative to the root window's origin.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_query_pointer_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_query_pointer_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_query_pointer_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_window_error_t</i></dt> 
<dd>The specified <i>window</i> does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
