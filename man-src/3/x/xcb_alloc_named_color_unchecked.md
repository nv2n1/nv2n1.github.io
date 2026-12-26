---
title: "xcb_alloc_named_color_unchecked(3)"
name: "xcb_alloc_named_color_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_alloc_named_color_unchecked/"
description: "xcb_alloc_named_color -"
---

<p>xcb_alloc_named_color -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_alloc_named_color_cookie_t xcb_alloc_named_color(xcb_connection_t *conn, xcb_colormap_t cmap, uint16_t name_len, const char *name);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_alloc_named_color_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint32_t pixel;
    uint16_t exact_red;
    uint16_t exact_green;
    uint16_t exact_blue;
    uint16_t visual_red;
    uint16_t visual_green;
    uint16_t visual_blue;
} xcb_alloc_named_color_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_alloc_named_color_reply_t *xcb_alloc_named_color_reply(xcb_connection_t *conn, xcb_alloc_named_color_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>cmap</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>name_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>name</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_ALLOC_NAMED_COLOR</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>pixel</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>exact_red</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>exact_green</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>exact_blue</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>visual_red</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>visual_green</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>visual_blue</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_alloc_named_color_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_alloc_named_color_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_alloc_named_color_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
