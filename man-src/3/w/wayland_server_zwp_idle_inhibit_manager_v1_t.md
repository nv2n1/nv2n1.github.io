---
title: "wayland_server_zwp_idle_inhibit_manager_v1_t(3)"
name: "wayland_server_zwp_idle_inhibit_manager_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_idle_inhibit_manager_v1_t/"
description: "wayland::server::zwp_idle_inhibit_manager_v1_t – control behavior when display idles"
---

<p>wayland::server::zwp_idle_inhibit_manager_v1_t – control behavior when display idles</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the idle inhibitor object std::function&lt; void(zwp_idle_inhibitor_v1_t, surface_t)&gt; &amp; on_create_inhibitor ()
create a new inhibitor object bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>control behavior when display idles</p>
<p>This interface permits inhibiting the idle behavior such as screen blanking, locking, and screensaving. The client binds the idle manager globally, then creates idle-inhibitor objects for each surface.</p>

<p>Warning! The protocol described in this file is experimental and backward incompatible changes may be made. Backward compatible changes may be added together with the corresponding interface version bump. Backward incompatible changes are done by bumping the version number in the protocol and interface names and resetting the interface version. Once the protocol is to be declared stable, the 'z' prefix and the version number in the protocol and interface names are removed and the interface version number is reset.</p>
<p>Definition at line <b>624</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(<b>zwp_idle_inhibitor_v1_t</b>, <b>surface_t</b>)&gt; &amp; zwp_idle_inhibit_manager_v1_t::on_create_inhibitor ()</h3>
<p>create a new inhibitor object</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>surface</i> the surface that inhibits the idle behavior</p>
<p>Create a new inhibitor object associated with the given surface.</p>
<p>Definition at line <b>4342</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_idle_inhibit_manager_v1_t::on_destroy ()</h3>
<p>destroy the idle inhibitor object Destroy the inhibit manager.</p>
<p>Definition at line <b>4336</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
