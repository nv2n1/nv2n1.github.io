---
title: "xcb_glx_set_client_info_2arb_checked(3)"
name: "xcb_glx_set_client_info_2arb_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_glx_set_client_info_2arb_checked/"
description: "xcb_glx_set_client_info_2arb -"
---

<p>xcb_glx_set_client_info_2arb -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/glx.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_glx_set_client_info_2arb(xcb_connection_t *conn, uint32_t major_version, uint32_t minor_version, uint32_t num_versions, uint32_t gl_str_len, uint32_t glx_str_len, const uint32_t *gl_versions, const char *gl_extension_string, const char *glx_extension_string);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>major_version</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>minor_version</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_versions</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>gl_str_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>glx_str_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>gl_versions</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>gl_extension_string</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>glx_extension_string</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_glx_set_client_info_2arb_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from glx.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
