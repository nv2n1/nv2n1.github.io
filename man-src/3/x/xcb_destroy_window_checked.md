---
title: "xcb_destroy_window_checked(3)"
name: "xcb_destroy_window_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_destroy_window_checked/"
description: "xcb_destroy_window – Destroys a window"
---

<p>xcb_destroy_window – Destroys a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_destroy_window(xcb_connection_t *conn, xcb_window_t window);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>window</i></dt> 
<dd>The window to destroy.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Destroys the specified window and all of its subwindows. A DestroyNotify event is generated for each destroyed window (a DestroyNotify event is first generated for any given window's inferiors). If the window was mapped, it will be automatically unmapped before destroying.</p>
<p>Calling DestroyWindow on the root window will do nothing.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_destroy_window_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_window_error_t</i></dt> 
<dd>The specified window does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3), <b><a href="/docs/linux/man/3-xcb_destroy_notify_event_t/">xcb_destroy_notify_event_t</a></b>(3), <b><a href="/docs/linux/man/3-xcb_map_window/">xcb_map_window</a></b>(3), <b><a href="/docs/linux/man/3-xcb_unmap_window/">xcb_unmap_window</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
