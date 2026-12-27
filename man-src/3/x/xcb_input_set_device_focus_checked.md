---
title: "xcb_input_set_device_focus_checked(3)"
name: "xcb_input_set_device_focus_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_input_set_device_focus_checked/"
description: "xcb_input_set_device_focus -"
---

<p>xcb_input_set_device_focus -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xinput.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_input_set_device_focus(xcb_connection_t *conn, xcb_window_t focus, xcb_timestamp_t time, uint8_t revert_to, uint8_t device_id);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>focus</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>time</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>revert_to</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>device_id</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_input_set_device_focus_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xinput.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
