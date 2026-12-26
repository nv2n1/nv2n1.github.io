---
title: "xcb_get_property_value_length(3)"
name: "xcb_get_property_value_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_get_property_value_length/"
description: "xcb_get_property – Gets a window property"
---

<p>xcb_get_property – Gets a window property</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_get_property_cookie_t xcb_get_property(xcb_connection_t *conn, uint8_t _delete, xcb_window_t window, xcb_atom_t property, xcb_atom_t type, uint32_t long_offset, uint32_t long_length);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_get_property_reply_t {
    uint8_t    response_type;
    uint8_t    format;
    uint16_t   sequence;
    uint32_t   length;
    xcb_atom_t type;
    uint32_t   bytes_after;
    uint32_t   value_len;
    uint8_t    pad0[12];
} xcb_get_property_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_get_property_reply_t *xcb_get_property_reply(xcb_connection_t *conn, xcb_get_property_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>void *xcb_get_property_value(const xcb_get_property_request_t *reply);
int xcb_get_property_value_length(const xcb_get_property_reply_t *reply);
xcb_generic_iterator_t xcb_get_property_value_end(const xcb_get_property_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>_delete</i></dt> 
<dd>Whether the property should actually be deleted. For deleting a property, the specified <i>type</i> has to match the actual property type.</dd> 
<dt><i>window</i></dt> 
<dd>The window whose property you want to get.</dd> 
<dt><i>property</i></dt> 
<dd>The property you want to get (an atom).</dd> 
<dt><i>type</i></dt> 
<dd>The type of the property you want to get (an atom).</dd> 
<dt><i>long_offset</i></dt> 
<dd>Specifies the offset (in 32-bit multiples) in the specified property where the data is to be retrieved.</dd> 
<dt><i>long_length</i></dt> 
<dd>Specifies how many 32-bit multiples of data should be retrieved (e.g. if you set <i>long_length</i> to 4, you will receive 16 bytes of data).</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_GET_PROPERTY</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>format</i></dt> 
<dd>Specifies whether the data should be viewed as a list of 8-bit, 16-bit, or 32-bit quantities. Possible values are 8, 16, and 32. This information allows the X server to correctly perform byte-swap operations as necessary.</dd> 
<dt><i>type</i></dt> 
<dd>The actual type of the property (an atom).</dd> 
<dt><i>bytes_after</i></dt> 
<dd>The number of bytes remaining to be read in the property if a partial read was performed.</dd> 
<dt><i>value_len</i></dt> 
<dd>The length of value. You should use the corresponding accessor instead of this field.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Gets the specified <i>property</i> from the specified <i>window</i>. Properties are for example the window title (<i>WM_NAME</i>) or its minimum size (<i>WM_NORMAL_HINTS</i>). Protocols such as EWMH also use properties - for example EWMH defines the window title, encoded as UTF-8 string, in the <i>_NET_WM_NAME</i> property.</p>
<p>TODO: talk about <i>type</i></p>
<p>TODO: talk about <i>delete</i></p>
<p>TODO: talk about the offset/length thing. what's a valid use case?</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_get_property_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_get_property_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_get_property_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_atom_error_t</i></dt> 
<dd><i>property</i> or <i>type</i> do not refer to a valid atom.</dd> 
<dt><i>xcb_value_error_t</i></dt> 
<dd>The specified <i>long_offset</i> is beyond the actual property length (e.g. the property has a length of 3 bytes and you are setting <i>long_offset</i> to 1, resulting in a byte offset of 4).</dd> 
<dt><i>xcb_window_error_t</i></dt> 
<dd>The specified <i>window</i> does not exist.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>/*
 * Prints the WM_NAME property of the window.
 *
 */
void my_example(xcb_connection_t *c, xcb_window_t window) {
    xcb_get_property_cookie_t cookie;
    xcb_get_property_reply_t *reply;
    /* These atoms are predefined in the X11 protocol. */
    xcb_atom_t property = XCB_ATOM_WM_NAME;
    xcb_atom_t type = XCB_ATOM_STRING;
    // TODO: a reasonable long_length for WM_NAME?
    cookie = xcb_get_property(c, 0, window, property, type, 0, 0);
    if ((reply = xcb_get_property_reply(c, cookie, NULL))) {
        int len = xcb_get_property_value_length(reply);
        if (len == 0) {
            printf(&quot;TODO\n&quot;);
            free(reply);
            return;
        }
        printf(&quot;WM_NAME is %.*s\n&quot;, len,
               (char*)xcb_get_property_value(reply));
    }
    free(reply);
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3), <b><a href="/docs/linux/man/3-xcb-examples/">xcb-examples</a></b>(3), <b><a href="/docs/linux/man/3-xcb_intern_atom/">xcb_intern_atom</a></b>(3), <b><a href="/docs/linux/man/1-xprop/">xprop</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
