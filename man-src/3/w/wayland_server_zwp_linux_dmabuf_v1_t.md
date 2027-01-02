---
title: "wayland_server_zwp_linux_dmabuf_v1_t(3)"
name: "wayland_server_zwp_linux_dmabuf_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_linux_dmabuf_v1_t/"
description: "wayland::server::zwp_linux_dmabuf_v1_t – factory for creating dmabuf-based wl_buffers"
---

<p>wayland::server::zwp_linux_dmabuf_v1_t – factory for creating dmabuf-based wl_buffers</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
unbind the factory std::function&lt; void(zwp_linux_buffer_params_v1_t)&gt; &amp; on_create_params ()
create a temporary object for buffer parameters std::function&lt; void(zwp_linux_dmabuf_feedback_v1_t)&gt; &amp; on_get_default_feedback ()
get default feedback std::function&lt; void(zwp_linux_dmabuf_feedback_v1_t, surface_t)&gt; &amp; on_get_surface_feedback ()
get feedback for a surface void format (uint32_t format, bool post=true)
supported buffer format void modifier (uint32_t format, uint32_t modifier_hi, uint32_t modifier_lo, bool post=true)
supported buffer format modifier bool can_modifier () const
Check whether the modifier function is available with the currently bound version of the protocol. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t format_since_version = 1 Minimum protocol version required for the format function. static constexpr std::uint32_t modifier_since_version = 3 Minimum protocol version required for the modifier function.</p><h2>Detailed Description</h2>
<p>factory for creating dmabuf-based wl_buffers</p>
<p>Following the interfaces from: https://www.khronos.org/registry/egl/extensions/EXT/EGL_EXT_image_dma_buf_import.txt https://www.khronos.org/registry/EGL/extensions/EXT/EGL_EXT_image_dma_buf_import_modifiers.txt and the Linux DRM sub-system's AddFb2 ioctl.</p>

<p>This interface offers ways to create generic dmabuf-based wl_buffers.</p>

<p>Clients can use the get_surface_feedback request to get dmabuf feedback for a particular surface. If the client wants to retrieve feedback not tied to a surface, they can use the get_default_feedback request.</p>

<p>The following are required from clients:</p>

<ul> <li>Clients must ensure that either all data in the dma-buf is coherent for all subsequent read access or that coherency is correctly handled by the underlying kernel-side dma-buf implementation.</li> <li>Don't make any more attachments after sending the buffer to the compositor. Making more attachments later increases the risk of the compositor not being able to use (re-import) an existing dmabuf-based wl_buffer.</li>
</ul>
<p>The underlying graphics stack must ensure the following:</p>

<dl> 
<dt>•</dt> 
<dd>The dmabuf file descriptors relayed to the server will stay valid for the whole lifetime of the wl_buffer. This means the server may at any time use those fds to import the dmabuf into any kernel sub-system that might accept it.</dd>
</dl>
<p>However, when the underlying graphics stack fails to deliver the promise, because of e.g. a device hot-unplug which raises internal errors, after the wl_buffer has been successfully created the compositor must not raise protocol errors to the client when dmabuf import later fails.</p>

<p>To create a wl_buffer from one or more dmabufs, a client creates a zwp_linux_dmabuf_params_v1 object with a zwp_linux_dmabuf_v1.create_params request. All planes required by the intended format are added with the 'add' request. Finally, a 'create' or 'create_immed' request is issued, which has the following outcome depending on the import success.</p>

<p>The 'create' request,</p>
<ul> <li>on success, triggers a 'created' event which provides the final wl_buffer to the client.</li> <li>on failure, triggers a 'failed' event to convey that the server cannot use the dmabufs received from the client.</li>
</ul>
<p>For the 'create_immed' request,</p>
<ul> <li>on success, the server immediately imports the added dmabufs to create a wl_buffer. No event is sent from the server in this case.</li> <li>on failure, the server can choose to either:</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>terminate the client by raising a fatal error.</dd> 
<dt> •</dt> 
<dd>mark the wl_buffer as failed, and send a 'failed' event to the client. If the client uses a failed wl_buffer as an argument to any request, the behaviour is compositor implementation-defined.</dd>
</dl>
<p>For all DRM formats and unless specified in another protocol extension, pre-multiplied alpha is used for pixel values.</p>

<p>Warning! The protocol described in this file is experimental and backward incompatible changes may be made. Backward compatible changes may be added together with the corresponding interface version bump. Backward incompatible changes are done by bumping the version number in the protocol and interface names and resetting the interface version. Once the protocol is to be declared stable, the 'z' prefix and the version number in the protocol and interface names are removed and the interface version number is reset.</p>
<p>Definition at line <b>1632</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>bool zwp_linux_dmabuf_v1_t::can_modifier () const</h3>
<p>Check whether the <b>modifier</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>4960</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_linux_dmabuf_v1_t::format (uint32_t format, bool post = true)</h3>
<p>supported buffer format</p>
<p><b>Parameters</b></p>
<p><i>format</i> DRM_FORMAT code</p>
<p>This event advertises one buffer format that the server supports. All the supported formats are advertised once when the client binds to this interface. A roundtrip after binding guarantees that the client has received all supported formats.</p>

<p>For the definition of the format codes, see the zwp_linux_buffer_params_v1::create request.</p>

<p>Starting version 4, the format event is deprecated and must not be sent by compositors. Instead, use get_default_feedback or get_surface_feedback.</p>
<p>Definition at line <b>4950</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void zwp_linux_dmabuf_v1_t::modifier (uint32_t format, uint32_t modifier_hi, uint32_t modifier_lo, bool post = true)</h3>
<p>supported buffer format modifier</p>
<p><b>Parameters</b></p>
<p><i>format</i> DRM_FORMAT code
<br/>
<i>modifier_hi</i> high 32 bits of layout modifier
<br/>
<i>modifier_lo</i> low 32 bits of layout modifier</p>
<p>This event advertises the formats that the server supports, along with the modifiers supported for each format. All the supported modifiers for all the supported formats are advertised once when the client binds to this interface. A roundtrip after binding guarantees that the client has received all supported format-modifier pairs.</p>

<p>For legacy support, DRM_FORMAT_MOD_INVALID (that is, modifier_hi == 0x00ffffff and modifier_lo == 0xffffffff) is allowed in this event. It indicates that the server can support the format with an implicit modifier. When a plane has DRM_FORMAT_MOD_INVALID as its modifier, it is as if no explicit modifier is specified. The effective modifier will be derived from the dmabuf.</p>

<p>A compositor that sends valid modifiers and DRM_FORMAT_MOD_INVALID for a given format supports both explicit modifiers and implicit modifiers.</p>

<p>For the definition of the format and modifier codes, see the zwp_linux_buffer_params_v1::create and zwp_linux_buffer_params_v1::add requests.</p>

<p>Starting version 4, the modifier event is deprecated and must not be sent by compositors. Instead, use get_default_feedback or get_surface_feedback.</p>
<p>Definition at line <b>4955</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_linux_buffer_params_v1_t</b>)&gt; &amp; zwp_linux_dmabuf_v1_t::on_create_params ()</h3>
<p>create a temporary object for buffer parameters</p>
<p><b>Parameters</b></p>
<p><i>params_id</i> the new temporary</p>
<p>This temporary object is used to collect multiple dmabuf handles into a single batch to create a wl_buffer. It can only be used once and should be destroyed after a 'created' or 'failed' event has been received.</p>
<p>Definition at line <b>4932</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_linux_dmabuf_v1_t::on_destroy ()</h3>
<p>unbind the factory Objects created through this interface, especially wl_buffers, will remain valid.</p>
<p>Definition at line <b>4926</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_linux_dmabuf_feedback_v1_t</b>)&gt; &amp; zwp_linux_dmabuf_v1_t::on_get_default_feedback ()</h3>
<p>get default feedback</p>
<p><b>Parameters</b></p>
<p><i>id</i></p>
<p>This request creates a new wp_linux_dmabuf_feedback object not bound to a particular surface. This object will deliver feedback about dmabuf parameters to use if the client doesn't support per-surface feedback (see get_surface_feedback).</p>
<p>Definition at line <b>4938</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_linux_dmabuf_feedback_v1_t</b>, <b>surface_t</b>)&gt; &amp; zwp_linux_dmabuf_v1_t::on_get_surface_feedback ()</h3>
<p>get feedback for a surface</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>surface</i></p>
<p>This request creates a new wp_linux_dmabuf_feedback object for the specified wl_surface. This object will deliver feedback about dmabuf parameters to use for buffers attached to this surface.</p>

<p>If the surface is destroyed before the wp_linux_dmabuf_feedback object, the feedback object becomes inert.</p>
<p>Definition at line <b>4944</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_linux_dmabuf_v1_t::format_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>format</b> function.</p>
<p>Definition at line <b>1725</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_linux_dmabuf_v1_t::modifier_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>modifier</b> function.</p>
<p>Definition at line <b>1761</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
