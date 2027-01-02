---
title: "wayland_zwp_linux_buffer_params_v1_t(3)"
name: "wayland_zwp_linux_buffer_params_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zwp_linux_buffer_params_v1_t/"
description: "wayland::zwp_linux_buffer_params_v1_t – parameters for creating a dmabuf-based wl_buffer"
---

<p>wayland::zwp_linux_buffer_params_v1_t – parameters for creating a dmabuf-based wl_buffer</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void add (int fd, uint32_t plane_idx, uint32_t offset, uint32_t stride, uint32_t modifier_hi, uint32_t modifier_lo) add a dmabuf to the temporary set void create (int32_t width, int32_t height, uint32_t format, zwp_linux_buffer_params_v1_flags const &amp;flags) create a wl_buffer from the given dmabufs buffer_t create_immed (int32_t width, int32_t height, uint32_t format, zwp_linux_buffer_params_v1_flags const &amp;flags) immediately create a wl_buffer from the given dmabufs bool can_create_immed () const Check whether the create_immed function is available with the currently bound version of the protocol. std::function&lt; void(buffer_t)&gt; &amp; on_created () buffer creation succeeded std::function&lt; void()&gt; &amp; on_failed () buffer creation failed uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t add_since_version = 1 Minimum protocol version required for the add function. static constexpr std::uint32_t create_since_version = 1 Minimum protocol version required for the create function. static constexpr std::uint32_t create_immed_since_version = 2 Minimum protocol version required for the create_immed function.</p><h2>Detailed Description</h2>
<p>parameters for creating a dmabuf-based wl_buffer</p>
<p>This temporary object is a collection of dmabufs and other parameters that together form a single logical buffer. The temporary object may eventually create one wl_buffer unless cancelled by destroying it before requesting 'create'.</p>

<p>Single-planar formats only require one dmabuf, however multi-planar formats may require more than one dmabuf. For all formats, an 'add' request must be called once per plane (even if the underlying dmabuf fd is identical).</p>

<p>You must use consecutive plane indices ('plane_idx' argument for 'add') from zero to the number of planes used by the drm_fourcc format code. All planes required by the format must be given exactly once, but can be given in any order. Each plane index can be set only once.</p>
<p>Definition at line <b>1671</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>Definition at line <b>117</b> of file <b>wayland-client.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_linux_buffer_params_v1_t::add (int fd, uint32_t plane_idx, uint32_t offset, uint32_t stride, uint32_t modifier_hi, uint32_t modifier_lo)</h3>
<p>add a dmabuf to the temporary set</p>
<p><b>Parameters</b></p>
<p><i>fd</i> dmabuf fd
<br/>
<i>plane_idx</i> plane index
<br/>
<i>offset</i> offset in bytes
<br/>
<i>stride</i> stride in bytes
<br/>
<i>modifier_hi</i> high 32 bits of layout modifier
<br/>
<i>modifier_lo</i> low 32 bits of layout modifier</p>
<p>This request adds one dmabuf to the set in this zwp_linux_buffer_params_v1.</p>

<p>The 64-bit unsigned value combined from modifier_hi and modifier_lo is the dmabuf layout modifier. DRM AddFB2 ioctl calls this the fb modifier, which is defined in drm_mode.h of Linux UAPI. This is an opaque token. Drivers use this token to express tiling, compression, etc. driver-specific modifications to the base format defined by the DRM fourcc code.</p>

<p>Starting from version 4, the invalid_format protocol error is sent if the format + modifier pair was not advertised as supported.</p>

<p>This request raises the PLANE_IDX error if plane_idx is too large. The error PLANE_SET is raised if attempting to set a plane that was already set.</p>
<p>Definition at line <b>5324</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wl_proxy * wayland::proxy_t::c_ptr () const [inherited]</h3>
<p>Get a pointer to the underlying C struct.</p>
<p><b>Returns</b></p>
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>bool zwp_linux_buffer_params_v1_t::can_create_immed () const</h3>
<p>Check whether the <b>create_immed</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>5342</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_linux_buffer_params_v1_t::create (int32_t width, int32_t height, uint32_t format, zwp_linux_buffer_params_v1_flags const &amp; flags)</h3>
<p>create a wl_buffer from the given dmabufs</p>
<p><b>Parameters</b></p>
<p><i>width</i> base plane width in pixels
<br/>
<i>height</i> base plane height in pixels
<br/>
<i>format</i> DRM_FORMAT code
<br/>
<i>flags</i> see enum flags</p>
<p>This asks for creation of a wl_buffer from the added dmabuf buffers. The wl_buffer is not created immediately but returned via the 'created' event if the dmabuf sharing succeeds. The sharing may fail at runtime for reasons a client cannot predict, in which case the 'failed' event is triggered.</p>

<p>The 'format' argument is a DRM_FORMAT code, as defined by the libdrm's drm_fourcc.h. The Linux kernel's DRM sub-system is the authoritative source on how the format codes should work.</p>

<p>The 'flags' is a bitfield of the flags defined in enum &quot;flags&quot;. 'y_invert' means the that the image needs to be y-flipped.</p>

<p>Flag 'interlaced' means that the frame in the buffer is not progressive as usual, but interlaced. An interlaced buffer as supported here must always contain both top and bottom fields. The top field always begins on the first pixel row. The temporal ordering between the two fields is top field first, unless 'bottom_first' is specified. It is undefined whether 'bottom_first' is ignored if 'interlaced' is not set.</p>

<p>This protocol does not convey any information about field rate, duration, or timing, other than the relative ordering between the two fields in one buffer. A compositor may have to estimate the intended field rate from the incoming buffer rate. It is undefined whether the time of receiving wl_surface.commit with a new buffer attached, applying the wl_surface state, wl_surface.frame callback trigger, presentation, or any other point in the compositor cycle is used to measure the frame or field times. There is no support for detecting missed or late frames/fields/buffers either, and there is no support whatsoever for cooperating with interlaced compositor output.</p>

<p>The composited image quality resulting from the use of interlaced buffers is explicitly undefined. A compositor may use elaborate hardware features or software to deinterlace and create progressive output frames from a sequence of interlaced input buffers, or it may produce substandard image quality. However, compositors that cannot guarantee reasonable image quality in all cases are recommended to just reject all interlaced buffers.</p>

<p>Any argument errors, including non-positive width or height, mismatch between the number of planes and the format, bad format, bad offset or stride, may be indicated by fatal protocol errors: INCOMPLETE, INVALID_FORMAT, INVALID_DIMENSIONS, OUT_OF_BOUNDS.</p>

<p>Dmabuf import errors in the server that are not obvious client bugs are returned via the 'failed' event as non-fatal. This allows attempting dmabuf sharing and falling back in the client if it fails.</p>

<p>This request can be sent only once in the object's lifetime, after which the only legal request is destroy. This object should be destroyed after issuing a 'create' request. Attempting to use this object after issuing 'create' raises ALREADY_USED protocol error.</p>

<p>It is not mandatory to issue 'create'. If a client wants to cancel the buffer creation, it can just destroy this object.</p>
<p>Definition at line <b>5330</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3><b>buffer_t</b> zwp_linux_buffer_params_v1_t::create_immed (int32_t width, int32_t height, uint32_t format, zwp_linux_buffer_params_v1_flags const &amp; flags)</h3>
<p>immediately create a wl_buffer from the given dmabufs</p>
<p><b>Returns</b></p>
<p>id for the newly created wl_buffer</p>
<p><b>Parameters</b></p>
<p><i>width</i> base plane width in pixels
<br/>
<i>height</i> base plane height in pixels
<br/>
<i>format</i> DRM_FORMAT code
<br/>
<i>flags</i> see enum flags</p>
<p>This asks for immediate creation of a wl_buffer by importing the added dmabufs.</p>

<p>In case of import success, no event is sent from the server, and the wl_buffer is ready to be used by the client.</p>

<p>Upon import failure, either of the following may happen, as seen fit by the implementation:</p>
<dl> 
<dt>•</dt> 
<dd>the client is terminated with one of the following fatal protocol errors:</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>INCOMPLETE, INVALID_FORMAT, INVALID_DIMENSIONS, OUT_OF_BOUNDS, in case of argument errors such as mismatch between the number of planes and the format, bad format, non-positive width or height, or bad offset or stride.</dd> 
<dt> •</dt> 
<dd>INVALID_WL_BUFFER, in case the cause for failure is unknown or plaform specific.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>the server creates an invalid wl_buffer, marks it as failed and sends a 'failed' event to the client. The result of using this invalid wl_buffer as an argument in any request by the client is defined by the compositor implementation.</dd>
</dl>
<p>This takes the same arguments as a 'create' request, and obeys the same restrictions.</p>
<p>Definition at line <b>5336</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void(<b>buffer_t</b>)&gt; &amp; zwp_linux_buffer_params_v1_t::on_created ()</h3>
<p>buffer creation succeeded</p>
<p><b>Parameters</b></p>
<p><i>buffer</i> the newly created wl_buffer</p>
<p>This event indicates that the attempted buffer creation was successful. It provides the new wl_buffer referencing the dmabuf(s).</p>

<p>Upon receiving this event, the client should destroy the zlinux_dmabuf_params object.</p>
<p>Definition at line <b>5348</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_linux_buffer_params_v1_t::on_failed ()</h3>
<p>buffer creation failed This event indicates that the attempted buffer creation has failed. It usually means that one of the dmabuf constraints has not been fulfilled.</p>

<p>Upon receiving this event, the client should destroy the zlinux_buffer_params object.</p>
<p>Definition at line <b>5353</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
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
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::zwp_linux_buffer_params_v1_t::add_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>add</b> function.</p>
<p>Definition at line <b>1725</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_linux_buffer_params_v1_t::create_immed_since_version = 2 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>create_immed</b> function.</p>
<p>Definition at line <b>1836</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_linux_buffer_params_v1_t::create_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>create</b> function.</p>
<p>Definition at line <b>1798</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
