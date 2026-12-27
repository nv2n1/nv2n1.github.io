---
title: "xcb_x_print_print_get_page_dimensions_unchecked(3)"
name: "xcb_x_print_print_get_page_dimensions_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_x_print_print_get_page_dimensions_unchecked/"
description: "xcb_x_print_print_get_page_dimensions -"
---

<p>xcb_x_print_print_get_page_dimensions -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xprint.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_x_print_print_get_page_dimensions_cookie_t xcb_x_print_print_get_page_dimensions(xcb_connection_t *conn, xcb_x_print_pcontext_t context);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_x_print_print_get_page_dimensions_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint16_t width;
    uint16_t height;
    uint16_t offset_x;
    uint16_t offset_y;
    uint16_t reproducible_width;
    uint16_t reproducible_height;
} xcb_x_print_print_get_page_dimensions_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_x_print_print_get_page_dimensions_reply_t *xcb_x_print_print_get_page_dimensions_reply(xcb_connection_t *conn, xcb_x_print_print_get_page_dimensions_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>context</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_X_PRINT_PRINT_GET_PAGE_DIMENSIONS</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>offset_x</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>offset_y</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>reproducible_width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>reproducible_height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_x_print_print_get_page_dimensions_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_x_print_print_get_page_dimensions_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_x_print_print_get_page_dimensions_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xprint.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
