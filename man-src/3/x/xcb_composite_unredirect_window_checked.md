---
title: "xcb_composite_unredirect_window_checked(3)"
name: "xcb_composite_unredirect_window_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_composite_unredirect_window_checked/"
description: "xcb_composite_unredirect_window – Terminate redirection of the specified window."
---

<p>xcb_composite_unredirect_window – Terminate redirection of the specified window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/composite.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_composite_unredirect_window(xcb_connection_t *conn, xcb_window_t window, uint8_t update);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>window</i></dt> 
<dd>The window to terminate redirection of. Must be redirected by the 	current client, or a Value error results.</dd> 
<dt><i>update</i></dt> 
<dd>The update type passed to RedirectWindows. If this does not match the previously requested update type, a Value error results.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Redirection of the specified window will be terminated. This cannot be 	used if the window was redirected with RedirectSubwindows.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_composite_unredirect_window_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from composite.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
