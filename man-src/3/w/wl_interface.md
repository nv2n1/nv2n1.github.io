---
title: "wl_interface(3)"
name: "wl_interface"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_interface/"
description: "wl_interface"
---

<p>wl_interface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-util.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name int version int method_count const struct wl_message * methods int event_count const struct wl_message * events</p><h2>Detailed Description</h2>
<p>Protocol object interface</p>

<p>A <b>wl_interface</b> describes the API of a protocol object defined in the Wayland protocol specification. The protocol implementation uses a <b>wl_interface</b> within its marshalling machinery for encoding client requests.</p>

<p>The <b>name</b><b> of a </b><b>wl_interface</b><b> is the name of the corresponding protocol interface, and </b><b>version</b><b> represents the version of the interface. The members </b><b>method_count</b><b> and </b><b>event_count</b><b> represent the number of </b><b>methods</b><b> (requests) and </b><b>events</b><b> in the respective </b><b>wl_message</b><b> members.</b></p>

<p>For example, consider a protocol interface foo, marked as version 1, with two requests and one event.</p>

<pre>&lt;interface name=&quot;foo&quot; version=&quot;1&quot;&gt;
  &lt;request name=&quot;a&quot;&gt;&lt;/request&gt;
  &lt;request name=&quot;b&quot;&gt;&lt;/request&gt;
  &lt;event name=&quot;c&quot;&gt;&lt;/event&gt;
&lt;/interface&gt;</pre>
<p>Given two <b>wl_message</b> arrays foo_requests and foo_events, a <b>wl_interface</b> for foo might be:</p>

<pre>struct wl_interface foo_interface = {
        &quot;foo&quot;, 1,
        2, foo_requests,
        1, foo_events
};</pre>
<p><b>Note</b></p>
<p>The server side of the protocol may define interface <i>implementation types</i> that incorporate the term interface in their name. Take care to not confuse these server-side structs with a <b>wl_interface</b> variable whose name also ends in interface. For example, while the server may define a type struct wl_foo_interface, the client may define a struct <b>wl_interface</b> wl_foo_interface<b>.</b></p>
<p><b>See also</b></p>
<p><b>wl_message</b></p>
<p><b>wl_proxy</b></p>

<p>Interfaces</p>

<p>Versioning</p> <h2>Field Documentation</h2> <h3>int wl_interface::event_count</h3>
<p>Number of events</p> <h3>const struct <b>wl_message</b>* wl_interface::events</h3>
<p>Event signatures</p> <h3>int wl_interface::method_count</h3>
<p>Number of methods (requests)</p> <h3>const struct <b>wl_message</b>* wl_interface::methods</h3>
<p>Method (request) signatures</p> <h3>const char* wl_interface::name</h3>
<p>Interface name</p> <h3>int wl_interface::version</h3>
<p>Interface version</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
