---
title: "xcb_xvmc_create_context_priv_data_length(3)"
name: "xcb_xvmc_create_context_priv_data_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xvmc_create_context_priv_data_length/"
description: "xcb_xvmc_create_context -"
---

<p>xcb_xvmc_create_context -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xvmc.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_xvmc_create_context_cookie_t xcb_xvmc_create_context(xcb_connection_t *conn, xcb_xvmc_context_t context_id, xcb_xv_port_t port_id, xcb_xvmc_surface_t surface_id, uint16_t width, uint16_t height, uint32_t flags);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_xvmc_create_context_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint16_t width_actual;
    uint16_t height_actual;
    uint32_t flags_return;
    uint8_t  pad1[20];
} xcb_xvmc_create_context_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_xvmc_create_context_reply_t *xcb_xvmc_create_context_reply(xcb_connection_t *conn, xcb_xvmc_create_context_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>uint32_t *xcb_xvmc_create_context_priv_data(const xcb_xvmc_create_context_request_t *reply);
int xcb_xvmc_create_context_priv_data_length(const xcb_xvmc_create_context_reply_t *reply);
xcb_generic_iterator_t xcb_xvmc_create_context_priv_data_end(const xcb_xvmc_create_context_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>context_id</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>port_id</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>surface_id</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>flags</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_XVMC_CREATE_CONTEXT</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>width_actual</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>height_actual</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>flags_return</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_xvmc_create_context_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_xvmc_create_context_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_xvmc_create_context_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xvmc.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
