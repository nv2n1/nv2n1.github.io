---
title: "xcb_shm_detach_checked(3)"
name: "xcb_shm_detach_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_shm_detach_checked/"
description: "xcb_shm_detach – Destroys the specified shared memory segment."
---

<p>xcb_shm_detach – Destroys the specified shared memory segment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/shm.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_shm_detach(xcb_connection_t *conn, xcb_shm_seg_t shmseg);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>shmseg</i></dt> 
<dd>The segment to be destroyed.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Destroys the specified shared memory segment. This will never fail unless the segment number is incorrect.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_shm_detach_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from shm.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
