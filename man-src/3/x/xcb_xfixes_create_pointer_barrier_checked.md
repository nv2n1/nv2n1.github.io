---
title: "xcb_xfixes_create_pointer_barrier_checked(3)"
name: "xcb_xfixes_create_pointer_barrier_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xfixes_create_pointer_barrier_checked/"
description: "xcb_xfixes_create_pointer_barrier -"
---

<p>xcb_xfixes_create_pointer_barrier -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xfixes.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_xfixes_create_pointer_barrier(xcb_connection_t *conn, xcb_xfixes_barrier_t barrier, xcb_window_t window, uint16_t x1, uint16_t y1, uint16_t x2, uint16_t y2, uint32_t directions, uint16_t num_devices, const uint16_t *devices);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>barrier</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>window</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>x1</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>y1</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>x2</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>y2</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>directions</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_devices</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>devices</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_xfixes_create_pointer_barrier_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xfixes.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
