---
title: "xcb_xf86dri_get_client_driver_name_client_driver_name_length(3)"
name: "xcb_xf86dri_get_client_driver_name_client_driver_name_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xf86dri_get_client_driver_name_client_driver_name_length/"
description: "xcb_xf86dri_get_client_driver_name -"
---

<p>xcb_xf86dri_get_client_driver_name -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xf86dri.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_xf86dri_get_client_driver_name_cookie_t xcb_xf86dri_get_client_driver_name(xcb_connection_t *conn, uint32_t screen);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_xf86dri_get_client_driver_name_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint32_t client_driver_major_version;
    uint32_t client_driver_minor_version;
    uint32_t client_driver_patch_version;
    uint32_t client_driver_name_len;
    uint8_t  pad1[8];
} xcb_xf86dri_get_client_driver_name_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_xf86dri_get_client_driver_name_reply_t *xcb_xf86dri_get_client_driver_name_reply(xcb_connection_t *conn, xcb_xf86dri_get_client_driver_name_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>char *xcb_xf86dri_get_client_driver_name_client_driver_name(const xcb_xf86dri_get_client_driver_name_request_t *reply);
int xcb_xf86dri_get_client_driver_name_client_driver_name_length(const xcb_xf86dri_get_client_driver_name_reply_t *reply);
xcb_generic_iterator_t xcb_xf86dri_get_client_driver_name_client_driver_name_end(const xcb_xf86dri_get_client_driver_name_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>screen</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_XF86DRI_GET_CLIENT_DRIVER_NAME</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>client_driver_major_version</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>client_driver_minor_version</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>client_driver_patch_version</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>client_driver_name_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_xf86dri_get_client_driver_name_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_xf86dri_get_client_driver_name_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_xf86dri_get_client_driver_name_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xf86dri.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
