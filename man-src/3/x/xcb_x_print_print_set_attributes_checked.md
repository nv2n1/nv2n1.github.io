---
title: "xcb_x_print_print_set_attributes_checked(3)"
name: "xcb_x_print_print_set_attributes_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_x_print_print_set_attributes_checked/"
description: "xcb_x_print_print_set_attributes -"
---

<p>xcb_x_print_print_set_attributes -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xprint.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_x_print_print_set_attributes(xcb_connection_t *conn, xcb_x_print_pcontext_t context, uint32_t stringLen, uint8_t pool, uint8_t rule, uint32_t attributes_len, const xcb_x_print_string8_t *attributes);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>context</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>stringLen</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>pool</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>rule</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>attributes_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>attributes</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_x_print_print_set_attributes_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xprint.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
