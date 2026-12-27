---
title: "xcb_free_gc_checked(3)"
name: "xcb_free_gc_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_free_gc_checked/"
description: "xcb_free_gc – Destroys a graphics context"
---

<p>xcb_free_gc – Destroys a graphics context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_free_gc(xcb_connection_t *conn, xcb_gcontext_t gc);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>gc</i></dt> 
<dd>The graphics context to destroy.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Destroys the specified <i>gc</i> and all associated storage.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_free_gc_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_g_context_error_t</i></dt> 
<dd>The specified graphics context does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
