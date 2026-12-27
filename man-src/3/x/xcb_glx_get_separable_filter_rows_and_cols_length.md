---
title: "xcb_glx_get_separable_filter_rows_and_cols_length(3)"
name: "xcb_glx_get_separable_filter_rows_and_cols_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_glx_get_separable_filter_rows_and_cols_length/"
description: "xcb_glx_get_separable_filter -"
---

<p>xcb_glx_get_separable_filter -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/glx.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_glx_get_separable_filter_cookie_t xcb_glx_get_separable_filter(xcb_connection_t *conn, xcb_glx_context_tag_t context_tag, uint32_t target, uint32_t format, uint32_t type, uint8_t swap_bytes);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_glx_get_separable_filter_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint8_t  pad1[8];
    int32_t  row_w;
    int32_t  col_h;
    uint8_t  pad2[8];
} xcb_glx_get_separable_filter_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_glx_get_separable_filter_reply_t *xcb_glx_get_separable_filter_reply(xcb_connection_t *conn, xcb_glx_get_separable_filter_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>uint8_t *xcb_glx_get_separable_filter_rows_and_cols(const xcb_glx_get_separable_filter_request_t *reply);
int xcb_glx_get_separable_filter_rows_and_cols_length(const xcb_glx_get_separable_filter_reply_t *reply);
xcb_generic_iterator_t xcb_glx_get_separable_filter_rows_and_cols_end(const xcb_glx_get_separable_filter_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>context_tag</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>target</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>format</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>type</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>swap_bytes</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_GLX_GET_SEPARABLE_FILTER</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>row_w</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>col_h</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_glx_get_separable_filter_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_glx_get_separable_filter_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_glx_get_separable_filter_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from glx.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
