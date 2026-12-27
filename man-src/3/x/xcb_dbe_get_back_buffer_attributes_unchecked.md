---
title: "xcb_dbe_get_back_buffer_attributes_unchecked(3)"
name: "xcb_dbe_get_back_buffer_attributes_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_dbe_get_back_buffer_attributes_unchecked/"
description: "xcb_dbe_get_back_buffer_attributes – Gets back buffer attributes"
---

<p>xcb_dbe_get_back_buffer_attributes – Gets back buffer attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/dbe.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_dbe_get_back_buffer_attributes_cookie_t xcb_dbe_get_back_buffer_attributes(xcb_connection_t *conn, xcb_dbe_back_buffer_t buffer);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_dbe_get_back_buffer_attributes_reply_t {
    uint8_t                     response_type;
    uint8_t                     pad0;
    uint16_t                    sequence;
    uint32_t                    length;
    xcb_dbe_buffer_attributes_t attributes;
    uint8_t                     pad1[20];
} xcb_dbe_get_back_buffer_attributes_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_dbe_get_back_buffer_attributes_reply_t *xcb_dbe_get_back_buffer_attributes_reply(xcb_connection_t *conn, xcb_dbe_get_back_buffer_attributes_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>buffer</i></dt> 
<dd>The back buffer to query.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_DBE_GET_BACK_BUFFER_ATTRIBUTES</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>attributes</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns the attributes of the specified <i>buffer</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_dbe_get_back_buffer_attributes_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_dbe_get_back_buffer_attributes_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_dbe_get_back_buffer_attributes_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from dbe.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
