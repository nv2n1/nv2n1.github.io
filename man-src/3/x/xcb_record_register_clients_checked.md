---
title: "xcb_record_register_clients_checked(3)"
name: "xcb_record_register_clients_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_record_register_clients_checked/"
description: "xcb_record_register_clients -"
---

<p>xcb_record_register_clients -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/record.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_record_register_clients(xcb_connection_t *conn, xcb_record_context_t context, xcb_record_element_header_t element_header, uint32_t num_client_specs, uint32_t num_ranges, const xcb_record_client_spec_t *client_specs, const xcb_record_range_t *ranges);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>context</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>element_header</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_client_specs</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>num_ranges</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>client_specs</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>ranges</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_record_register_clients_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from record.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
