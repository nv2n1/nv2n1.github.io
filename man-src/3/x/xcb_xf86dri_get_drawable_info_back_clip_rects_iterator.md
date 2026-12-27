---
title: "xcb_xf86dri_get_drawable_info_back_clip_rects_iterator(3)"
name: "xcb_xf86dri_get_drawable_info_back_clip_rects_iterator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xf86dri_get_drawable_info_back_clip_rects_iterator/"
description: "xcb_xf86dri_get_drawable_info -"
---

<p>xcb_xf86dri_get_drawable_info -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xf86dri.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_xf86dri_get_drawable_info_cookie_t xcb_xf86dri_get_drawable_info(xcb_connection_t *conn, uint32_t screen, uint32_t drawable);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_xf86dri_get_drawable_info_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint32_t drawable_table_index;
    uint32_t drawable_table_stamp;
    int16_t  drawable_origin_X;
    int16_t  drawable_origin_Y;
    int16_t  drawable_size_W;
    int16_t  drawable_size_H;
    uint32_t num_clip_rects;
    int16_t  back_x;
    int16_t  back_y;
    uint32_t num_back_clip_rects;
} xcb_xf86dri_get_drawable_info_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_xf86dri_get_drawable_info_reply_t *xcb_xf86dri_get_drawable_info_reply(xcb_connection_t *conn, xcb_xf86dri_get_drawable_info_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>xcb_xf86dri_drm_clip_rect_t *xcb_xf86dri_get_drawable_info_clip_rects(const xcb_xf86dri_get_drawable_info_request_t *reply);
int xcb_xf86dri_get_drawable_info_clip_rects_length(const xcb_xf86dri_get_drawable_info_reply_t *reply);
xcb_xf86dri_drm_clip_rect_iterator_t xcb_xf86dri_get_drawable_info_clip_rects_iterator(const xcb_xf86dri_get_drawable_info_reply_t *reply);
xcb_xf86dri_drm_clip_rect_t *xcb_xf86dri_get_drawable_info_back_clip_rects(const xcb_xf86dri_get_drawable_info_request_t *reply);
int xcb_xf86dri_get_drawable_info_back_clip_rects_length(const xcb_xf86dri_get_drawable_info_reply_t *reply);
xcb_xf86dri_drm_clip_rect_iterator_t xcb_xf86dri_get_drawable_info_back_clip_rects_iterator(const xcb_xf86dri_get_drawable_info_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>screen</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>drawable</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_XF86DRI_GET_DRAWABLE_INFO</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>drawable_table_index</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>drawable_table_stamp</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>drawable_origin_X</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>drawable_origin_Y</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>drawable_size_W</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>drawable_size_H</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_clip_rects</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>back_x</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>back_y</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_back_clip_rects</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_xf86dri_get_drawable_info_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_xf86dri_get_drawable_info_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_xf86dri_get_drawable_info_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xf86dri.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
