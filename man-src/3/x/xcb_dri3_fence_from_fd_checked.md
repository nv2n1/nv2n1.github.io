---
title: "xcb_dri3_fence_from_fd_checked(3)"
name: "xcb_dri3_fence_from_fd_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_dri3_fence_from_fd_checked/"
description: "xcb_dri3_fence_from_fd -"
---

<p>xcb_dri3_fence_from_fd -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/dri3.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_dri3_fence_from_fd(xcb_connection_t *conn, xcb_drawable_t drawable, uint32_t fence, uint8_t initially_triggered, int32_t fence_fd);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>drawable</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>fence</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>initially_triggered</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>fence_fd</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_dri3_fence_from_fd_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from dri3.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
