---
title: "xcb_dbe_get_visual_info_supported_visuals_iterator(3)"
name: "xcb_dbe_get_visual_info_supported_visuals_iterator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_dbe_get_visual_info_supported_visuals_iterator/"
description: "xcb_dbe_get_visual_info – Requests visuals that support double buffering"
---

<p>xcb_dbe_get_visual_info – Requests visuals that support double buffering</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/dbe.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_dbe_get_visual_info_cookie_t xcb_dbe_get_visual_info(xcb_connection_t *conn, uint32_t n_drawables, const xcb_drawable_t *drawables);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_dbe_get_visual_info_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint32_t n_supported_visuals;
    uint8_t  pad1[20];
} xcb_dbe_get_visual_info_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_dbe_get_visual_info_reply_t *xcb_dbe_get_visual_info_reply(xcb_connection_t *conn, xcb_dbe_get_visual_info_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>int xcb_dbe_get_visual_info_supported_visuals_length(const xcb_dbe_get_visual_info_reply_t *reply);
xcb_dbe_visual_infos_iterator_t xcb_dbe_get_visual_info_supported_visuals_iterator(const xcb_dbe_get_visual_info_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>n_drawables</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>drawables</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_DBE_GET_VISUAL_INFO</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>n_supported_visuals</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_dbe_get_visual_info_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_dbe_get_visual_info_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_dbe_get_visual_info_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from dbe.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
