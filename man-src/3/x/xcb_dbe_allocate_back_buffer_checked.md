---
title: "xcb_dbe_allocate_back_buffer_checked(3)"
name: "xcb_dbe_allocate_back_buffer_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_dbe_allocate_back_buffer_checked/"
description: "xcb_dbe_allocate_back_buffer – Allocates a back buffer"
---

<p>xcb_dbe_allocate_back_buffer – Allocates a back buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/dbe.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_dbe_allocate_back_buffer(xcb_connection_t *conn, xcb_window_t window, xcb_dbe_back_buffer_t buffer, uint8_t swap_action);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>window</i></dt> 
<dd>The window to which to add the back buffer.</dd> 
<dt><i>buffer</i></dt> 
<dd>The buffer id to associate with the back buffer.</dd> 
<dt><i>swap_action</i></dt> 
<dd>The swap action most likely to be used to present this back buffer. This is only a hint, and does not preclude the use of other swap actions.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Associates <i>buffer</i> with the back buffer of <i>window</i>. Multiple ids may be associated with the back buffer, which is created by the first allocate call and destroyed by the last deallocate.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_dbe_allocate_back_buffer_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from dbe.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
