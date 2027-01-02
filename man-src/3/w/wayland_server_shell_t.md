---
title: "wayland_server_shell_t(3)"
name: "wayland_server_shell_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_shell_t/"
description: "wayland::server::shell_t – create desktop-style surfaces"
---

<p>wayland::server::shell_t – create desktop-style surfaces</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(shell_surface_t, surface_t)&gt; &amp; on_get_shell_surface ()
create a shell surface from a surface void post_role (std::string const &amp;msg)
Post error: given wl_surface has another role. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>create desktop-style surfaces</p>
<p>This interface is implemented by servers that provide desktop-style user interfaces.</p>

<p>It allows clients to associate a wl_shell_surface with a basic surface.</p>

<p>Note! This protocol is deprecated and not intended for production use. For desktop-style user interfaces, use xdg_shell. Compositors and clients should not implement this interface.</p>
<p>Definition at line <b>1669</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(<b>shell_surface_t</b>, <b>surface_t</b>)&gt; &amp; shell_t::on_get_shell_surface ()</h3>
<p>create a shell surface from a surface</p>
<p><b>Parameters</b></p>
<p><i>id</i> shell surface to create
<br/>
<i>surface</i> surface to be given the shell surface role</p>
<p>Create a shell surface for an existing surface. This gives the wl_surface the role of a shell surface. If the wl_surface already has another role, it raises a protocol error.</p>

<p>Only one shell surface can be associated with a given surface.</p>
<p>Definition at line <b>2220</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void shell_t::post_role (std::string const &amp; msg)</h3>
<p>Post error: given wl_surface has another role.</p>
<p>Definition at line <b>2226</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
