---
title: "wayland_zwp_linux_dmabuf_v1_t(3)"
name: "wayland_zwp_linux_dmabuf_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zwp_linux_dmabuf_v1_t/"
description: "wayland::zwp_linux_dmabuf_v1_t – factory for creating dmabuf-based wl_buffers"
---

<p>wayland::zwp_linux_dmabuf_v1_t – factory for creating dmabuf-based wl_buffers</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>zwp_linux_buffer_params_v1_t create_params () create a temporary object for buffer parameters zwp_linux_dmabuf_feedback_v1_t get_default_feedback () get default feedback bool can_get_default_feedback () const Check whether the get_default_feedback function is available with the currently bound version of the protocol. zwp_linux_dmabuf_feedback_v1_t get_surface_feedback (surface_t const &amp;surface) get feedback for a surface bool can_get_surface_feedback () const Check whether the get_surface_feedback function is available with the currently bound version of the protocol. std::function&lt; void(uint32_t)&gt; &amp; on_format () supported buffer format std::function&lt; void(uint32_t, uint32_t, uint32_t)&gt; &amp; on_modifier () supported buffer format modifier uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t create_params_since_version = 1 Minimum protocol version required for the create_params function. static constexpr std::uint32_t get_default_feedback_since_version = 4 Minimum protocol version required for the get_default_feedback function. static constexpr std::uint32_t get_surface_feedback_since_version = 4 Minimum protocol version required for the get_surface_feedback function.</p><h2>Detailed Description</h2>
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
<p>Definition at line <b>1520</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
<p>Underlying wl_proxy type and properties of a <b>proxy_t</b> that affect construction, destruction, and event handling</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>standard </i></b></dt> 
<dd>C pointer is a standard type compatible with wl_proxy*. Events are dispatched and it is destructed when the <b>proxy_t</b> is destructed. User data is set.</dd> 
<dt><b><i>display </i></b></dt> 
<dd>C pointer is a wl_display*. No events are dispatched, wl_display_disconnect is called when the <b>proxy_t</b> is destructed. User data is set.</dd> 
<dt><b><i>foreign </i></b></dt> 
<dd>C pointer is a standard type compatible with wl_proxy*, but another library owns it and it should not be touched in a way that could affect the operation of the other library. No events are dispatched, wl_proxy_destroy is not called when the <b>proxy_t</b> is destructed, user data is not touched. Consequently, there is no reference counting for the <b>proxy_t</b>. Lifetime of such wrappers should preferably be short to minimize the chance that the owning library decides to destroy the wl_proxy.</dd> 
<dt><b><i>proxy_wrapper </i></b></dt> 
<dd>C pointer is a wl_proxy* that was constructed with wl_proxy_create_wrapper. No events are dispatched, wl_proxy_wrapper_destroy is called when the <b>proxy_t</b> is destroyed. Reference counting is active. A reference to the <b>proxy_t</b> creating this proxy wrapper is held to extend its lifetime until after the proxy wrapper is destroyed.</dd>
</dl>
<p>Definition at line <b>117</b> of file <b>wayland-client.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>wl_proxy * wayland::proxy_t::c_ptr () const [inherited]</h3>
<p>Get a pointer to the underlying C struct.</p>
<p><b>Returns</b></p>
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>bool zwp_linux_dmabuf_v1_t::can_get_default_feedback () const</h3>
<p>Check whether the <b>get_default_feedback</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>5230</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>bool zwp_linux_dmabuf_v1_t::can_get_surface_feedback () const</h3>
<p>Check whether the <b>get_surface_feedback</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>5242</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3><b>zwp_linux_buffer_params_v1_t</b> zwp_linux_dmabuf_v1_t::create_params ()</h3>
<p>create a temporary object for buffer parameters</p>
<p><b>Returns</b></p>
<p>the new temporary</p>
<p>This temporary object is used to collect multiple dmabuf handles into a single batch to create a wl_buffer. It can only be used once and should be destroyed after a 'created' or 'failed' event has been received.</p>
<p>Definition at line <b>5217</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
<p>Get the interface name (class) of a proxy object.</p>
<p><b>Returns</b></p>
<p>The interface name of the object associated with the proxy</p> <h3><b>zwp_linux_dmabuf_feedback_v1_t</b> zwp_linux_dmabuf_v1_t::get_default_feedback ()</h3>
<p>get default feedback This request creates a new wp_linux_dmabuf_feedback object not bound to a particular surface. This object will deliver feedback about dmabuf parameters to use if the client doesn't support per-surface feedback (see get_surface_feedback).</p>
<p>Definition at line <b>5224</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>uint32_t wayland::proxy_t::get_id () const [inherited]</h3>
<p>Get the id of a proxy object.</p>
<p><b>Returns</b></p>
<p>The id the object associated with the proxy</p> <h3><b>zwp_linux_dmabuf_feedback_v1_t</b> zwp_linux_dmabuf_v1_t::get_surface_feedback (<b>surface_t</b> const &amp; surface)</h3>
<p>get feedback for a surface</p>
<p><b>Parameters</b></p>
<p><i>surface</i></p>
<p>This request creates a new wp_linux_dmabuf_feedback object for the specified wl_surface. This object will deliver feedback about dmabuf parameters to use for buffers attached to this surface.</p>

<p>If the surface is destroyed before the wp_linux_dmabuf_feedback object, the feedback object becomes inert.</p>
<p>Definition at line <b>5236</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>uint32_t wayland::proxy_t::get_version () const [inherited]</h3>
<p>Get the protocol object version of a proxy object. Gets the protocol object version of a proxy object, or 0 if the proxy was created with unversioned API.</p>

<p>A returned value of 0 means that no version information is available, so the caller must make safe assumptions about the object's real version.</p>

<p><b>display_t</b> will always return version 0.</p>

<p><b>Returns</b></p>
<p>The protocol object version of the proxy or 0</p> <h3><b>wrapper_type</b> wayland::proxy_t::get_wrapper_type () const [inline], [inherited]</h3>
<p>Get the type of a proxy object.</p>
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; zwp_linux_dmabuf_v1_t::on_format ()</h3>
<p>supported buffer format</p>
<p><b>Parameters</b></p>
<p><i>format</i> DRM_FORMAT code</p>
<p>This event advertises one buffer format that the server supports. All the supported formats are advertised once when the client binds to this interface. A roundtrip after binding guarantees that the client has received all supported formats.</p>

<p>For the definition of the format codes, see the zwp_linux_buffer_params_v1::create request.</p>

<p>Starting version 4, the format event is deprecated and must not be sent by compositors. Instead, use get_default_feedback or get_surface_feedback.</p>
<p>Definition at line <b>5248</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t, uint32_t)&gt; &amp; zwp_linux_dmabuf_v1_t::on_modifier ()</h3>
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
<p>Definition at line <b>5253</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::zwp_linux_dmabuf_v1_t::create_params_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>create_params</b> function.</p>
<p>Definition at line <b>1557</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_linux_dmabuf_v1_t::get_default_feedback_since_version = 4 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>get_default_feedback</b> function.</p>
<p>Definition at line <b>1571</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_linux_dmabuf_v1_t::get_surface_feedback_since_version = 4 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>get_surface_feedback</b> function.</p>
<p>Definition at line <b>1593</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
