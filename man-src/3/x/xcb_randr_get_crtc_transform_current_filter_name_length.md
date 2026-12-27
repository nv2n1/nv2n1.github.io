---
title: "xcb_randr_get_crtc_transform_current_filter_name_length(3)"
name: "xcb_randr_get_crtc_transform_current_filter_name_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_randr_get_crtc_transform_current_filter_name_length/"
description: "xcb_randr_get_crtc_transform -"
---

<p>xcb_randr_get_crtc_transform -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/randr.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_randr_get_crtc_transform_cookie_t xcb_randr_get_crtc_transform(xcb_connection_t *conn, xcb_randr_crtc_t crtc);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_randr_get_crtc_transform_reply_t {
    uint8_t                response_type;
    uint8_t                pad0;
    uint16_t               sequence;
    uint32_t               length;
    xcb_render_transform_t pending_transform;
    uint8_t                has_transforms;
    uint8_t                pad1[3];
    xcb_render_transform_t current_transform;
    uint8_t                pad2[4];
    uint16_t               pending_len;
    uint16_t               pending_nparams;
    uint16_t               current_len;
    uint16_t               current_nparams;
} xcb_randr_get_crtc_transform_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_randr_get_crtc_transform_reply_t *xcb_randr_get_crtc_transform_reply(xcb_connection_t *conn, xcb_randr_get_crtc_transform_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>char *xcb_randr_get_crtc_transform_pending_filter_name(const xcb_randr_get_crtc_transform_request_t *reply);
int xcb_randr_get_crtc_transform_pending_filter_name_length(const xcb_randr_get_crtc_transform_reply_t *reply);
xcb_generic_iterator_t xcb_randr_get_crtc_transform_pending_filter_name_end(const xcb_randr_get_crtc_transform_reply_t *reply); uint8_t *xcb_randr_get_crtc_transform_pad_3 (const xcb_randr_get_crtc_transform_request_t *reply)
xcb_render_fixed_t *xcb_randr_get_crtc_transform_pending_params(const xcb_randr_get_crtc_transform_request_t *reply);
int xcb_randr_get_crtc_transform_pending_params_length(const xcb_randr_get_crtc_transform_reply_t *reply);
xcb_generic_iterator_t xcb_randr_get_crtc_transform_pending_params_end(const xcb_randr_get_crtc_transform_reply_t *reply);
char *xcb_randr_get_crtc_transform_current_filter_name(const xcb_randr_get_crtc_transform_request_t *reply);
int xcb_randr_get_crtc_transform_current_filter_name_length(const xcb_randr_get_crtc_transform_reply_t *reply);
xcb_generic_iterator_t xcb_randr_get_crtc_transform_current_filter_name_end(const xcb_randr_get_crtc_transform_reply_t *reply); uint8_t *xcb_randr_get_crtc_transform_pad_4 (const xcb_randr_get_crtc_transform_request_t *reply)
xcb_render_fixed_t *xcb_randr_get_crtc_transform_current_params(const xcb_randr_get_crtc_transform_request_t *reply);
int xcb_randr_get_crtc_transform_current_params_length(const xcb_randr_get_crtc_transform_reply_t *reply);
xcb_generic_iterator_t xcb_randr_get_crtc_transform_current_params_end(const xcb_randr_get_crtc_transform_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>crtc</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_RANDR_GET_CRTC_TRANSFORM</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>pending_transform</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>has_transforms</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>current_transform</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>pending_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>pending_nparams</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>current_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>current_nparams</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_randr_get_crtc_transform_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_randr_get_crtc_transform_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_randr_get_crtc_transform_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from randr.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
