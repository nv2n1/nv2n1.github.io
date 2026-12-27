---
title: "xcb_present_pixmap_synced_checked(3)"
name: "xcb_present_pixmap_synced_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_present_pixmap_synced_checked/"
description: "xcb_present_pixmap_synced –"
---

<p>xcb_present_pixmap_synced –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/present.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_present_pixmap_synced(xcb_connection_t *conn, xcb_window_t window, xcb_pixmap_t pixmap, uint32_t serial, xcb_xfixes_region_t valid, xcb_xfixes_region_t update, int16_t x_off, int16_t y_off, xcb_randr_crtc_t target_crtc, xcb_dri3_syncobj_t acquire_syncobj, xcb_dri3_syncobj_t release_syncobj, uint64_t acquire_point, uint64_t release_point, uint32_t options, uint64_t target_msc, uint64_t divisor, uint64_t remainder, uint32_t notifies_len, const xcb_present_notify_t *notifies);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>window</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>pixmap</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>serial</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>valid</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>update</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>x_off</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>y_off</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>target_crtc</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>acquire_syncobj</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>release_syncobj</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>acquire_point</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>release_point</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>options</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>target_msc</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>divisor</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>remainder</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>notifies_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>notifies</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_present_pixmap_synced_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from present.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
