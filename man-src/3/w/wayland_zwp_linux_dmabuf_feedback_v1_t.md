---
title: "wayland_zwp_linux_dmabuf_feedback_v1_t(3)"
name: "wayland_zwp_linux_dmabuf_feedback_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zwp_linux_dmabuf_feedback_v1_t/"
description: "wayland::zwp_linux_dmabuf_feedback_v1_t – dmabuf feedback"
---

<p>wayland::zwp_linux_dmabuf_feedback_v1_t – dmabuf feedback</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>std::function&lt; void()&gt; &amp; on_done () all feedback has been sent std::function&lt; void(int, uint32_t)&gt; &amp; on_format_table () format and modifier table std::function&lt; void(array_t)&gt; &amp; on_main_device () preferred main device std::function&lt; void()&gt; &amp; on_tranche_done () a preference tranche has been sent std::function&lt; void(array_t)&gt; &amp; on_tranche_target_device () target device std::function&lt; void(array_t)&gt; &amp; on_tranche_formats () supported buffer format modifier std::function&lt; void(zwp_linux_dmabuf_feedback_v1_tranche_flags)&gt; &amp; on_tranche_flags () tranche flags uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h2>Detailed Description</h2>
<p>dmabuf feedback</p>
<p>This object advertises dmabuf parameters feedback. This includes the preferred devices and the supported formats/modifiers.</p>

<p>The parameters are sent once when this object is created and whenever they change. The done event is always sent once after all parameters have been sent. When a single parameter changes, all parameters are re-sent by the compositor.</p>

<p>Compositors can re-send the parameters when the current client buffer allocations are sub-optimal. Compositors should not re-send the parameters if re-allocating the buffers would not result in a more optimal configuration. In particular, compositors should avoid sending the exact same parameters multiple times in a row.</p>

<p>The tranche_target_device and tranche_modifier events are grouped by tranches of preference. For each tranche, a tranche_target_device, one tranche_flags and one or more tranche_modifier events are sent, followed by a tranche_done event finishing the list. The tranches are sent in descending order of preference. All formats and modifiers in the same tranche have the same preference.</p>

<p>To send parameters, the compositor sends one main_device event, tranches (each consisting of one tranche_target_device event, one tranche_flags event, tranche_modifier events and then a tranche_done event), then one done event.</p>
<p>Definition at line <b>1939</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
<p>Get the interface name (class) of a proxy object.</p>
<p><b>Returns</b></p>
<p>The interface name of the object associated with the proxy</p> <h3>uint32_t wayland::proxy_t::get_id () const [inherited]</h3>
<p>Get the id of a proxy object.</p>
<p><b>Returns</b></p>
<p>The id the object associated with the proxy</p> <h3>uint32_t wayland::proxy_t::get_version () const [inherited]</h3>
<p>Get the protocol object version of a proxy object. Gets the protocol object version of a proxy object, or 0 if the proxy was created with unversioned API.</p>

<p>A returned value of 0 means that no version information is available, so the caller must make safe assumptions about the object's real version.</p>

<p><b>display_t</b> will always return version 0.</p>

<p><b>Returns</b></p>
<p>The protocol object version of the proxy or 0</p> <h3><b>wrapper_type</b> wayland::proxy_t::get_wrapper_type () const [inline], [inherited]</h3>
<p>Get the type of a proxy object.</p>
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_linux_dmabuf_feedback_v1_t::on_done ()</h3>
<p>all feedback has been sent This event is sent after all parameters of a wp_linux_dmabuf_feedback object have been sent.</p>

<p>This allows changes to the wp_linux_dmabuf_feedback parameters to be seen as atomic, even if they happen via multiple events.</p>
<p>Definition at line <b>5429</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int, uint32_t)&gt; &amp; zwp_linux_dmabuf_feedback_v1_t::on_format_table ()</h3>
<p>format and modifier table</p>
<p><b>Parameters</b></p>
<p><i>fd</i> table file descriptor
<br/>
<i>size</i> table size, in bytes</p>
<p>This event provides a file descriptor which can be memory-mapped to access the format and modifier table.</p>

<p>The table contains a tightly packed array of consecutive format + modifier pairs. Each pair is 16 bytes wide. It contains a format as a 32-bit unsigned integer, followed by 4 bytes of unused padding, and a modifier as a 64-bit unsigned integer. The native endianness is used.</p>

<p>The client must map the file descriptor in read-only private mode.</p>

<p>Compositors are not allowed to mutate the table file contents once this event has been sent. Instead, compositors must create a new, separate table file and re-send feedback parameters. Compositors are allowed to store duplicate format + modifier pairs in the table.</p>
<p>Definition at line <b>5434</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(array_t)&gt; &amp; zwp_linux_dmabuf_feedback_v1_t::on_main_device ()</h3>
<p>preferred main device</p>
<p><b>Parameters</b></p>
<p><i>device</i> device dev_t value</p>
<p>This event advertises the main device that the server prefers to use when direct scan-out to the target device isn't possible. The advertised main device may be different for each wp_linux_dmabuf_feedback object, and may change over time.</p>

<p>There is exactly one main device. The compositor must send at least one preference tranche with tranche_target_device equal to main_device.</p>

<p>Clients need to create buffers that the main device can import and read from, otherwise creating the dmabuf wl_buffer will fail (see the wp_linux_buffer_params.create and create_immed requests for details). The main device will also likely be kept active by the compositor, so clients can use it instead of waking up another device for power savings.</p>

<p>In general the device is a DRM node. The DRM node type (primary vs. render) is unspecified. Clients must not rely on the compositor sending a particular node type. Clients cannot check two devices for equality by comparing the dev_t value.</p>

<p>If explicit modifiers are not supported and the client performs buffer allocations on a different device than the main device, then the client must force the buffer to have a linear layout.</p>
<p>Definition at line <b>5439</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_linux_dmabuf_feedback_v1_t::on_tranche_done ()</h3>
<p>a preference tranche has been sent This event splits tranche_target_device and tranche_modifier events in preference tranches. It is sent after a set of tranche_target_device and tranche_modifier events; it represents the end of a tranche. The next tranche will have a lower preference.</p>
<p>Definition at line <b>5444</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(zwp_linux_dmabuf_feedback_v1_tranche_flags)&gt; &amp; zwp_linux_dmabuf_feedback_v1_t::on_tranche_flags ()</h3>
<p>tranche flags</p>
<p><b>Parameters</b></p>
<p><i>flags</i> tranche flags</p>
<p>This event sets tranche-specific flags.</p>

<p>The scanout flag is a hint that direct scan-out may be attempted by the compositor on the target device if the client appropriately allocates a buffer. How to allocate a buffer that can be scanned out on the target device is implementation-defined.</p>

<p>This event is tied to a preference tranche, see the tranche_done event.</p>
<p>Definition at line <b>5459</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(array_t)&gt; &amp; zwp_linux_dmabuf_feedback_v1_t::on_tranche_formats ()</h3>
<p>supported buffer format modifier</p>
<p><b>Parameters</b></p>
<p><i>indices</i> array of 16-bit indexes</p>
<p>This event advertises the format + modifier combinations that the compositor supports.</p>

<p>It carries an array of indices, each referring to a format + modifier pair in the last received format table (see the format_table event). Each index is a 16-bit unsigned integer in native endianness.</p>

<p>For legacy support, DRM_FORMAT_MOD_INVALID is an allowed modifier. It indicates that the server can support the format with an implicit modifier. When a buffer has DRM_FORMAT_MOD_INVALID as its modifier, it is as if no explicit modifier is specified. The effective modifier will be derived from the dmabuf.</p>

<p>A compositor that sends valid modifiers and DRM_FORMAT_MOD_INVALID for a given format supports both explicit modifiers and implicit modifiers.</p>

<p>Compositors must not send duplicate format + modifier pairs within the same tranche or across two different tranches with the same target device and flags.</p>

<p>This event is tied to a preference tranche, see the tranche_done event.</p>

<p>For the definition of the format and modifier codes, see the wp_linux_buffer_params.create request.</p>
<p>Definition at line <b>5454</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(array_t)&gt; &amp; zwp_linux_dmabuf_feedback_v1_t::on_tranche_target_device ()</h3>
<p>target device</p>
<p><b>Parameters</b></p>
<p><i>device</i> device dev_t value</p>
<p>This event advertises the target device that the server prefers to use for a buffer created given this tranche. The advertised target device may be different for each preference tranche, and may change over time.</p>

<p>There is exactly one target device per tranche.</p>

<p>The target device may be a scan-out device, for example if the compositor prefers to directly scan-out a buffer created given this tranche. The target device may be a rendering device, for example if the compositor prefers to texture from said buffer.</p>

<p>The client can use this hint to allocate the buffer in a way that makes it accessible from the target device, ideally directly. The buffer must still be accessible from the main device, either through direct import or through a potentially more expensive fallback path. If the buffer can't be directly imported from the main device then clients must be prepared for the compositor changing the tranche priority or making wl_buffer creation fail (see the wp_linux_buffer_params.create and create_immed requests for details).</p>

<p>If the device is a DRM node, the DRM node type (primary vs. render) is unspecified. Clients must not rely on the compositor sending a particular node type. Clients cannot check two devices for equality by comparing the dev_t value.</p>

<p>This event is tied to a preference tranche, see the tranche_done event.</p>
<p>Definition at line <b>5449</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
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
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
