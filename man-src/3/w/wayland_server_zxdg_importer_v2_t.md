---
title: "wayland_server_zxdg_importer_v2_t(3)"
name: "wayland_server_zxdg_importer_v2_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zxdg_importer_v2_t/"
description: "wayland::server::zxdg_importer_v2_t – interface for importing surfaces"
---

<p>wayland::server::zxdg_importer_v2_t – interface for importing surfaces</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the xdg_importer object std::function&lt; void(zxdg_imported_v2_t, std::string)&gt; &amp; on_import_toplevel ()
import a toplevel surface bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>interface for importing surfaces</p>
<p>A global interface used for importing surfaces exported by xdg_exporter. With this interface, a client can create a reference to a surface of another client.</p>
<p>Definition at line <b>8288</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zxdg_importer_v2_t::on_destroy ()</h3>
<p>destroy the xdg_importer object Notify the compositor that the xdg_importer object will no longer be used.</p>
<p>Definition at line <b>7922</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zxdg_imported_v2_t</b>, std::string)&gt; &amp; zxdg_importer_v2_t::on_import_toplevel ()</h3>
<p>import a toplevel surface</p>
<p><b>Parameters</b></p>
<p><i>id</i> the new xdg_imported object
<br/>
<i>handle</i> the exported surface handle</p>
<p>The import_toplevel request imports a surface from any client given a handle retrieved by exporting said surface using xdg_exporter.export_toplevel. When called, a new xdg_imported object will be created. This new object represents the imported surface, and the importing client can manipulate its relationship using it. See xdg_imported for details.</p>
<p>Definition at line <b>7928</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
