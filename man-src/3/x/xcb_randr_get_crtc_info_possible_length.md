---
title: "xcb_randr_get_crtc_info_possible_length(3)"
name: "xcb_randr_get_crtc_info_possible_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_randr_get_crtc_info_possible_length/"
description: "xcb_randr_get_crtc_info -"
---

<p>xcb_randr_get_crtc_info -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/randr.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_randr_get_crtc_info_cookie_t xcb_randr_get_crtc_info(xcb_connection_t *conn, xcb_randr_crtc_t crtc, xcb_timestamp_t config_timestamp);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_randr_get_crtc_info_reply_t {
    uint8_t          response_type;
    uint8_t          status;
    uint16_t         sequence;
    uint32_t         length;
    xcb_timestamp_t  timestamp;
    int16_t          x;
    int16_t          y;
    uint16_t         width;
    uint16_t         height;
    xcb_randr_mode_t mode;
    uint16_t         rotation;
    uint16_t         rotations;
    uint16_t         num_outputs;
    uint16_t         num_possible_outputs;
} xcb_randr_get_crtc_info_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_randr_get_crtc_info_reply_t *xcb_randr_get_crtc_info_reply(xcb_connection_t *conn, xcb_randr_get_crtc_info_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>xcb_randr_output_t *xcb_randr_get_crtc_info_outputs(const xcb_randr_get_crtc_info_request_t *reply);
int xcb_randr_get_crtc_info_outputs_length(const xcb_randr_get_crtc_info_reply_t *reply);
xcb_generic_iterator_t xcb_randr_get_crtc_info_outputs_end(const xcb_randr_get_crtc_info_reply_t *reply);
xcb_randr_output_t *xcb_randr_get_crtc_info_possible(const xcb_randr_get_crtc_info_request_t *reply);
int xcb_randr_get_crtc_info_possible_length(const xcb_randr_get_crtc_info_reply_t *reply);
xcb_generic_iterator_t xcb_randr_get_crtc_info_possible_end(const xcb_randr_get_crtc_info_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>crtc</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>config_timestamp</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_RANDR_GET_CRTC_INFO</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>status</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>timestamp</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>x</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>y</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mode</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>rotation</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>rotations</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_outputs</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_possible_outputs</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_randr_get_crtc_info_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_randr_get_crtc_info_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_randr_get_crtc_info_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from randr.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
