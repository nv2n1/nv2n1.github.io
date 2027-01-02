---
title: "wayland_server_zwp_linux_surface_synchronization_v1_t(3)"
name: "wayland_server_zwp_linux_surface_synchronization_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_linux_surface_synchronization_v1_t/"
description: "wayland::server::zwp_linux_surface_synchronization_v1_t – per-surface explicit synchronization support"
---

<p>wayland::server::zwp_linux_surface_synchronization_v1_t – per-surface explicit synchronization support</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy synchronization object std::function&lt; void(int)&gt; &amp; on_set_acquire_fence ()
set the acquire fence std::function&lt; void(zwp_linux_buffer_release_v1_t)&gt; &amp; on_get_release ()
release fence for last-attached buffer void post_invalid_fence (std::string const &amp;msg)
Post error: the fence specified by the client could not be imported. void post_duplicate_fence (std::string const &amp;msg)
Post error: multiple fences added for a single surface commit. void post_duplicate_release (std::string const &amp;msg)
Post error: multiple releases added for a single surface commit. void post_no_surface (std::string const &amp;msg)
Post error: the associated wl_surface was destroyed. void post_unsupported_buffer (std::string const &amp;msg)
Post error: the buffer does not support explicit synchronization. void post_no_buffer (std::string const &amp;msg)
Post error: no buffer was attached. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>per-surface explicit synchronization support</p>
<p>This object implements per-surface explicit synchronization.</p>

<p>Synchronization refers to co-ordination of pipelined operations performed on buffers. Most GPU clients will schedule an asynchronous operation to render to the buffer, then immediately send the buffer to the compositor to be attached to a surface.</p>

<p>In implicit synchronization, ensuring that the rendering operation is complete before the compositor displays the buffer is an implementation detail handled by either the kernel or userspace graphics driver.</p>

<p>By contrast, in explicit synchronization, dma_fence objects mark when the asynchronous operations are complete. When submitting a buffer, the client provides an acquire fence which will be waited on before the compositor accesses the buffer. The Wayland server, through a zwp_linux_buffer_release_v1 object, will inform the client with an event which may be accompanied by a release fence, when the compositor will no longer access the buffer contents due to the specific commit that requested the release event.</p>

<p>Each surface can be associated with only one object of this interface at any time.</p>

<p>In version 1 of this interface, explicit synchronization is only guaranteed to be supported for buffers created with any version of the wp_linux_dmabuf buffer factory. Version 2 additionally guarantees explicit synchronization support for opaque EGL buffers, which is a type of platform specific buffers described in the EGL_WL_bind_wayland_display extension. Compositors are free to support explicit synchronization for additional buffer types.</p>
<p>Definition at line <b>2456</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zwp_linux_surface_synchronization_v1_t::on_destroy ()</h3>
<p>destroy synchronization object Destroy this explicit synchronization object.</p>

<p>Any fence set by this object with set_acquire_fence since the last commit will be discarded by the server. Any fences set by this object before the last commit are not affected.</p>

<p>zwp_linux_buffer_release_v1 objects created by this object are not affected by this request.</p>
<p>Definition at line <b>5250</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_linux_buffer_release_v1_t</b>)&gt; &amp; zwp_linux_surface_synchronization_v1_t::on_get_release ()</h3>
<p>release fence for last-attached buffer</p>
<p><b>Parameters</b></p>
<p><i>release</i> new zwp_linux_buffer_release_v1 object</p>
<p>Create a listener for the release of the buffer attached by the client with wl_surface.attach. See zwp_linux_buffer_release_v1 documentation for more information.</p>

<p>The release object is double-buffered state, and will be associated with the buffer that is attached to the surface at wl_surface.commit time.</p>

<p>If a zwp_linux_buffer_release_v1 object has already been requested for the surface in the same commit cycle, a DUPLICATE_RELEASE error is raised.</p>

<p>If the associated wl_surface was destroyed, a NO_SURFACE error is raised.</p>

<p>If at surface commit time there is no buffer attached, a NO_BUFFER error is raised.</p>
<p>Definition at line <b>5262</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int)&gt; &amp; zwp_linux_surface_synchronization_v1_t::on_set_acquire_fence ()</h3>
<p>set the acquire fence</p>
<p><b>Parameters</b></p>
<p><i>fd</i> acquire fence fd</p>
<p>Set the acquire fence that must be signaled before the compositor may sample from the buffer attached with wl_surface.attach. The fence is a dma_fence kernel object.</p>

<p>The acquire fence is double-buffered state, and will be applied on the next wl_surface.commit request for the associated surface. Thus, it applies only to the buffer that is attached to the surface at commit time.</p>

<p>If the provided fd is not a valid dma_fence fd, then an INVALID_FENCE error is raised.</p>

<p>If a fence has already been attached during the same commit cycle, a DUPLICATE_FENCE error is raised.</p>

<p>If the associated wl_surface was destroyed, a NO_SURFACE error is raised.</p>

<p>If at surface commit time the attached buffer does not support explicit synchronization, an UNSUPPORTED_BUFFER error is raised.</p>

<p>If at surface commit time there is no buffer attached, a NO_BUFFER error is raised.</p>
<p>Definition at line <b>5256</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_linux_surface_synchronization_v1_t::post_duplicate_fence (std::string const &amp; msg)</h3>
<p>Post error: multiple fences added for a single surface commit.</p>
<p>Definition at line <b>5273</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_linux_surface_synchronization_v1_t::post_duplicate_release (std::string const &amp; msg)</h3>
<p>Post error: multiple releases added for a single surface commit.</p>
<p>Definition at line <b>5278</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_linux_surface_synchronization_v1_t::post_invalid_fence (std::string const &amp; msg)</h3>
<p>Post error: the fence specified by the client could not be imported.</p>
<p>Definition at line <b>5268</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_linux_surface_synchronization_v1_t::post_no_buffer (std::string const &amp; msg)</h3>
<p>Post error: no buffer was attached.</p>
<p>Definition at line <b>5293</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void zwp_linux_surface_synchronization_v1_t::post_no_surface (std::string const &amp; msg)</h3>
<p>Post error: the associated wl_surface was destroyed.</p>
<p>Definition at line <b>5283</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_linux_surface_synchronization_v1_t::post_unsupported_buffer (std::string const &amp; msg)</h3>
<p>Post error: the buffer does not support explicit synchronization.</p>
<p>Definition at line <b>5288</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
