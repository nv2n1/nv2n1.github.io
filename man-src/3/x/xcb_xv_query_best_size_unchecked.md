---
title: "xcb_xv_query_best_size_unchecked(3)"
name: "xcb_xv_query_best_size_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xv_query_best_size_unchecked/"
description: "xcb_xv_query_best_size -"
---

<p>xcb_xv_query_best_size -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xv.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_xv_query_best_size_cookie_t xcb_xv_query_best_size(xcb_connection_t *conn, xcb_xv_port_t port, uint16_t vid_w, uint16_t vid_h, uint16_t drw_w, uint16_t drw_h, uint8_t motion);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_xv_query_best_size_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint16_t actual_width;
    uint16_t actual_height;
} xcb_xv_query_best_size_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_xv_query_best_size_reply_t *xcb_xv_query_best_size_reply(xcb_connection_t *conn, xcb_xv_query_best_size_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>port</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>vid_w</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>vid_h</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>drw_w</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>drw_h</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>motion</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_XV_QUERY_BEST_SIZE</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>actual_width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>actual_height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_xv_query_best_size_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_xv_query_best_size_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_xv_query_best_size_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xv.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
