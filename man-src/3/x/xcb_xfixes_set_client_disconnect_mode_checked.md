---
title: "xcb_xfixes_set_client_disconnect_mode_checked(3)"
name: "xcb_xfixes_set_client_disconnect_mode_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xfixes_set_client_disconnect_mode_checked/"
description: "xcb_xfixes_set_client_disconnect_mode – Sets the disconnect mode for the client."
---

<p>xcb_xfixes_set_client_disconnect_mode – Sets the disconnect mode for the client.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xfixes.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_xfixes_set_client_disconnect_mode(xcb_connection_t *conn, uint32_t disconnect_mode);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>disconnect_mode</i></dt> 
<dd>The new disconnect mode.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_xfixes_set_client_disconnect_mode_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xfixes.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
