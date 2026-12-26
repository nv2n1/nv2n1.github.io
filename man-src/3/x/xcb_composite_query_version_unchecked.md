---
title: "xcb_composite_query_version_unchecked(3)"
name: "xcb_composite_query_version_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_composite_query_version_unchecked/"
description: "xcb_composite_query_version – Negotiate the version of Composite"
---

<p>xcb_composite_query_version – Negotiate the version of Composite</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/composite.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_composite_query_version_cookie_t xcb_composite_query_version(xcb_connection_t *conn, uint32_t client_major_version, uint32_t client_minor_version);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_composite_query_version_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint32_t major_version;
    uint32_t minor_version;
    uint8_t  pad1[16];
} xcb_composite_query_version_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_composite_query_version_reply_t *xcb_composite_query_version_reply(xcb_connection_t *conn, xcb_composite_query_version_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>client_major_version</i></dt> 
<dd>The major version supported by the client.</dd> 
<dt><i>client_minor_version</i></dt> 
<dd>The minor version supported by the client.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_COMPOSITE_QUERY_VERSION</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>major_version</i></dt> 
<dd>The major version chosen by the server.</dd> 
<dt><i>minor_version</i></dt> 
<dd>The minor version chosen by the server.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This negotiates the version of the Composite extension. It must be precede all other requests using Composite. Failure to do so will cause a BadRequest error.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_composite_query_version_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_composite_query_version_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_composite_query_version_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from composite.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
