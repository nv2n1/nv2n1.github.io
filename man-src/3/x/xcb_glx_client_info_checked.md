---
title: "xcb_glx_client_info_checked(3)"
name: "xcb_glx_client_info_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_glx_client_info_checked/"
description: "xcb_glx_client_info -"
---

<p>xcb_glx_client_info -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/glx.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_glx_client_info(xcb_connection_t *conn, uint32_t major_version, uint32_t minor_version, uint32_t str_len, const char *string);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>major_version</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>minor_version</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>str_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>string</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_glx_client_info_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from glx.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
