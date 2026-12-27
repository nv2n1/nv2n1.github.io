---
title: "xcb_input_xi_grab_device_unchecked(3)"
name: "xcb_input_xi_grab_device_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_input_xi_grab_device_unchecked/"
description: "xcb_input_xi_grab_device -"
---

<p>xcb_input_xi_grab_device -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xinput.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_input_xi_grab_device_cookie_t xcb_input_xi_grab_device(xcb_connection_t *conn, xcb_window_t window, xcb_timestamp_t time, xcb_cursor_t cursor, xcb_input_device_id_t deviceid, uint8_t mode, uint8_t paired_device_mode, uint8_t owner_events, uint16_t mask_len, const uint32_t *mask);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_input_xi_grab_device_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint8_t  status;
    uint8_t  pad1[23];
} xcb_input_xi_grab_device_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_input_xi_grab_device_reply_t *xcb_input_xi_grab_device_reply(xcb_connection_t *conn, xcb_input_xi_grab_device_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>window</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>time</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>cursor</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>deviceid</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mode</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>paired_device_mode</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>owner_events</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mask_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mask</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_INPUT_XI_GRAB_DEVICE</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>status</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_input_xi_grab_device_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_input_xi_grab_device_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_input_xi_grab_device_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xinput.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
