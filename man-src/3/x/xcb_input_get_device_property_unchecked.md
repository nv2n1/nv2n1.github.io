---
title: "xcb_input_get_device_property_unchecked(3)"
name: "xcb_input_get_device_property_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_input_get_device_property_unchecked/"
description: "xcb_input_get_device_property -"
---

<p>xcb_input_get_device_property -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xinput.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_input_get_device_property_cookie_t xcb_input_get_device_property(xcb_connection_t *conn, xcb_atom_t property, xcb_atom_t type, uint32_t offset, uint32_t len, uint8_t device_id, uint8_t _delete);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_input_get_device_property_reply_t {
    uint8_t    response_type;
    uint8_t    xi_reply_type;
    uint16_t   sequence;
    uint32_t   length;
    xcb_atom_t type;
    uint32_t   bytes_after;
    uint32_t   num_items;
    uint8_t    format;
    uint8_t    device_id;
    uint8_t    pad0[10];
} xcb_input_get_device_property_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_input_get_device_property_reply_t *xcb_input_get_device_property_reply(xcb_connection_t *conn, xcb_input_get_device_property_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>xcb_input_get_device_property_items_t *xcb_input_get_device_property_items (const xcb_input_get_device_property_request_t *reply)</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>property</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>type</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>offset</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>device_id</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>_delete</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_INPUT_GET_DEVICE_PROPERTY</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>xi_reply_type</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>type</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>bytes_after</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_items</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>format</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>device_id</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_input_get_device_property_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_input_get_device_property_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_input_get_device_property_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xinput.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
