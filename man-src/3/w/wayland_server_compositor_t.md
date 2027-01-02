---
title: "wayland_server_compositor_t(3)"
name: "wayland_server_compositor_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_compositor_t/"
description: "wayland::server::compositor_t – the compositor singleton"
---

<p>wayland::server::compositor_t – the compositor singleton</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(surface_t)&gt; &amp; on_create_surface ()
create new surface std::function&lt; void(region_t)&gt; &amp; on_create_region ()
create new region bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>the compositor singleton</p>
<p>A compositor. This object is a singleton global. The compositor is in charge of combining the contents of multiple surfaces into one displayable output.</p>
<p>Definition at line <b>269</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
<p>Retrieve the interface name (class) of a resource object.</p>

<p><b>Returns</b></p>
<p>Interface name of the resource object.</p> <h3>client_t wayland::server::resource_t::get_client () const [inherited]</h3>
<p>Get the associated client</p>

<p><b>Returns</b></p>
<p>the client that owns the resource.</p> <h3>uint32_t wayland::server::resource_t::get_id () const [inherited]</h3>
<p>Get the internal ID of the resource</p>

<p><b>Returns</b></p>
<p>the internal ID of the resource</p> <h3>unsigned int wayland::server::resource_t::get_version () const [inherited]</h3>
<p>Get interface version</p>

<p><b>Returns</b></p>
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(<b>region_t</b>)&gt; &amp; compositor_t::on_create_region ()</h3>
<p>create new region</p>
<p><b>Parameters</b></p>
<p><i>id</i> the new region</p>
<p>Ask the compositor to create a new region.</p>
<p>Definition at line <b>1652</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>surface_t</b>)&gt; &amp; compositor_t::on_create_surface ()</h3>
<p>create new surface</p>
<p><b>Parameters</b></p>
<p><i>id</i> the new surface</p>
<p>Ask the compositor to create a new surface.</p>
<p>Definition at line <b>1646</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
