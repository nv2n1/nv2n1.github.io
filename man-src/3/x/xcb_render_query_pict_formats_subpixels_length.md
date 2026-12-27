---
title: "xcb_render_query_pict_formats_subpixels_length(3)"
name: "xcb_render_query_pict_formats_subpixels_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_render_query_pict_formats_subpixels_length/"
description: "xcb_render_query_pict_formats -"
---

<p>xcb_render_query_pict_formats -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/render.h&gt;</code></pre><h3>Request function</h3><p>xcb_render_query_pict_formats_cookie_t xcb_render_query_pict_formats(xcb_connection_t *conn,</p><h3>Reply datastructure</h3><pre><code>typedef struct xcb_render_query_pict_formats_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint32_t num_formats;
    uint32_t num_screens;
    uint32_t num_depths;
    uint32_t num_visuals;
    uint32_t num_subpixel;
    uint8_t  pad1[4];
} xcb_render_query_pict_formats_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_render_query_pict_formats_reply_t *xcb_render_query_pict_formats_reply(xcb_connection_t *conn, xcb_render_query_pict_formats_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>xcb_render_pictforminfo_t *xcb_render_query_pict_formats_formats(const xcb_render_query_pict_formats_request_t *reply);
int xcb_render_query_pict_formats_formats_length(const xcb_render_query_pict_formats_reply_t *reply);
xcb_render_pictforminfo_iterator_t xcb_render_query_pict_formats_formats_iterator(const xcb_render_query_pict_formats_reply_t *reply);
int xcb_render_query_pict_formats_screens_length(const xcb_render_query_pict_formats_reply_t *reply);
xcb_render_pictscreen_iterator_t xcb_render_query_pict_formats_screens_iterator(const xcb_render_query_pict_formats_reply_t *reply);
uint32_t *xcb_render_query_pict_formats_subpixels(const xcb_render_query_pict_formats_request_t *reply);
int xcb_render_query_pict_formats_subpixels_length(const xcb_render_query_pict_formats_reply_t *reply);
xcb_generic_iterator_t xcb_render_query_pict_formats_subpixels_end(const xcb_render_query_pict_formats_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_RENDER_QUERY_PICT_FORMATS</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>num_formats</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_screens</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_depths</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_visuals</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_subpixel</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_render_query_pict_formats_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_render_query_pict_formats_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_render_query_pict_formats_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from render.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
