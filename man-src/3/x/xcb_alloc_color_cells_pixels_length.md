---
title: "xcb_alloc_color_cells_pixels_length(3)"
name: "xcb_alloc_color_cells_pixels_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_alloc_color_cells_pixels_length/"
description: "xcb_alloc_color_cells -"
---

<p>xcb_alloc_color_cells -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_alloc_color_cells_cookie_t xcb_alloc_color_cells(xcb_connection_t *conn, uint8_t contiguous, xcb_colormap_t cmap, uint16_t colors, uint16_t planes);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_alloc_color_cells_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint16_t pixels_len;
    uint16_t masks_len;
    uint8_t  pad1[20];
} xcb_alloc_color_cells_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_alloc_color_cells_reply_t *xcb_alloc_color_cells_reply(xcb_connection_t *conn, xcb_alloc_color_cells_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>uint32_t *xcb_alloc_color_cells_pixels(const xcb_alloc_color_cells_request_t *reply);
int xcb_alloc_color_cells_pixels_length(const xcb_alloc_color_cells_reply_t *reply);
xcb_generic_iterator_t xcb_alloc_color_cells_pixels_end(const xcb_alloc_color_cells_reply_t *reply);
uint32_t *xcb_alloc_color_cells_masks(const xcb_alloc_color_cells_request_t *reply);
int xcb_alloc_color_cells_masks_length(const xcb_alloc_color_cells_reply_t *reply);
xcb_generic_iterator_t xcb_alloc_color_cells_masks_end(const xcb_alloc_color_cells_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>contiguous</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>cmap</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>colors</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>planes</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_ALLOC_COLOR_CELLS</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>pixels_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>masks_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_alloc_color_cells_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_alloc_color_cells_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_alloc_color_cells_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
