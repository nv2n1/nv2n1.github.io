---
title: "wayland_server_zxdg_decoration_manager_v1_t(3)"
name: "wayland_server_zxdg_decoration_manager_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zxdg_decoration_manager_v1_t/"
description: "wayland::server::zxdg_decoration_manager_v1_t – window decoration manager"
---

<p>wayland::server::zxdg_decoration_manager_v1_t – window decoration manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the decoration manager object std::function&lt; void(zxdg_toplevel_decoration_v1_t, xdg_toplevel_t)&gt; &amp; on_get_toplevel_decoration ()
create a new toplevel decoration object bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>window decoration manager</p>
<p>This interface allows a compositor to announce support for server-side decorations.</p>

<p>A window decoration is a set of window controls as deemed appropriate by the party managing them, such as user interface components used to move, resize and change a window's state.</p>

<p>A client can use this protocol to request being decorated by a supporting compositor.</p>

<p>If compositor and client do not negotiate the use of a server-side decoration using this protocol, clients continue to self-decorate as they see fit.</p>

<p>Warning! The protocol described in this file is experimental and backward incompatible changes may be made. Backward compatible changes may be added together with the corresponding interface version bump. Backward incompatible changes are done by bumping the version number in the protocol and interface names and resetting the interface version. Once the protocol is to be declared stable, the 'z' prefix and the version number in the protocol and interface names are removed and the interface version number is reset.</p>
<p>Definition at line <b>7747</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zxdg_decoration_manager_v1_t::on_destroy ()</h3>
<p>destroy the decoration manager object Destroy the decoration manager. This doesn't destroy objects created with the manager.</p>
<p>Definition at line <b>7562</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zxdg_toplevel_decoration_v1_t</b>, <b>xdg_toplevel_t</b>)&gt; &amp; zxdg_decoration_manager_v1_t::on_get_toplevel_decoration ()</h3>
<p>create a new toplevel decoration object</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>toplevel</i></p>
<p>Create a new decoration object associated with the given toplevel.</p>

<p>Creating an xdg_toplevel_decoration from an xdg_toplevel which has a buffer attached or committed is a client error, and any attempts by a client to attach or manipulate a buffer prior to the first xdg_toplevel_decoration.configure event must also be treated as errors.</p>
<p>Definition at line <b>7568</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
