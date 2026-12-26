---
title: "xcb_dri2_connect_alignment_pad_length(3)"
name: "xcb_dri2_connect_alignment_pad_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_dri2_connect_alignment_pad_length/"
description: "xcb_dri2_connect -"
---

<p>xcb_dri2_connect -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/dri2.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_dri2_connect_cookie_t xcb_dri2_connect(xcb_connection_t *conn, xcb_window_t window, uint32_t driver_type);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_dri2_connect_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint32_t driver_name_length;
    uint32_t device_name_length;
    uint8_t  pad1[16];
} xcb_dri2_connect_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_dri2_connect_reply_t *xcb_dri2_connect_reply(xcb_connection_t *conn, xcb_dri2_connect_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>char *xcb_dri2_connect_driver_name(const xcb_dri2_connect_request_t *reply);
int xcb_dri2_connect_driver_name_length(const xcb_dri2_connect_reply_t *reply);
xcb_generic_iterator_t xcb_dri2_connect_driver_name_end(const xcb_dri2_connect_reply_t *reply);
void *xcb_dri2_connect_alignment_pad(const xcb_dri2_connect_request_t *reply);
int xcb_dri2_connect_alignment_pad_length(const xcb_dri2_connect_reply_t *reply);
xcb_generic_iterator_t xcb_dri2_connect_alignment_pad_end(const xcb_dri2_connect_reply_t *reply);
char *xcb_dri2_connect_device_name(const xcb_dri2_connect_request_t *reply);
int xcb_dri2_connect_device_name_length(const xcb_dri2_connect_reply_t *reply);
xcb_generic_iterator_t xcb_dri2_connect_device_name_end(const xcb_dri2_connect_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>window</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>driver_type</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_DRI2_CONNECT</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>driver_name_length</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>device_name_length</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_dri2_connect_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_dri2_connect_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_dri2_connect_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from dri2.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
