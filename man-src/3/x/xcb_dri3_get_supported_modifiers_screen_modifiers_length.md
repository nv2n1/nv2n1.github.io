---
title: "xcb_dri3_get_supported_modifiers_screen_modifiers_length(3)"
name: "xcb_dri3_get_supported_modifiers_screen_modifiers_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_dri3_get_supported_modifiers_screen_modifiers_length/"
description: "xcb_dri3_get_supported_modifiers –"
---

<p>xcb_dri3_get_supported_modifiers –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/dri3.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_dri3_get_supported_modifiers_cookie_t xcb_dri3_get_supported_modifiers(xcb_connection_t *conn, uint32_t window, uint8_t depth, uint8_t bpp);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_dri3_get_supported_modifiers_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint32_t num_window_modifiers;
    uint32_t num_screen_modifiers;
    uint8_t  pad1[16];
} xcb_dri3_get_supported_modifiers_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_dri3_get_supported_modifiers_reply_t *xcb_dri3_get_supported_modifiers_reply(xcb_connection_t *conn, xcb_dri3_get_supported_modifiers_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>uint64_t *xcb_dri3_get_supported_modifiers_window_modifiers(const xcb_dri3_get_supported_modifiers_request_t *reply);
int xcb_dri3_get_supported_modifiers_window_modifiers_length(const xcb_dri3_get_supported_modifiers_reply_t *reply);
xcb_generic_iterator_t xcb_dri3_get_supported_modifiers_window_modifiers_end(const xcb_dri3_get_supported_modifiers_reply_t *reply);
uint64_t *xcb_dri3_get_supported_modifiers_screen_modifiers(const xcb_dri3_get_supported_modifiers_request_t *reply);
int xcb_dri3_get_supported_modifiers_screen_modifiers_length(const xcb_dri3_get_supported_modifiers_reply_t *reply);
xcb_generic_iterator_t xcb_dri3_get_supported_modifiers_screen_modifiers_end(const xcb_dri3_get_supported_modifiers_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>window</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>depth</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>bpp</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_DRI3_GET_SUPPORTED_MODIFIERS</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>num_window_modifiers</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_screen_modifiers</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_dri3_get_supported_modifiers_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_dri3_get_supported_modifiers_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_dri3_get_supported_modifiers_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from dri3.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
