---
title: "xcb_randr_get_panning_unchecked(3)"
name: "xcb_randr_get_panning_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_randr_get_panning_unchecked/"
description: "xcb_randr_get_panning -"
---

<p>xcb_randr_get_panning -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/randr.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_randr_get_panning_cookie_t xcb_randr_get_panning(xcb_connection_t *conn, xcb_randr_crtc_t crtc);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_randr_get_panning_reply_t {
    uint8_t         response_type;
    uint8_t         status;
    uint16_t        sequence;
    uint32_t        length;
    xcb_timestamp_t timestamp;
    uint16_t        left;
    uint16_t        top;
    uint16_t        width;
    uint16_t        height;
    uint16_t        track_left;
    uint16_t        track_top;
    uint16_t        track_width;
    uint16_t        track_height;
    int16_t         border_left;
    int16_t         border_top;
    int16_t         border_right;
    int16_t         border_bottom;
} xcb_randr_get_panning_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_randr_get_panning_reply_t *xcb_randr_get_panning_reply(xcb_connection_t *conn, xcb_randr_get_panning_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>crtc</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_RANDR_GET_PANNING</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>status</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>timestamp</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>left</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>top</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>track_left</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>track_top</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>track_width</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>track_height</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>border_left</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>border_top</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>border_right</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>border_bottom</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_randr_get_panning_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_randr_get_panning_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_randr_get_panning_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from randr.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
