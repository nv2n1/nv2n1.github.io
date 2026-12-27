---
title: "xcb_input_change_feedback_control_checked(3)"
name: "xcb_input_change_feedback_control_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_input_change_feedback_control_checked/"
description: "xcb_input_change_feedback_control -"
---

<p>xcb_input_change_feedback_control -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xinput.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_input_change_feedback_control(xcb_connection_t *conn, uint32_t mask, uint8_t device_id, uint8_t feedback_id, xcb_input_feedback_ctl_t *feedback);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>mask</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>device_id</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>feedback_id</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>feedback</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_input_change_feedback_control_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xinput.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
