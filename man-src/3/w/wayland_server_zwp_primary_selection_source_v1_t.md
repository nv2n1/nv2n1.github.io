---
title: "wayland_server_zwp_primary_selection_source_v1_t(3)"
name: "wayland_server_zwp_primary_selection_source_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_primary_selection_source_v1_t/"
description: "wayland::server::zwp_primary_selection_source_v1_t – offer to replace the contents of the primary selection"
---

<p>wayland::server::zwp_primary_selection_source_v1_t – offer to replace the contents of the primary selection</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(std::string)&gt; &amp; on_offer ()
add an offered mime type std::function&lt; void()&gt; &amp; on_destroy ()
destroy the primary selection source void send (std::string const &amp;mime_type, int fd, bool post=true)
send the primary selection contents void cancelled (bool post=true)
request for primary selection contents was canceled bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t send_since_version = 1 Minimum protocol version required for the send function. static constexpr std::uint32_t cancelled_since_version = 1 Minimum protocol version required for the cancelled function.</p><h2>Detailed Description</h2>
<p>offer to replace the contents of the primary selection</p>
<p>The source side of a wp_primary_selection_offer, it provides a way to describe the offered data and respond to requests to transfer the requested contents of the primary selection clipboard.</p>
<p>Definition at line <b>3757</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_primary_selection_source_v1_t::cancelled (bool post = true)</h3>
<p>request for primary selection contents was canceled This primary selection source is no longer valid. The client should clean up and destroy this primary selection source.</p>
<p>Definition at line <b>5957</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zwp_primary_selection_source_v1_t::on_destroy ()</h3>
<p>destroy the primary selection source Destroy the primary selection source.</p>
<p>Definition at line <b>5946</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; zwp_primary_selection_source_v1_t::on_offer ()</h3>
<p>add an offered mime type</p>
<p><b>Parameters</b></p>
<p><i>mime_type</i></p>
<p>This request adds a mime type to the set of mime types advertised to targets. Can be called several times to offer multiple types.</p>
<p>Definition at line <b>5940</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void zwp_primary_selection_source_v1_t::send (std::string const &amp; mime_type, int fd, bool post = true)</h3>
<p>send the primary selection contents</p>
<p><b>Parameters</b></p>
<p><i>mime_type</i>
<br/>
<i>fd</i></p>
<p>Request for the current primary selection contents from the client. Send the specified mime type over the passed file descriptor, then close it.</p>
<p>Definition at line <b>5952</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_primary_selection_source_v1_t::cancelled_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>cancelled</b> function.</p>
<p>Definition at line <b>3825</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_primary_selection_source_v1_t::send_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>send</b> function.</p>
<p>Definition at line <b>3813</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
