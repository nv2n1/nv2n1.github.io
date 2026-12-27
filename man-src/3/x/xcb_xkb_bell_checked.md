---
title: "xcb_xkb_bell_checked(3)"
name: "xcb_xkb_bell_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xkb_bell_checked/"
description: "xcb_xkb_bell -"
---

<p>xcb_xkb_bell -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xkb.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_xkb_bell(xcb_connection_t *conn, xcb_xkb_device_spec_t deviceSpec, xcb_xkb_bell_class_spec_t bellClass, xcb_xkb_id_spec_t bellID, int8_t percent, uint8_t forceSound, uint8_t eventOnly, int16_t pitch, int16_t duration, xcb_atom_t name, xcb_window_t window);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>deviceSpec</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>bellClass</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>bellID</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>percent</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>forceSound</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>eventOnly</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>pitch</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>duration</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>name</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>window</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_xkb_bell_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xkb.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
