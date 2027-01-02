---
title: "wayland_server_xdg_activation_v1_t(3)"
name: "wayland_server_xdg_activation_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_xdg_activation_v1_t/"
description: "wayland::server::xdg_activation_v1_t – interface for activating surfaces"
---

<p>wayland::server::xdg_activation_v1_t – interface for activating surfaces</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the xdg_activation object std::function&lt; void(xdg_activation_token_v1_t)&gt; &amp; on_get_activation_token ()
requests a token std::function&lt; void(std::string, surface_t)&gt; &amp; on_activate ()
notify new interaction being available bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>interface for activating surfaces</p>
<p>A global interface used for informing the compositor about applications being activated or started, or for applications to request to be activated.</p>
<p>Definition at line <b>7515</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(std::string, <b>surface_t</b>)&gt; &amp; xdg_activation_v1_t::on_activate ()</h3>
<p>notify new interaction being available</p>
<p><b>Parameters</b></p>
<p><i>token</i> the activation token of the initiating client
<br/>
<i>surface</i> the wl_surface to activate</p>
<p>Requests surface activation. It's up to the compositor to display this information as desired, for example by placing the surface above the rest.</p>

<p>The compositor may know who requested this by checking the activation token and might decide not to follow through with the activation if it's considered unwanted.</p>

<p>Compositors can ignore unknown presentation tokens when an invalid token is passed.</p>
<p>Definition at line <b>7435</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; xdg_activation_v1_t::on_destroy ()</h3>
<p>destroy the xdg_activation object Notify the compositor that the xdg_activation object will no longer be used.</p>

<p>The child objects created via this interface are unaffected and should be destroyed separately.</p>
<p>Definition at line <b>7423</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>xdg_activation_token_v1_t</b>)&gt; &amp; xdg_activation_v1_t::on_get_activation_token ()</h3>
<p>requests a token</p>
<p><b>Parameters</b></p>
<p><i>id</i></p>
<p>Creates an xdg_activation_token_v1 object that will provide the initiating client with a unique token for this activation. This token should be offered to the clients to be activated.</p>
<p>Definition at line <b>7429</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
