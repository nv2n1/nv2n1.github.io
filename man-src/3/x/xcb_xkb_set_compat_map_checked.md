---
title: "xcb_xkb_set_compat_map_checked(3)"
name: "xcb_xkb_set_compat_map_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xkb_set_compat_map_checked/"
description: "xcb_xkb_set_compat_map -"
---

<p>xcb_xkb_set_compat_map -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xkb.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_xkb_set_compat_map(xcb_connection_t *conn, xcb_xkb_device_spec_t deviceSpec, uint8_t recomputeActions, uint8_t truncateSI, uint8_t groups, uint16_t firstSI, uint16_t nSI, const xcb_xkb_sym_interpret_t *si, const xcb_xkb_mod_def_t *groupMaps);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>deviceSpec</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>recomputeActions</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>truncateSI</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>groups</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstSI</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nSI</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>si</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>groupMaps</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_xkb_set_compat_map_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xkb.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
