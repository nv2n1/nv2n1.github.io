---
title: "xcb_randr_set_crtc_transform_checked(3)"
name: "xcb_randr_set_crtc_transform_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_randr_set_crtc_transform_checked/"
description: "xcb_randr_set_crtc_transform -"
---

<p>xcb_randr_set_crtc_transform -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/randr.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_randr_set_crtc_transform(xcb_connection_t *conn, xcb_randr_crtc_t crtc, xcb_render_transform_t transform, uint16_t filter_len, const char *filter_name, uint32_t filter_params_len, const xcb_render_fixed_t *filter_params);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>crtc</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>transform</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>filter_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>filter_name</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>filter_params_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>filter_params</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_randr_set_crtc_transform_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from randr.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
