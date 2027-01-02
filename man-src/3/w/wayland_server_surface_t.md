---
title: "wayland_server_surface_t(3)"
name: "wayland_server_surface_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_surface_t/"
description: "wayland::server::surface_t – an onscreen surface"
---

<p>wayland::server::surface_t – an onscreen surface</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
delete surface std::function&lt; void(buffer_t, int32_t, int32_t)&gt; &amp; on_attach ()
set the surface contents std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; on_damage ()
mark part of the surface damaged std::function&lt; void(callback_t)&gt; &amp; on_frame ()
request a frame throttling hint std::function&lt; void(region_t)&gt; &amp; on_set_opaque_region ()
set opaque region std::function&lt; void(region_t)&gt; &amp; on_set_input_region ()
set input region std::function&lt; void()&gt; &amp; on_commit ()
commit pending surface state std::function&lt; void(output_transform)&gt; &amp; on_set_buffer_transform ()
sets the buffer transformation std::function&lt; void(int32_t)&gt; &amp; on_set_buffer_scale ()
sets the buffer scaling factor std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; on_damage_buffer ()
mark part of the surface damaged using buffer coordinates std::function&lt; void(int32_t, int32_t)&gt; &amp; on_offset ()
set the surface contents offset void enter (output_t const &amp;output, bool post=true)
surface enters an output void leave (output_t const &amp;output, bool post=true)
surface leaves an output void post_invalid_scale (std::string const &amp;msg)
Post error: buffer scale value is invalid. void post_invalid_transform (std::string const &amp;msg)
Post error: buffer transform value is invalid. void post_invalid_size (std::string const &amp;msg)
Post error: buffer size is invalid. void post_invalid_offset (std::string const &amp;msg)
Post error: buffer offset is invalid. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t enter_since_version = 1 Minimum protocol version required for the enter function. static constexpr std::uint32_t leave_since_version = 1 Minimum protocol version required for the leave function.</p><h2>Detailed Description</h2>
<p>an onscreen surface</p>
<p>A surface is a rectangular area that may be displayed on zero or more outputs, and shown any number of times at the compositor's discretion. They can present wl_buffers, receive user input, and define a local coordinate system.</p>

<p>The size of a surface (and relative positions on it) is described in surface-local coordinates, which may differ from the buffer coordinates of the pixel content, in case a buffer_transform or a buffer_scale is used.</p>

<p>A surface without a &quot;role&quot; is fairly useless: a compositor does not know where, when or how to present it. The role is the purpose of a wl_surface. Examples of roles are a cursor for a pointer (as set by wl_pointer.set_cursor), a drag icon (wl_data_device.start_drag), a sub-surface (wl_subcompositor.get_subsurface), and a window as defined by a shell protocol (e.g. wl_shell.get_shell_surface).</p>

<p>A surface can have only one role at a time. Initially a wl_surface does not have a role. Once a wl_surface is given a role, it is set permanently for the whole lifetime of the wl_surface object. Giving the current role again is allowed, unless explicitly forbidden by the relevant interface specification.</p>

<p>Surface roles are given by requests in other interfaces such as wl_pointer.set_cursor. The request should explicitly mention that this request gives a role to a wl_surface. Often, this request also creates a new protocol object that represents the role and adds additional functionality to wl_surface. When a client wants to destroy a wl_surface, they must destroy this 'role object' before the wl_surface.</p>

<p>Destroying the role object does not remove the role from the wl_surface, but it may stop the wl_surface from &quot;playing the role&quot;. For instance, if a wl_subsurface object is destroyed, the wl_surface it was created for will be unmapped and forget its position and z-order. It is allowed to create a wl_subsurface for the same wl_surface again, but it is not allowed to use the wl_surface as a cursor (cursor is a different role than sub-surface, and role switching is not allowed).</p>
<p>Definition at line <b>2138</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void surface_t::enter (<b>output_t</b> const &amp; output, bool post = true)</h3>
<p>surface enters an output</p>
<p><b>Parameters</b></p>
<p><i>output</i> output entered by the surface</p>
<p>This is emitted whenever a surface's creation, movement, or resizing results in some part of it being within the scanout region of an output.</p>

<p>Note that a surface may be overlapping with zero or more outputs.</p>
<p>Definition at line <b>2475</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void surface_t::leave (<b>output_t</b> const &amp; output, bool post = true)</h3>
<p>surface leaves an output</p>
<p><b>Parameters</b></p>
<p><i>output</i> output left by the surface</p>
<p>This is emitted whenever a surface's creation, movement, or resizing results in it no longer having any part of it within the scanout region of an output.</p>

<p>Clients should not use the number of outputs the surface is on for frame throttling purposes. The surface might be hidden even if no leave event has been sent, and the compositor might expect new surface content updates even if no enter event has been sent. The frame event should be used instead.</p>
<p>Definition at line <b>2480</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>buffer_t</b>, int32_t, int32_t)&gt; &amp; surface_t::on_attach ()</h3>
<p>set the surface contents</p>
<p><b>Parameters</b></p>
<p><i>buffer</i> buffer of surface contents
<br/>
<i>x</i> surface-local x coordinate
<br/>
<i>y</i> surface-local y coordinate</p>
<p>Set a buffer as the content of this surface.</p>

<p>The new size of the surface is calculated based on the buffer size transformed by the inverse buffer_transform and the inverse buffer_scale. This means that at commit time the supplied buffer size must be an integer multiple of the buffer_scale. If that's not the case, an invalid_size error is sent.</p>

<p>The x and y arguments specify the location of the new pending buffer's upper left corner, relative to the current buffer's upper left corner, in surface-local coordinates. In other words, the x and y, combined with the new surface size define in which directions the surface's size changes. Setting anything other than 0 as x and y arguments is discouraged, and should instead be replaced with using the separate wl_surface.offset request.</p>

<p>When the bound wl_surface version is 5 or higher, passing any non-zero x or y is a protocol violation, and will result in an 'invalid_offset' error being raised. To achieve equivalent semantics, use wl_surface.offset.</p>

<p>Surface contents are double-buffered state, see wl_surface.commit.</p>

<p>The initial surface contents are void; there is no content. wl_surface.attach assigns the given wl_buffer as the pending wl_buffer. wl_surface.commit makes the pending wl_buffer the new surface contents, and the size of the surface becomes the size calculated from the wl_buffer, as described above. After commit, there is no pending buffer until the next attach.</p>

<p>Committing a pending wl_buffer allows the compositor to read the pixels in the wl_buffer. The compositor may access the pixels at any time after the wl_surface.commit request. When the compositor will not access the pixels anymore, it will send the wl_buffer.release event. Only after receiving wl_buffer.release, the client may reuse the wl_buffer. A wl_buffer that has been attached and then replaced by another attach instead of committed will not receive a release event, and is not used by the compositor.</p>

<p>If a pending wl_buffer has been committed to more than one wl_surface, the delivery of wl_buffer.release events becomes undefined. A well behaved client should not rely on wl_buffer.release events in this case. Alternatively, a client could create multiple wl_buffer objects from the same backing storage or use wp_linux_buffer_release.</p>

<p>Destroying the wl_buffer after wl_buffer.release does not change the surface contents. Destroying the wl_buffer before wl_buffer.release is allowed as long as the underlying buffer storage isn't re-used (this can happen e.g. on client process termination). However, if the client destroys the wl_buffer before receiving the wl_buffer.release event and mutates the underlying buffer storage, the surface contents become undefined immediately.</p>

<p>If wl_surface.attach is sent with a NULL wl_buffer, the following wl_surface.commit will remove the surface content.</p>
<p>Definition at line <b>2415</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; surface_t::on_commit ()</h3>
<p>commit pending surface state Surface state (input, opaque, and damage regions, attached buffers, etc.) is double-buffered. Protocol requests modify the pending state, as opposed to the current state in use by the compositor. A commit request atomically applies all pending state, replacing the current state. After commit, the new pending state is as documented for each related request.</p>

<p>On commit, a pending wl_buffer is applied first, and all other state second. This means that all coordinates in double-buffered state are relative to the new wl_buffer coming into use, except for wl_surface.attach itself. If there is no pending wl_buffer, the coordinates are relative to the current surface contents.</p>

<p>All requests that need a commit to become effective are documented to affect double-buffered state.</p>

<p>Other interfaces may add further double-buffered surface state.</p>
<p>Definition at line <b>2445</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; surface_t::on_damage ()</h3>
<p>mark part of the surface damaged</p>
<p><b>Parameters</b></p>
<p><i>x</i> surface-local x coordinate
<br/>
<i>y</i> surface-local y coordinate
<br/>
<i>width</i> width of damage rectangle
<br/>
<i>height</i> height of damage rectangle</p>
<p>This request is used to describe the regions where the pending buffer is different from the current surface contents, and where the surface therefore needs to be repainted. The compositor ignores the parts of the damage that fall outside of the surface.</p>

<p>Damage is double-buffered state, see wl_surface.commit.</p>

<p>The damage rectangle is specified in surface-local coordinates, where x and y specify the upper left corner of the damage rectangle.</p>

<p>The initial value for pending damage is empty: no damage. wl_surface.damage adds pending damage: the new pending damage is the union of old pending damage and the given rectangle.</p>

<p>wl_surface.commit assigns pending damage as the current damage, and clears pending damage. The server will clear the current damage as it repaints the surface.</p>

<p>Note! New clients should not use this request. Instead damage can be posted with wl_surface.damage_buffer which uses buffer coordinates instead of surface coordinates.</p>
<p>Definition at line <b>2421</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; surface_t::on_damage_buffer ()</h3>
<p>mark part of the surface damaged using buffer coordinates</p>
<p><b>Parameters</b></p>
<p><i>x</i> buffer-local x coordinate
<br/>
<i>y</i> buffer-local y coordinate
<br/>
<i>width</i> width of damage rectangle
<br/>
<i>height</i> height of damage rectangle</p>
<p>This request is used to describe the regions where the pending buffer is different from the current surface contents, and where the surface therefore needs to be repainted. The compositor ignores the parts of the damage that fall outside of the surface.</p>

<p>Damage is double-buffered state, see wl_surface.commit.</p>

<p>The damage rectangle is specified in buffer coordinates, where x and y specify the upper left corner of the damage rectangle.</p>

<p>The initial value for pending damage is empty: no damage. wl_surface.damage_buffer adds pending damage: the new pending damage is the union of old pending damage and the given rectangle.</p>

<p>wl_surface.commit assigns pending damage as the current damage, and clears pending damage. The server will clear the current damage as it repaints the surface.</p>

<p>This request differs from wl_surface.damage in only one way - it takes damage in buffer coordinates instead of surface-local coordinates. While this generally is more intuitive than surface coordinates, it is especially desirable when using wp_viewport or when a drawing library (like EGL) is unaware of buffer scale and buffer transform.</p>

<p>Note: Because buffer transformation changes and damage requests may be interleaved in the protocol stream, it is impossible to determine the actual mapping between surface and buffer damage until wl_surface.commit time. Therefore, compositors wishing to take both kinds of damage into account will have to accumulate damage from the two requests separately and only transform from one to the other after receiving the wl_surface.commit.</p>
<p>Definition at line <b>2463</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; surface_t::on_destroy ()</h3>
<p>delete surface Deletes the surface and invalidates its object ID.</p>
<p>Definition at line <b>2409</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>callback_t</b>)&gt; &amp; surface_t::on_frame ()</h3>
<p>request a frame throttling hint</p>
<p><b>Parameters</b></p>
<p><i>callback</i> callback object for the frame request</p>
<p>Request a notification when it is a good time to start drawing a new frame, by creating a frame callback. This is useful for throttling redrawing operations, and driving animations.</p>

<p>When a client is animating on a wl_surface, it can use the 'frame' request to get notified when it is a good time to draw and commit the next frame of animation. If the client commits an update earlier than that, it is likely that some updates will not make it to the display, and the client is wasting resources by drawing too often.</p>

<p>The frame request will take effect on the next wl_surface.commit. The notification will only be posted for one frame unless requested again. For a wl_surface, the notifications are posted in the order the frame requests were committed.</p>

<p>The server must send the notifications so that a client will not send excessive updates, while still allowing the highest possible update rate for clients that wait for the reply before drawing again. The server should give some time for the client to draw and commit after sending the frame callback events to let it hit the next output refresh.</p>

<p>A server should avoid signaling the frame callbacks if the surface is not visible in any way, e.g. the surface is off-screen, or completely obscured by other opaque surfaces.</p>

<p>The object returned by this request will be destroyed by the compositor after the callback is fired and as such the client must not attempt to use it after that point.</p>

<p>The callback_data passed in the callback is the current time, in milliseconds, with an undefined base.</p>
<p>Definition at line <b>2427</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t)&gt; &amp; surface_t::on_offset ()</h3>
<p>set the surface contents offset</p>
<p><b>Parameters</b></p>
<p><i>x</i> surface-local x coordinate
<br/>
<i>y</i> surface-local y coordinate</p>
<p>The x and y arguments specify the location of the new pending buffer's upper left corner, relative to the current buffer's upper left corner, in surface-local coordinates. In other words, the x and y, combined with the new surface size define in which directions the surface's size changes.</p>

<p>Surface location offset is double-buffered state, see wl_surface.commit.</p>

<p>This request is semantically equivalent to and the replaces the x and y arguments in the wl_surface.attach request in wl_surface versions prior to 5. See wl_surface.attach for details.</p>
<p>Definition at line <b>2469</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(int32_t)&gt; &amp; surface_t::on_set_buffer_scale ()</h3>
<p>sets the buffer scaling factor</p>
<p><b>Parameters</b></p>
<p><i>scale</i> positive scale for interpreting buffer contents</p>
<p>This request sets an optional scaling factor on how the compositor interprets the contents of the buffer attached to the window.</p>

<p>Buffer scale is double-buffered state, see wl_surface.commit.</p>

<p>A newly created surface has its buffer scale set to 1.</p>

<p>wl_surface.set_buffer_scale changes the pending buffer scale. wl_surface.commit copies the pending buffer scale to the current one. Otherwise, the pending and current values are never changed.</p>

<p>The purpose of this request is to allow clients to supply higher resolution buffer data for use on high resolution outputs. It is intended that you pick the same buffer scale as the scale of the output that the surface is displayed on. This means the compositor can avoid scaling when rendering the surface on that output.</p>

<p>Note that if the scale is larger than 1, then you have to attach a buffer that is larger (by a factor of scale in each dimension) than the desired surface size.</p>

<p>If scale is not positive the invalid_scale protocol error is raised.</p>
<p>Definition at line <b>2457</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>output_transform</b>)&gt; &amp; surface_t::on_set_buffer_transform ()</h3>
<p>sets the buffer transformation</p>
<p><b>Parameters</b></p>
<p><i>transform</i> transform for interpreting buffer contents</p>
<p>This request sets an optional transformation on how the compositor interprets the contents of the buffer attached to the surface. The accepted values for the transform parameter are the values for wl_output.transform.</p>

<p>Buffer transform is double-buffered state, see wl_surface.commit.</p>

<p>A newly created surface has its buffer transformation set to normal.</p>

<p>wl_surface.set_buffer_transform changes the pending buffer transformation. wl_surface.commit copies the pending buffer transformation to the current one. Otherwise, the pending and current values are never changed.</p>

<p>The purpose of this request is to allow clients to render content according to the output transform, thus permitting the compositor to use certain optimizations even if the display is rotated. Using hardware overlays and scanning out a client buffer for fullscreen surfaces are examples of such optimizations. Those optimizations are highly dependent on the compositor implementation, so the use of this request should be considered on a case-by-case basis.</p>

<p>Note that if the transform value includes 90 or 270 degree rotation, the width of the buffer will become the surface height and the height of the buffer will become the surface width.</p>

<p>If transform is not one of the values from the wl_output.transform enum the invalid_transform protocol error is raised.</p>
<p>Definition at line <b>2451</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>region_t</b>)&gt; &amp; surface_t::on_set_input_region ()</h3>
<p>set input region</p>
<p><b>Parameters</b></p>
<p><i>region</i> input region of the surface</p>
<p>This request sets the region of the surface that can receive pointer and touch events.</p>

<p>Input events happening outside of this region will try the next surface in the server surface stack. The compositor ignores the parts of the input region that fall outside of the surface.</p>

<p>The input region is specified in surface-local coordinates.</p>

<p>Input region is double-buffered state, see wl_surface.commit.</p>

<p>wl_surface.set_input_region changes the pending input region. wl_surface.commit copies the pending region to the current region. Otherwise the pending and current regions are never changed, except cursor and icon surfaces are special cases, see wl_pointer.set_cursor and wl_data_device.start_drag.</p>

<p>The initial value for an input region is infinite. That means the whole surface will accept input. Setting the pending input region has copy semantics, and the wl_region object can be destroyed immediately. A NULL wl_region causes the input region to be set to infinite.</p>
<p>Definition at line <b>2439</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>region_t</b>)&gt; &amp; surface_t::on_set_opaque_region ()</h3>
<p>set opaque region</p>
<p><b>Parameters</b></p>
<p><i>region</i> opaque region of the surface</p>
<p>This request sets the region of the surface that contains opaque content.</p>

<p>The opaque region is an optimization hint for the compositor that lets it optimize the redrawing of content behind opaque regions. Setting an opaque region is not required for correct behaviour, but marking transparent content as opaque will result in repaint artifacts.</p>

<p>The opaque region is specified in surface-local coordinates.</p>

<p>The compositor ignores the parts of the opaque region that fall outside of the surface.</p>

<p>Opaque region is double-buffered state, see wl_surface.commit.</p>

<p>wl_surface.set_opaque_region changes the pending opaque region. wl_surface.commit copies the pending region to the current region. Otherwise, the pending and current regions are never changed.</p>

<p>The initial value for an opaque region is empty. Setting the pending opaque region has copy semantics, and the wl_region object can be destroyed immediately. A NULL wl_region causes the pending opaque region to be set to empty.</p>
<p>Definition at line <b>2433</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void surface_t::post_invalid_offset (std::string const &amp; msg)</h3>
<p>Post error: buffer offset is invalid.</p>
<p>Definition at line <b>2500</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void surface_t::post_invalid_scale (std::string const &amp; msg)</h3>
<p>Post error: buffer scale value is invalid.</p>
<p>Definition at line <b>2485</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void surface_t::post_invalid_size (std::string const &amp; msg)</h3>
<p>Post error: buffer size is invalid.</p>
<p>Definition at line <b>2495</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void surface_t::post_invalid_transform (std::string const &amp; msg)</h3>
<p>Post error: buffer transform value is invalid.</p>
<p>Definition at line <b>2490</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::surface_t::enter_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>enter</b> function.</p>
<p>Definition at line <b>2541</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::surface_t::leave_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>leave</b> function.</p>
<p>Definition at line <b>2561</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
