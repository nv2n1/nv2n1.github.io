---
title: "xcb_dri3_buffers_from_pixmap_strides_length(3)"
name: "xcb_dri3_buffers_from_pixmap_strides_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_dri3_buffers_from_pixmap_strides_length/"
description: "xcb_dri3_buffers_from_pixmap –"
---

<p>xcb_dri3_buffers_from_pixmap –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/dri3.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_dri3_buffers_from_pixmap_cookie_t xcb_dri3_buffers_from_pixmap(xcb_connection_t *conn, xcb_pixmap_t pixmap);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_dri3_buffers_from_pixmap_reply_t {
    uint8_t  response_type;
    uint8_t  nfd;
    uint16_t sequence;
    uint32_t length;
    uint16_t width;
    uint16_t height;
    uint8_t  pad0[4];
    uint64_t modifier;
    uint8_t  depth;
    uint8_t  bpp;
    uint8_t  pad1[6];
} xcb_dri3_buffers_from_pixmap_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_dri3_buffers_from_pixmap_reply_t *xcb_dri3_buffers_from_pixmap_reply(xcb_connection_t *conn, xcb_dri3_buffers_from_pixmap_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>uint32_t *xcb_dri3_buffers_from_pixmap_strides(const xcb_dri3_buffers_from_pixmap_request_t *reply);
int xcb_dri3_buffers_from_pixmap_strides_length(const xcb_dri3_buffers_from_pixmap_reply_t *reply);
xcb_generic_iterator_t xcb_dri3_buffers_from_pixmap_strides_end(const xcb_dri3_buffers_from_pixmap_reply_t *reply);
uint32_t *xcb_dri3_buffers_from_pixmap_offsets(const xcb_dri3_buffers_from_pixmap_request_t *reply);
int xcb_dri3_buffers_from_pixmap_offsets_length(const xcb_dri3_buffers_from_pixmap_reply_t *reply);
xcb_generic_iterator_t xcb_dri3_buffers_from_pixmap_offsets_end(const xcb_dri3_buffers_from_pixmap_reply_t *reply);
int32_t *xcb_dri3_buffers_from_pixmap_buffers(const xcb_dri3_buffers_from_pixmap_request_t *reply);
int xcb_dri3_buffers_from_pixmap_buffers_length(const xcb_dri3_buffers_from_pixmap_reply_t *reply);
xcb_generic_iterator_t xcb_dri3_buffers_from_pixmap_buffers_end(const xcb_dri3_buffers_from_pixmap_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>pixmap</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_DRI3_BUFFERS_FROM_PIXMAP</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>nfd</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>modifier</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>depth</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>bpp</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_dri3_buffers_from_pixmap_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_dri3_buffers_from_pixmap_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_dri3_buffers_from_pixmap_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from dri3.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
