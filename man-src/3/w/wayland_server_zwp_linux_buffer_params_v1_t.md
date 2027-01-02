---
title: "wayland_server_zwp_linux_buffer_params_v1_t(3)"
name: "wayland_server_zwp_linux_buffer_params_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_linux_buffer_params_v1_t/"
description: "wayland::server::zwp_linux_buffer_params_v1_t – parameters for creating a dmabuf-based wl_buffer"
---

<p>wayland::server::zwp_linux_buffer_params_v1_t – parameters for creating a dmabuf-based wl_buffer</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
delete this object, used or not std::function&lt; void(int, uint32_t, uint32_t, uint32_t, uint32_t, uint32_t)&gt; &amp; on_add ()
add a dmabuf to the temporary set std::function&lt; void(int32_t, int32_t, uint32_t, zwp_linux_buffer_params_v1_flags)&gt; &amp; on_create ()
create a wl_buffer from the given dmabufs std::function&lt; void(buffer_t, int32_t, int32_t, uint32_t, zwp_linux_buffer_params_v1_flags)&gt; &amp; on_create_immed ()
immediately create a wl_buffer from the given dmabufs void created (bool post=true)
buffer creation succeeded void failed (bool post=true)
buffer creation failed void post_already_used (std::string const &amp;msg)
Post error: the dmabuf_batch object has already been used to create a wl_buffer. void post_plane_idx (std::string const &amp;msg)
Post error: plane index out of bounds. void post_plane_set (std::string const &amp;msg)
Post error: the plane index was already set. void post_incomplete (std::string const &amp;msg)
Post error: missing or too many planes to create a buffer. void post_invalid_format (std::string const &amp;msg)
Post error: format not supported. void post_invalid_dimensions (std::string const &amp;msg)
Post error: invalid width or height. void post_out_of_bounds (std::string const &amp;msg)
Post error: offset + stride * height goes out of dmabuf bounds. void post_invalid_wl_buffer (std::string const &amp;msg)
Post error: invalid wl_buffer resulted from importing dmabufs via the create_immed request on given buffer_params. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t created_since_version = 1 Minimum protocol version required for the created function. static constexpr std::uint32_t failed_since_version = 1 Minimum protocol version required for the failed function.</p><h2>Detailed Description</h2>
<p>parameters for creating a dmabuf-based wl_buffer</p>
<p>This temporary object is a collection of dmabufs and other parameters that together form a single logical buffer. The temporary object may eventually create one wl_buffer unless cancelled by destroying it before requesting 'create'.</p>

<p>Single-planar formats only require one dmabuf, however multi-planar formats may require more than one dmabuf. For all formats, an 'add' request must be called once per plane (even if the underlying dmabuf fd is identical).</p>

<p>You must use consecutive plane indices ('plane_idx' argument for 'add') from zero to the number of planes used by the drm_fourcc format code. All planes required by the format must be given exactly once, but can be given in any order. Each plane index can be set only once.</p>
<p>Definition at line <b>1791</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_linux_buffer_params_v1_t::created (bool post = true)</h3>
<p>buffer creation succeeded</p>
<p><b>Returns</b></p>
<p>the newly created wl_buffer</p>
<p>This event indicates that the attempted buffer creation was successful. It provides the new wl_buffer referencing the dmabuf(s).</p>

<p>Upon receiving this event, the client should destroy the zlinux_dmabuf_params object.</p>
<p>Definition at line <b>5029</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_linux_buffer_params_v1_t::failed (bool post = true)</h3>
<p>buffer creation failed This event indicates that the attempted buffer creation has failed. It usually means that one of the dmabuf constraints has not been fulfilled.</p>

<p>Upon receiving this event, the client should destroy the zlinux_buffer_params object.</p>
<p>Definition at line <b>5034</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(int, uint32_t, uint32_t, uint32_t, uint32_t, uint32_t)&gt; &amp; zwp_linux_buffer_params_v1_t::on_add ()</h3>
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
<p>Definition at line <b>5011</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t, uint32_t, zwp_linux_buffer_params_v1_flags)&gt; &amp; zwp_linux_buffer_params_v1_t::on_create ()</h3>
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
<p>Definition at line <b>5017</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>buffer_t</b>, int32_t, int32_t, uint32_t, zwp_linux_buffer_params_v1_flags)&gt; &amp; zwp_linux_buffer_params_v1_t::on_create_immed ()</h3>
<p>immediately create a wl_buffer from the given dmabufs</p>
<p><b>Parameters</b></p>
<p><i>buffer_id</i> id for the newly created wl_buffer
<br/>
<i>width</i> base plane width in pixels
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
<p>Definition at line <b>5023</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_linux_buffer_params_v1_t::on_destroy ()</h3>
<p>delete this object, used or not Cleans up the temporary data sent to the server for dmabuf-based wl_buffer creation.</p>
<p>Definition at line <b>5005</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_linux_buffer_params_v1_t::post_already_used (std::string const &amp; msg)</h3>
<p>Post error: the dmabuf_batch object has already been used to create a wl_buffer.</p>
<p>Definition at line <b>5039</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_linux_buffer_params_v1_t::post_incomplete (std::string const &amp; msg)</h3>
<p>Post error: missing or too many planes to create a buffer.</p>
<p>Definition at line <b>5054</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_linux_buffer_params_v1_t::post_invalid_dimensions (std::string const &amp; msg)</h3>
<p>Post error: invalid width or height.</p>
<p>Definition at line <b>5064</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_linux_buffer_params_v1_t::post_invalid_format (std::string const &amp; msg)</h3>
<p>Post error: format not supported.</p>
<p>Definition at line <b>5059</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_linux_buffer_params_v1_t::post_invalid_wl_buffer (std::string const &amp; msg)</h3>
<p>Post error: invalid wl_buffer resulted from importing dmabufs via the create_immed request on given buffer_params.</p>
<p>Definition at line <b>5074</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void zwp_linux_buffer_params_v1_t::post_out_of_bounds (std::string const &amp; msg)</h3>
<p>Post error: offset + stride * height goes out of dmabuf bounds.</p>
<p>Definition at line <b>5069</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_linux_buffer_params_v1_t::post_plane_idx (std::string const &amp; msg)</h3>
<p>Post error: plane index out of bounds.</p>
<p>Definition at line <b>5044</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_linux_buffer_params_v1_t::post_plane_set (std::string const &amp; msg)</h3>
<p>Post error: the plane index was already set.</p>
<p>Definition at line <b>5049</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_linux_buffer_params_v1_t::created_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>created</b> function.</p>
<p>Definition at line <b>1973</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_linux_buffer_params_v1_t::failed_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>failed</b> function.</p>
<p>Definition at line <b>1989</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
