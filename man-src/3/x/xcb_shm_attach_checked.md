---
title: "xcb_shm_attach_checked(3)"
name: "xcb_shm_attach_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_shm_attach_checked/"
description: "xcb_shm_attach – Attach a System V shared memory segment."
---

<p>xcb_shm_attach – Attach a System V shared memory segment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/shm.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_shm_attach(xcb_connection_t *conn, xcb_shm_seg_t shmseg, uint32_t shmid, uint8_t read_only);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>shmseg</i></dt> 
<dd>A shared memory segment ID created with xcb_generate_id().</dd> 
<dt><i>shmid</i></dt> 
<dd>The System V shared memory segment the server should map.</dd> 
<dt><i>read_only</i></dt> 
<dd>True if the segment shall be mapped read only by the X11 server, otherwise false.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Attach a System V shared memory segment to the server. This will fail unless the server has permission to map the segment. The client may destroy the segment as soon as it receives a XCB_SHM_COMPLETION event with the shmseg value in this request and with the appropriate serial number.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_shm_attach_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from shm.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
