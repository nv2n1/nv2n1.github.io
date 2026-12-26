---
title: "xcb_circulate_window_checked(3)"
name: "xcb_circulate_window_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_circulate_window_checked/"
description: "xcb_circulate_window – Change window stacking order"
---

<p>xcb_circulate_window – Change window stacking order</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_circulate_window(xcb_connection_t *conn, uint8_t direction, xcb_window_t window);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>direction</i></dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt><i>XCB_CIRCULATE_RAISE_LOWEST</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_CIRCULATE_LOWER_HIGHEST</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> 
 <dl> 
<dt><i>window</i></dt> 
<dd>The window to raise/lower (depending on <i>direction</i>).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If <i>direction</i> is <i>XCB_CIRCULATE_RAISE_LOWEST</i>, the lowest mapped child (if any) will be raised to the top of the stack.</p>
<p>If <i>direction</i> is <i>XCB_CIRCULATE_LOWER_HIGHEST</i>, the highest mapped child will be lowered to the bottom of the stack.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_circulate_window_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_value_error_t</i></dt> 
<dd>The specified <i>direction</i> is invalid.</dd> 
<dt><i>xcb_window_error_t</i></dt> 
<dd>The specified <i>window</i> does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
