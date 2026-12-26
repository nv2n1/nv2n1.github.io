---
title: "xcb_glx_copy_context_checked(3)"
name: "xcb_glx_copy_context_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_glx_copy_context_checked/"
description: "xcb_glx_copy_context -"
---

<p>xcb_glx_copy_context -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/glx.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_glx_copy_context(xcb_connection_t *conn, xcb_glx_context_t src, xcb_glx_context_t dest, uint32_t mask, xcb_glx_context_tag_t src_context_tag);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>src</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>dest</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mask</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>src_context_tag</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_glx_copy_context_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from glx.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
