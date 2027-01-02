---
title: "wayland_server_zwp_linux_buffer_release_v1_t(3)"
name: "wayland_server_zwp_linux_buffer_release_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_linux_buffer_release_v1_t/"
description: "wayland::server::zwp_linux_buffer_release_v1_t – buffer release explicit synchronization"
---

<p>wayland::server::zwp_linux_buffer_release_v1_t – buffer release explicit synchronization</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>void fenced_release (int fence, bool post=true)
release buffer with fence void immediate_release (bool post=true)
release buffer immediately bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t fenced_release_since_version = 1 Minimum protocol version required for the fenced_release function. static constexpr std::uint32_t immediate_release_since_version = 1 Minimum protocol version required for the immediate_release function.</p><h2>Detailed Description</h2>
<p>buffer release explicit synchronization</p>
<p>This object is instantiated in response to a zwp_linux_surface_synchronization_v1.get_release request.</p>

<p>It provides an alternative to wl_buffer.release events, providing a unique release from a single wl_surface.commit request. The release event also supports explicit synchronization, providing a fence FD for the client to synchronize against.</p>

<p>Exactly one event, either a fenced_release or an immediate_release, will be emitted for the wl_surface.commit request. The compositor can choose release by release which event it uses.</p>

<p>This event does not replace wl_buffer.release events; servers are still required to send those events.</p>

<p>Once a buffer release object has delivered a 'fenced_release' or an 'immediate_release' event it is automatically destroyed.</p>
<p>Definition at line <b>2621</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_linux_buffer_release_v1_t::fenced_release (int fence, bool post = true)</h3>
<p>release buffer with fence</p>
<p><b>Parameters</b></p>
<p><i>fence</i> fence for last operation on buffer</p>
<p>Sent when the compositor has finalised its usage of the associated buffer for the relevant commit, providing a dma_fence which will be signaled when all operations by the compositor on that buffer for that commit have finished.</p>

<p>Once the fence has signaled, and assuming the associated buffer is not pending release from other wl_surface.commit requests, no additional explicit or implicit synchronization is required to safely reuse or destroy the buffer.</p>

<p>This event destroys the zwp_linux_buffer_release_v1 object.</p>
<p>Definition at line <b>5336</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void zwp_linux_buffer_release_v1_t::immediate_release (bool post = true)</h3>
<p>release buffer immediately Sent when the compositor has finalised its usage of the associated buffer for the relevant commit, and either performed no operations using it, or has a guarantee that all its operations on that buffer for that commit have finished.</p>

<p>Once this event is received, and assuming the associated buffer is not pending release from other wl_surface.commit requests, no additional explicit or implicit synchronization is required to safely reuse or destroy the buffer.</p>

<p>This event destroys the zwp_linux_buffer_release_v1 object.</p>
<p>Definition at line <b>5341</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_linux_buffer_release_v1_t::fenced_release_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>fenced_release</b> function.</p>
<p>Definition at line <b>2666</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_linux_buffer_release_v1_t::immediate_release_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>immediate_release</b> function.</p>
<p>Definition at line <b>2687</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
