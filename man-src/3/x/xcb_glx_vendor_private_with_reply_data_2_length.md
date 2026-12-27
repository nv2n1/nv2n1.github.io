---
title: "xcb_glx_vendor_private_with_reply_data_2_length(3)"
name: "xcb_glx_vendor_private_with_reply_data_2_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_glx_vendor_private_with_reply_data_2_length/"
description: "xcb_glx_vendor_private_with_reply -"
---

<p>xcb_glx_vendor_private_with_reply -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/glx.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_glx_vendor_private_with_reply_cookie_t xcb_glx_vendor_private_with_reply(xcb_connection_t *conn, uint32_t vendor_code, xcb_glx_context_tag_t context_tag, uint32_t data_len, const uint8_t *data);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_glx_vendor_private_with_reply_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint32_t retval;
    uint8_t  data1[24];
} xcb_glx_vendor_private_with_reply_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_glx_vendor_private_with_reply_reply_t *xcb_glx_vendor_private_with_reply_reply(xcb_connection_t *conn, xcb_glx_vendor_private_with_reply_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>uint8_t *xcb_glx_vendor_private_with_reply_data_2(const xcb_glx_vendor_private_with_reply_request_t *reply);
int xcb_glx_vendor_private_with_reply_data_2_length(const xcb_glx_vendor_private_with_reply_reply_t *reply);
xcb_generic_iterator_t xcb_glx_vendor_private_with_reply_data_2_end(const xcb_glx_vendor_private_with_reply_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>vendor_code</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>context_tag</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>data_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>data</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_GLX_VENDOR_PRIVATE_WITH_REPLY</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>retval</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>data1</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_glx_vendor_private_with_reply_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_glx_vendor_private_with_reply_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_glx_vendor_private_with_reply_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from glx.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
