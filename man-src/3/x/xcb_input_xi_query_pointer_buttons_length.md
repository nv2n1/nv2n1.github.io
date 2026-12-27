---
title: "xcb_input_xi_query_pointer_buttons_length(3)"
name: "xcb_input_xi_query_pointer_buttons_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_input_xi_query_pointer_buttons_length/"
description: "xcb_input_xi_query_pointer -"
---

<p>xcb_input_xi_query_pointer -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xinput.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_input_xi_query_pointer_cookie_t xcb_input_xi_query_pointer(xcb_connection_t *conn, xcb_window_t window, xcb_input_device_id_t deviceid);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_input_xi_query_pointer_reply_t {
    uint8_t                   response_type;
    uint8_t                   pad0;
    uint16_t                  sequence;
    uint32_t                  length;
    xcb_window_t              root;
    xcb_window_t              child;
    xcb_input_fp1616_t        root_x;
    xcb_input_fp1616_t        root_y;
    xcb_input_fp1616_t        win_x;
    xcb_input_fp1616_t        win_y;
    uint8_t                   same_screen;
    uint8_t                   pad1;
    uint16_t                  buttons_len;
    xcb_input_modifier_info_t mods;
    xcb_input_group_info_t    group;
} xcb_input_xi_query_pointer_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_input_xi_query_pointer_reply_t *xcb_input_xi_query_pointer_reply(xcb_connection_t *conn, xcb_input_xi_query_pointer_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>uint32_t *xcb_input_xi_query_pointer_buttons(const xcb_input_xi_query_pointer_request_t *reply);
int xcb_input_xi_query_pointer_buttons_length(const xcb_input_xi_query_pointer_reply_t *reply);
xcb_generic_iterator_t xcb_input_xi_query_pointer_buttons_end(const xcb_input_xi_query_pointer_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>window</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>deviceid</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_INPUT_XI_QUERY_POINTER</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>root</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>child</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>root_x</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>root_y</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>win_x</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>win_y</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>same_screen</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>buttons_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mods</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>group</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_input_xi_query_pointer_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_input_xi_query_pointer_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_input_xi_query_pointer_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xinput.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
