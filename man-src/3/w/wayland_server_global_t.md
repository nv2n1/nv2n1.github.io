---
title: "wayland_server_global_t(3)"
name: "wayland_server_global_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_global_t/"
description: "wayland::server::global_t< resource >"
---

<p>wayland::server::global_t&lt; resource &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server.hpp&gt;</code></pre><p>Inherits wayland::server::global_base_t.</p><h3>Public Member Functions</h3><pre><code>global_t (display_t &amp;display, unsigned int version=resource::max_version)
std::function&lt; void(client_t, resource)&gt; &amp; on_bind ()
template&lt;typename resource&gt; bool has_interface ()</code></pre><h2>Detailed Description</h2> <h3>template&lt;class resource&gt;</h3>
<p>class wayland::server::global_t&lt; resource &gt;&quot;Global object.</p>

<p><b>Template Parameters</b></p>
<p><i>resource</i> Resource class whose interface shall be used</p>
<p>Definition at line <b>625</b> of file <b>wayland-server.hpp</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;class resource&gt; <b>wayland::server::global_t</b>&lt; resource &gt;::global_t (display_t &amp; display, unsigned int version = resource::max_version) [inline]</h3>
<p>Create a global object</p>

<p><b>Parameters</b></p>
<p><i>display</i> Parent display object
<br/>
<i>version</i> Interface version</p>
<p>Definition at line <b>650</b> of file <b>wayland-server.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename resource&gt; bool wayland::server::global_base_t::has_interface () [inline], [inherited]</h3>
<p>Check for specific interface.</p>

<p><b>Template Parameters</b></p>
<p><i>resource</i> Resource class for comparison</p>
<p><b>Returns</b></p>
<p>true if the global has the same interface as the resource class</p>
<p>Definition at line <b>614</b> of file <b>wayland-server.hpp</b>.</p> <h3>template&lt;class resource&gt; std::function&lt; void(client_t, resource)&gt; &amp; <b>wayland::server::global_t</b>&lt; resource &gt;::on_bind () [inline]</h3>
<p>Adds a listener for the bind signal.</p>

<p>When a client binds to a global object, registered listeners will be notified, carrying the client_t object and the new resource_t object.</p>
<p>Definition at line <b>661</b> of file <b>wayland-server.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
