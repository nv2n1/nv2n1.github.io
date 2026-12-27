---
title: "xcb_glx_get_tex_level_parameterfv_data_length(3)"
name: "xcb_glx_get_tex_level_parameterfv_data_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_glx_get_tex_level_parameterfv_data_length/"
description: "xcb_glx_get_tex_level_parameterfv -"
---

<p>xcb_glx_get_tex_level_parameterfv -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/glx.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_glx_get_tex_level_parameterfv_cookie_t xcb_glx_get_tex_level_parameterfv(xcb_connection_t *conn, xcb_glx_context_tag_t context_tag, uint32_t target, int32_t level, uint32_t pname);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_glx_get_tex_level_parameterfv_reply_t {
    uint8_t           response_type;
    uint8_t           pad0;
    uint16_t          sequence;
    uint32_t          length;
    uint8_t           pad1[4];
    uint32_t          n;
    xcb_glx_float32_t datum;
    uint8_t           pad2[12];
} xcb_glx_get_tex_level_parameterfv_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_glx_get_tex_level_parameterfv_reply_t *xcb_glx_get_tex_level_parameterfv_reply(xcb_connection_t *conn, xcb_glx_get_tex_level_parameterfv_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>xcb_glx_float32_t *xcb_glx_get_tex_level_parameterfv_data(const xcb_glx_get_tex_level_parameterfv_request_t *reply);
int xcb_glx_get_tex_level_parameterfv_data_length(const xcb_glx_get_tex_level_parameterfv_reply_t *reply);
xcb_generic_iterator_t xcb_glx_get_tex_level_parameterfv_data_end(const xcb_glx_get_tex_level_parameterfv_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>context_tag</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>target</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>level</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>pname</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_GLX_GET_TEX_LEVEL_PARAMETERFV</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>n</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>datum</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_glx_get_tex_level_parameterfv_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_glx_get_tex_level_parameterfv_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_glx_get_tex_level_parameterfv_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from glx.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
