---
title: "xcb_randr_set_provider_output_source_checked(3)"
name: "xcb_randr_set_provider_output_source_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_randr_set_provider_output_source_checked/"
description: "xcb_randr_set_provider_output_source -"
---

<p>xcb_randr_set_provider_output_source -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/randr.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_randr_set_provider_output_source(xcb_connection_t *conn, xcb_randr_provider_t provider, xcb_randr_provider_t source_provider, xcb_timestamp_t config_timestamp);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>provider</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>source_provider</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>config_timestamp</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_randr_set_provider_output_source_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from randr.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
