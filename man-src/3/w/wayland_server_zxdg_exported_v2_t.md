---
title: "wayland_server_zxdg_exported_v2_t(3)"
name: "wayland_server_zxdg_exported_v2_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zxdg_exported_v2_t/"
description: "wayland::server::zxdg_exported_v2_t – an exported surface handle"
---

<p>wayland::server::zxdg_exported_v2_t – an exported surface handle</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
unexport the exported surface void handle (std::string const &amp;handle, bool post=true)
the exported surface handle bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t handle_since_version = 1 Minimum protocol version required for the handle function.</p><h2>Detailed Description</h2>
<p>an exported surface handle</p>
<p>An xdg_exported object represents an exported reference to a surface. The exported surface may be referenced as long as the xdg_exported object not destroyed. Destroying the xdg_exported invalidates any relationship the importer may have established using xdg_imported.</p>
<p>Definition at line <b>8349</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void zxdg_exported_v2_t::handle (std::string const &amp; handle, bool post = true)</h3>
<p>the exported surface handle</p>
<p><b>Parameters</b></p>
<p><i>handle</i> the exported surface handle</p>
<p>The handle event contains the unique handle of this exported surface reference. It may be shared with any client, which then can use it to import the surface by calling xdg_importer.import_toplevel. A handle may be used to import the surface multiple times.</p>
<p>Definition at line <b>7974</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zxdg_exported_v2_t::on_destroy ()</h3>
<p>unexport the exported surface Revoke the previously exported surface. This invalidates any relationship the importer may have set up using the xdg_imported created given the handle sent via xdg_exported.handle.</p>
<p>Definition at line <b>7968</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zxdg_exported_v2_t::handle_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>handle</b> function.</p>
<p>Definition at line <b>8397</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
