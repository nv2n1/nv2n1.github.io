---
title: "xcb_sync_change_alarm_checked(3)"
name: "xcb_sync_change_alarm_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_sync_change_alarm_checked/"
description: "xcb_sync_change_alarm -"
---

<p>xcb_sync_change_alarm -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/sync.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_sync_change_alarm(xcb_connection_t *conn, xcb_sync_alarm_t id, uint32_t value_mask, const void *value_list);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>id</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>value_mask</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>value_list</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_sync_change_alarm_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from sync.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
