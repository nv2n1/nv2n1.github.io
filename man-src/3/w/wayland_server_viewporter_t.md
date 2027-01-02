---
title: "wayland_server_viewporter_t(3)"
name: "wayland_server_viewporter_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_viewporter_t/"
description: "wayland::server::viewporter_t – surface cropping and scaling"
---

<p>wayland::server::viewporter_t – surface cropping and scaling</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-extra.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
unbind from the cropping and scaling interface std::function&lt; void(viewport_t, surface_t)&gt; &amp; on_get_viewport ()
extend surface interface for crop and scale void post_viewport_exists (std::string const &amp;msg)
Post error: the surface already has a viewport object associated. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>surface cropping and scaling</p>
<p>The global interface exposing surface cropping and scaling capabilities is used to instantiate an interface extension for a wl_surface object. This extended interface will then allow cropping and scaling the surface contents, effectively disconnecting the direct relationship between the buffer and the surface size.</p>
<p>Definition at line <b>362</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; viewporter_t::on_destroy ()</h3>
<p>unbind from the cropping and scaling interface Informs the server that the client will not be using this protocol object anymore. This does not affect any other objects, wp_viewport objects included.</p>
<p>Definition at line <b>796</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(<b>viewport_t</b>, <b>surface_t</b>)&gt; &amp; viewporter_t::on_get_viewport ()</h3>
<p>extend surface interface for crop and scale</p>
<p><b>Parameters</b></p>
<p><i>id</i> the new viewport interface id
<br/>
<i>surface</i> the surface</p>
<p>Instantiate an interface extension for the given wl_surface to crop and scale its content. If the given wl_surface already has a wp_viewport object associated, the viewport_exists protocol error is raised.</p>
<p>Definition at line <b>802</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void viewporter_t::post_viewport_exists (std::string const &amp; msg)</h3>
<p>Post error: the surface already has a viewport object associated.</p>
<p>Definition at line <b>808</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
