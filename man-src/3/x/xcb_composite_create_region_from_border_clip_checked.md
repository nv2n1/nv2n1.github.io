---
title: "xcb_composite_create_region_from_border_clip_checked(3)"
name: "xcb_composite_create_region_from_border_clip_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_composite_create_region_from_border_clip_checked/"
description: "xcb_composite_create_region_from_border_clip -"
---

<p>xcb_composite_create_region_from_border_clip -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/composite.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_composite_create_region_from_border_clip(xcb_connection_t *conn, xcb_xfixes_region_t region, xcb_window_t window);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>region</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>window</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_composite_create_region_from_border_clip_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from composite.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
