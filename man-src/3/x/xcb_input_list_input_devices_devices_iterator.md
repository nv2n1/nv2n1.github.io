---
title: "xcb_input_list_input_devices_devices_iterator(3)"
name: "xcb_input_list_input_devices_devices_iterator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_input_list_input_devices_devices_iterator/"
description: "xcb_input_list_input_devices -"
---

<p>xcb_input_list_input_devices -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xinput.h&gt;</code></pre><h3>Request function</h3><p>xcb_input_list_input_devices_cookie_t xcb_input_list_input_devices(xcb_connection_t *conn,</p><h3>Reply datastructure</h3><pre><code>typedef struct xcb_input_list_input_devices_reply_t {
    uint8_t  response_type;
    uint8_t  xi_reply_type;
    uint16_t sequence;
    uint32_t length;
    uint8_t  devices_len;
    uint8_t  pad0[23];
} xcb_input_list_input_devices_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_input_list_input_devices_reply_t *xcb_input_list_input_devices_reply(xcb_connection_t *conn, xcb_input_list_input_devices_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>xcb_input_device_info_t *xcb_input_list_input_devices_devices(const xcb_input_list_input_devices_request_t *reply);
int xcb_input_list_input_devices_devices_length(const xcb_input_list_input_devices_reply_t *reply);
xcb_input_device_info_iterator_t xcb_input_list_input_devices_devices_iterator(const xcb_input_list_input_devices_reply_t *reply);
int xcb_input_list_input_devices_infos_length(const xcb_input_list_input_devices_reply_t *reply);
xcb_input_input_info_iterator_t xcb_input_list_input_devices_infos_iterator(const xcb_input_list_input_devices_reply_t *reply);
int xcb_input_list_input_devices_names_length(const xcb_input_list_input_devices_reply_t *reply);
xcb_str_iterator_t xcb_input_list_input_devices_names_iterator(const xcb_input_list_input_devices_reply_t *reply); uint8_t *xcb_input_list_input_devices_pad_1 (const xcb_input_list_input_devices_request_t *reply)</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_INPUT_LIST_INPUT_DEVICES</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>xi_reply_type</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>devices_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_input_list_input_devices_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_input_list_input_devices_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_input_list_input_devices_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xinput.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
