---
title: "xcb_change_save_set_checked(3)"
name: "xcb_change_save_set_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_change_save_set_checked/"
description: "xcb_change_save_set – Changes a client's save set"
---

<p>xcb_change_save_set – Changes a client's save set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_change_save_set(xcb_connection_t *conn, uint8_t mode, xcb_window_t window);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>mode</i></dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt><i>XCB_SET_MODE_INSERT</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_SET_MODE_DELETE</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <p>Insert to add the specified window to the save set or Delete to delete it from the save set.</p> <dl> 
<dt><i>window</i></dt> 
<dd>The window to add or delete to/from your save set.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>TODO: explain what the save set is for.</p>
<p>This function either adds or removes the specified window to the client's (your application's) save set.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_change_save_set_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_match_error_t</i></dt> 
<dd>You created the specified window. This does not make sense, you can only add windows created by other clients to your save set.</dd> 
<dt><i>xcb_value_error_t</i></dt> 
<dd>You specified an invalid mode.</dd> 
<dt><i>xcb_window_error_t</i></dt> 
<dd>The specified window does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3), <b><a href="/docs/linux/man/3-xcb_reparent_window/">xcb_reparent_window</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
