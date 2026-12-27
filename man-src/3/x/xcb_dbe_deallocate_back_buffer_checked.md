---
title: "xcb_dbe_deallocate_back_buffer_checked(3)"
name: "xcb_dbe_deallocate_back_buffer_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_dbe_deallocate_back_buffer_checked/"
description: "xcb_dbe_deallocate_back_buffer – Deallocates a back buffer"
---

<p>xcb_dbe_deallocate_back_buffer – Deallocates a back buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/dbe.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_dbe_deallocate_back_buffer(xcb_connection_t *conn, xcb_dbe_back_buffer_t buffer);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>buffer</i></dt> 
<dd>The back buffer to deallocate.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Deallocates the given <i>buffer</i>. If <i>buffer</i> is an invalid id, a <i>BadBuffer</i> error is returned. Because a window may have allocated multiple back buffer ids, the back buffer itself is not deleted until all these ids are deallocated by this call.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_dbe_deallocate_back_buffer_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from dbe.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
