---
title: "xcb_kill_client_checked(3)"
name: "xcb_kill_client_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_kill_client_checked/"
description: "xcb_kill_client – kills a client"
---

<p>xcb_kill_client – kills a client</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_kill_client(xcb_connection_t *conn, uint32_t resource);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>resource</i></dt> 
<dd>Any resource belonging to the client (for example a Window), used to identify the client connection. <p>The special value of <i>XCB_KILL_ALL_TEMPORARY</i>, the resources of all clients that have terminated in <i>RetainTemporary</i> (TODO) are destroyed.</p> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>Forces a close down of the client that created the specified <i>resource</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_kill_client_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_value_error_t</i></dt> 
<dd>The specified <i>resource</i> does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3), <b><a href="/docs/linux/man/1-xkill/">xkill</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
