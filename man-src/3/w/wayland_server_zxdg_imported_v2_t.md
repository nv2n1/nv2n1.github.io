---
title: "wayland_server_zxdg_imported_v2_t(3)"
name: "wayland_server_zxdg_imported_v2_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zxdg_imported_v2_t/"
description: "wayland::server::zxdg_imported_v2_t – an imported surface handle"
---

<p>wayland::server::zxdg_imported_v2_t – an imported surface handle</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the xdg_imported object std::function&lt; void(surface_t)&gt; &amp; on_set_parent_of ()
set as the parent of some surface void destroyed (bool post=true)
the imported surface handle has been destroyed void post_invalid_surface (std::string const &amp;msg)
Post error: surface is not an xdg_toplevel. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t destroyed_since_version = 1 Minimum protocol version required for the destroyed function.</p><h2>Detailed Description</h2>
<p>an imported surface handle</p>
<p>An xdg_imported object represents an imported reference to surface exported by some client. A client can use this interface to manipulate relationships between its own surfaces and the imported surface.</p>
<p>Definition at line <b>8411</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zxdg_imported_v2_t::destroyed (bool post = true)</h3>
<p>the imported surface handle has been destroyed The imported surface handle has been destroyed and any relationship set up has been invalidated. This may happen for various reasons, for example if the exported surface or the exported surface handle has been destroyed, if the handle used for importing was invalid.</p>
<p>Definition at line <b>8022</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zxdg_imported_v2_t::on_destroy ()</h3>
<p>destroy the xdg_imported object Notify the compositor that it will no longer use the xdg_imported object. Any relationship that may have been set up will at this point be invalidated.</p>
<p>Definition at line <b>8010</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>surface_t</b>)&gt; &amp; zxdg_imported_v2_t::on_set_parent_of ()</h3>
<p>set as the parent of some surface</p>
<p><b>Parameters</b></p>
<p><i>surface</i> the child surface</p>
<p>Set the imported surface as the parent of some surface of the client. The passed surface must be an xdg_toplevel equivalent, otherwise an invalid_surface protocol error is sent. Calling this function sets up a surface to surface relation with the same stacking and positioning semantics as xdg_toplevel.set_parent.</p>
<p>Definition at line <b>8016</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_imported_v2_t::post_invalid_surface (std::string const &amp; msg)</h3>
<p>Post error: surface is not an xdg_toplevel.</p>
<p>Definition at line <b>8027</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zxdg_imported_v2_t::destroyed_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>destroyed</b> function.</p>
<p>Definition at line <b>8471</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
