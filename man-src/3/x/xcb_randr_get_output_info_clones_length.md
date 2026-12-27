---
title: "xcb_randr_get_output_info_clones_length(3)"
name: "xcb_randr_get_output_info_clones_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_randr_get_output_info_clones_length/"
description: "xcb_randr_get_output_info -"
---

<p>xcb_randr_get_output_info -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/randr.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_randr_get_output_info_cookie_t xcb_randr_get_output_info(xcb_connection_t *conn, xcb_randr_output_t output, xcb_timestamp_t config_timestamp);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_randr_get_output_info_reply_t {
    uint8_t          response_type;
    uint8_t          status;
    uint16_t         sequence;
    uint32_t         length;
    xcb_timestamp_t  timestamp;
    xcb_randr_crtc_t crtc;
    uint32_t         mm_width;
    uint32_t         mm_height;
    uint8_t          connection;
    uint8_t          subpixel_order;
    uint16_t         num_crtcs;
    uint16_t         num_modes;
    uint16_t         num_preferred;
    uint16_t         num_clones;
    uint16_t         name_len;
} xcb_randr_get_output_info_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_randr_get_output_info_reply_t *xcb_randr_get_output_info_reply(xcb_connection_t *conn, xcb_randr_get_output_info_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>xcb_randr_crtc_t *xcb_randr_get_output_info_crtcs(const xcb_randr_get_output_info_request_t *reply);
int xcb_randr_get_output_info_crtcs_length(const xcb_randr_get_output_info_reply_t *reply);
xcb_generic_iterator_t xcb_randr_get_output_info_crtcs_end(const xcb_randr_get_output_info_reply_t *reply);
xcb_randr_mode_t *xcb_randr_get_output_info_modes(const xcb_randr_get_output_info_request_t *reply);
int xcb_randr_get_output_info_modes_length(const xcb_randr_get_output_info_reply_t *reply);
xcb_generic_iterator_t xcb_randr_get_output_info_modes_end(const xcb_randr_get_output_info_reply_t *reply);
xcb_randr_output_t *xcb_randr_get_output_info_clones(const xcb_randr_get_output_info_request_t *reply);
int xcb_randr_get_output_info_clones_length(const xcb_randr_get_output_info_reply_t *reply);
xcb_generic_iterator_t xcb_randr_get_output_info_clones_end(const xcb_randr_get_output_info_reply_t *reply);
uint8_t *xcb_randr_get_output_info_name(const xcb_randr_get_output_info_request_t *reply);
int xcb_randr_get_output_info_name_length(const xcb_randr_get_output_info_reply_t *reply);
xcb_generic_iterator_t xcb_randr_get_output_info_name_end(const xcb_randr_get_output_info_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>output</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>config_timestamp</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_RANDR_GET_OUTPUT_INFO</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>status</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>timestamp</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>crtc</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mm_width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mm_height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>connection</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>subpixel_order</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_crtcs</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_modes</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_preferred</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_clones</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>name_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_randr_get_output_info_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_randr_get_output_info_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_randr_get_output_info_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from randr.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
