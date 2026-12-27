---
title: "xcb_xf86dri_get_device_info_device_private_length(3)"
name: "xcb_xf86dri_get_device_info_device_private_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xf86dri_get_device_info_device_private_length/"
description: "xcb_xf86dri_get_device_info -"
---

<p>xcb_xf86dri_get_device_info -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xf86dri.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_xf86dri_get_device_info_cookie_t xcb_xf86dri_get_device_info(xcb_connection_t *conn, uint32_t screen);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_xf86dri_get_device_info_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint32_t framebuffer_handle_low;
    uint32_t framebuffer_handle_high;
    uint32_t framebuffer_origin_offset;
    uint32_t framebuffer_size;
    uint32_t framebuffer_stride;
    uint32_t device_private_size;
} xcb_xf86dri_get_device_info_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_xf86dri_get_device_info_reply_t *xcb_xf86dri_get_device_info_reply(xcb_connection_t *conn, xcb_xf86dri_get_device_info_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>uint32_t *xcb_xf86dri_get_device_info_device_private(const xcb_xf86dri_get_device_info_request_t *reply);
int xcb_xf86dri_get_device_info_device_private_length(const xcb_xf86dri_get_device_info_reply_t *reply);
xcb_generic_iterator_t xcb_xf86dri_get_device_info_device_private_end(const xcb_xf86dri_get_device_info_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>screen</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_XF86DRI_GET_DEVICE_INFO</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>framebuffer_handle_low</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>framebuffer_handle_high</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>framebuffer_origin_offset</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>framebuffer_size</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>framebuffer_stride</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>device_private_size</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_xf86dri_get_device_info_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_xf86dri_get_device_info_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_xf86dri_get_device_info_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xf86dri.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
