---
title: "xcb_dbe_swap_buffers_checked(3)"
name: "xcb_dbe_swap_buffers_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_dbe_swap_buffers_checked/"
description: "xcb_dbe_swap_buffers – Swaps front and back buffers"
---

<p>xcb_dbe_swap_buffers – Swaps front and back buffers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/dbe.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_dbe_swap_buffers(xcb_connection_t *conn, uint32_t n_actions, const xcb_dbe_swap_info_t *actions);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>n_actions</i></dt> 
<dd>Number of swap actions in <i>actions</i>.</dd> 
<dt><i>actions</i></dt> 
<dd>List of windows on which to swap buffers.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Swaps the front and back buffers on the specified windows. The front and back buffers retain their ids, so that the window id continues to refer to the front buffer, while the back buffer id created by this extension continues to refer to the back buffer. Back buffer contents is moved to the front buffer. Back buffer contents after the operation depends on the given swap action. The optimal swap action depends on how each frame is rendered. For example, if the buffer is cleared and fully overwritten on every frame, the &quot;untouched&quot; action, which throws away the buffer contents, would provide the best performance. To eliminate visual artifacts, the swap will occure during the monitor VSync, if the X server supports detecting it.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_dbe_swap_buffers_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from dbe.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
