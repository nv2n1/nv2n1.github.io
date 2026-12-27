---
title: "xcb_xv_query_image_attributes_offsets_length(3)"
name: "xcb_xv_query_image_attributes_offsets_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xv_query_image_attributes_offsets_length/"
description: "xcb_xv_query_image_attributes -"
---

<p>xcb_xv_query_image_attributes -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xv.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_xv_query_image_attributes_cookie_t xcb_xv_query_image_attributes(xcb_connection_t *conn, xcb_xv_port_t port, uint32_t id, uint16_t width, uint16_t height);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_xv_query_image_attributes_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint32_t num_planes;
    uint32_t data_size;
    uint16_t width;
    uint16_t height;
    uint8_t  pad1[12];
} xcb_xv_query_image_attributes_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_xv_query_image_attributes_reply_t *xcb_xv_query_image_attributes_reply(xcb_connection_t *conn, xcb_xv_query_image_attributes_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>uint32_t *xcb_xv_query_image_attributes_pitches(const xcb_xv_query_image_attributes_request_t *reply);
int xcb_xv_query_image_attributes_pitches_length(const xcb_xv_query_image_attributes_reply_t *reply);
xcb_generic_iterator_t xcb_xv_query_image_attributes_pitches_end(const xcb_xv_query_image_attributes_reply_t *reply);
uint32_t *xcb_xv_query_image_attributes_offsets(const xcb_xv_query_image_attributes_request_t *reply);
int xcb_xv_query_image_attributes_offsets_length(const xcb_xv_query_image_attributes_reply_t *reply);
xcb_generic_iterator_t xcb_xv_query_image_attributes_offsets_end(const xcb_xv_query_image_attributes_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>port</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>id</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_XV_QUERY_IMAGE_ATTRIBUTES</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>num_planes</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>data_size</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_xv_query_image_attributes_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_xv_query_image_attributes_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_xv_query_image_attributes_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xv.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
