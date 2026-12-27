---
title: "xcb_store_named_color_checked(3)"
name: "xcb_store_named_color_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_store_named_color_checked/"
description: "xcb_store_named_color -"
---

<p>xcb_store_named_color -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_store_named_color(xcb_connection_t *conn, uint8_t flags, xcb_colormap_t cmap, uint32_t pixel, uint16_t name_len, const char *name);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>flags</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>cmap</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>pixel</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>name_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>name</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_store_named_color_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
