---
title: "xcb_input_get_extension_version_unchecked(3)"
name: "xcb_input_get_extension_version_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_input_get_extension_version_unchecked/"
description: "xcb_input_get_extension_version -"
---

<p>xcb_input_get_extension_version -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xinput.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_input_get_extension_version_cookie_t xcb_input_get_extension_version(xcb_connection_t *conn, uint16_t name_len, const char *name);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_input_get_extension_version_reply_t {
    uint8_t  response_type;
    uint8_t  xi_reply_type;
    uint16_t sequence;
    uint32_t length;
    uint16_t server_major;
    uint16_t server_minor;
    uint8_t  present;
    uint8_t  pad0[19];
} xcb_input_get_extension_version_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_input_get_extension_version_reply_t *xcb_input_get_extension_version_reply(xcb_connection_t *conn, xcb_input_get_extension_version_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>name_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>name</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_INPUT_GET_EXTENSION_VERSION</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>xi_reply_type</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>server_major</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>server_minor</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>present</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_input_get_extension_version_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_input_get_extension_version_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_input_get_extension_version_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xinput.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
