---
title: "xcb_shape_query_extents_unchecked(3)"
name: "xcb_shape_query_extents_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_shape_query_extents_unchecked/"
description: "xcb_shape_query_extents -"
---

<p>xcb_shape_query_extents -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/shape.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_shape_query_extents_cookie_t xcb_shape_query_extents(xcb_connection_t *conn, xcb_window_t destination_window);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_shape_query_extents_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint8_t  bounding_shaped;
    uint8_t  clip_shaped;
    uint8_t  pad1[2];
    int16_t  bounding_shape_extents_x;
    int16_t  bounding_shape_extents_y;
    uint16_t bounding_shape_extents_width;
    uint16_t bounding_shape_extents_height;
    int16_t  clip_shape_extents_x;
    int16_t  clip_shape_extents_y;
    uint16_t clip_shape_extents_width;
    uint16_t clip_shape_extents_height;
} xcb_shape_query_extents_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_shape_query_extents_reply_t *xcb_shape_query_extents_reply(xcb_connection_t *conn, xcb_shape_query_extents_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>destination_window</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_SHAPE_QUERY_EXTENTS</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>bounding_shaped</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>clip_shaped</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>bounding_shape_extents_x</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>bounding_shape_extents_y</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>bounding_shape_extents_width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>bounding_shape_extents_height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>clip_shape_extents_x</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>clip_shape_extents_y</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>clip_shape_extents_width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>clip_shape_extents_height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_shape_query_extents_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_shape_query_extents_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_shape_query_extents_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from shape.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
