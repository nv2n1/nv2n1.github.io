---
title: "wayland_server_zxdg_exporter_v2_t(3)"
name: "wayland_server_zxdg_exporter_v2_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zxdg_exporter_v2_t/"
description: "wayland::server::zxdg_exporter_v2_t – interface for exporting surfaces"
---

<p>wayland::server::zxdg_exporter_v2_t – interface for exporting surfaces</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the xdg_exporter object std::function&lt; void(zxdg_exported_v2_t, surface_t)&gt; &amp; on_export_toplevel ()
export a toplevel surface void post_invalid_surface (std::string const &amp;msg)
Post error: surface is not an xdg_toplevel. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>interface for exporting surfaces</p>
<p>A global interface used for exporting surfaces that can later be imported using xdg_importer.</p>
<p>Definition at line <b>8208</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zxdg_exporter_v2_t::on_destroy ()</h3>
<p>destroy the xdg_exporter object Notify the compositor that the xdg_exporter object will no longer be used.</p>
<p>Definition at line <b>7870</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zxdg_exported_v2_t</b>, <b>surface_t</b>)&gt; &amp; zxdg_exporter_v2_t::on_export_toplevel ()</h3>
<p>export a toplevel surface</p>
<p><b>Parameters</b></p>
<p><i>id</i> the new xdg_exported object
<br/>
<i>surface</i> the surface to export</p>
<p>The export_toplevel request exports the passed surface so that it can later be imported via xdg_importer. When called, a new xdg_exported object will be created and xdg_exported.handle will be sent immediately. See the corresponding interface and event for details.</p>

<p>A surface may be exported multiple times, and each exported handle may be used to create an xdg_imported multiple times. Only xdg_toplevel equivalent surfaces may be exported, otherwise an invalid_surface protocol error is sent.</p>
<p>Definition at line <b>7876</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_exporter_v2_t::post_invalid_surface (std::string const &amp; msg)</h3>
<p>Post error: surface is not an xdg_toplevel.</p>
<p>Definition at line <b>7882</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
