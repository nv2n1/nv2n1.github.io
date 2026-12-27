---
title: "xcb_dpms_disable_checked(3)"
name: "xcb_dpms_disable_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_dpms_disable_checked/"
description: "xcb_dpms_disable -"
---

<p>xcb_dpms_disable -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/dpms.h&gt;</code></pre><h3>Request function</h3><p>xcb_void_cookie_t xcb_dpms_disable(xcb_connection_t *conn,</p><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_dpms_disable_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from dpms.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
