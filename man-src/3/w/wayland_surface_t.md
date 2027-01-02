---
title: "wayland_surface_t(3)"
name: "wayland_surface_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_surface_t/"
description: "wayland::surface_t – an onscreen surface"
---

<p>wayland::surface_t – an onscreen surface</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void attach (buffer_t const &amp;buffer, int32_t x, int32_t y) set the surface contents void damage (int32_t x, int32_t y, int32_t width, int32_t height) mark part of the surface damaged callback_t frame () request a frame throttling hint void set_opaque_region (region_t const &amp;region) set opaque region void set_input_region (region_t const &amp;region) set input region void commit () commit pending surface state void set_buffer_transform (output_transform const &amp;transform) sets the buffer transformation bool can_set_buffer_transform () const Check whether the set_buffer_transform function is available with the currently bound version of the protocol. void set_buffer_scale (int32_t scale) sets the buffer scaling factor bool can_set_buffer_scale () const Check whether the set_buffer_scale function is available with the currently bound version of the protocol. void damage_buffer (int32_t x, int32_t y, int32_t width, int32_t height) mark part of the surface damaged using buffer coordinates bool can_damage_buffer () const Check whether the damage_buffer function is available with the currently bound version of the protocol. void offset (int32_t x, int32_t y) set the surface contents offset bool can_offset () const Check whether the offset function is available with the currently bound version of the protocol. std::function&lt; void(output_t)&gt; &amp; on_enter () surface enters an output std::function&lt; void(output_t)&gt; &amp; on_leave () surface leaves an output uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t attach_since_version = 1 Minimum protocol version required for the attach function. static constexpr std::uint32_t damage_since_version = 1 Minimum protocol version required for the damage function. static constexpr std::uint32_t frame_since_version = 1 Minimum protocol version required for the frame function. static constexpr std::uint32_t set_opaque_region_since_version = 1 Minimum protocol version required for the set_opaque_region function. static constexpr std::uint32_t set_input_region_since_version = 1 Minimum protocol version required for the set_input_region function. static constexpr std::uint32_t commit_since_version = 1 Minimum protocol version required for the commit function. static constexpr std::uint32_t set_buffer_transform_since_version = 2 Minimum protocol version required for the set_buffer_transform function. static constexpr std::uint32_t set_buffer_scale_since_version = 3 Minimum protocol version required for the set_buffer_scale function. static constexpr std::uint32_t damage_buffer_since_version = 4 Minimum protocol version required for the damage_buffer function. static constexpr std::uint32_t offset_since_version = 5 Minimum protocol version required for the offset function.</p><h2>Detailed Description</h2>
<p>an onscreen surface</p>
<p>A surface is a rectangular area that may be displayed on zero or more outputs, and shown any number of times at the compositor's discretion. They can present wl_buffers, receive user input, and define a local coordinate system.</p>

<p>The size of a surface (and relative positions on it) is described in surface-local coordinates, which may differ from the buffer coordinates of the pixel content, in case a buffer_transform or a buffer_scale is used.</p>

<p>A surface without a &quot;role&quot; is fairly useless: a compositor does not know where, when or how to present it. The role is the purpose of a wl_surface. Examples of roles are a cursor for a pointer (as set by wl_pointer.set_cursor), a drag icon (wl_data_device.start_drag), a sub-surface (wl_subcompositor.get_subsurface), and a window as defined by a shell protocol (e.g. wl_shell.get_shell_surface).</p>

<p>A surface can have only one role at a time. Initially a wl_surface does not have a role. Once a wl_surface is given a role, it is set permanently for the whole lifetime of the wl_surface object. Giving the current role again is allowed, unless explicitly forbidden by the relevant interface specification.</p>

<p>Surface roles are given by requests in other interfaces such as wl_pointer.set_cursor. The request should explicitly mention that this request gives a role to a wl_surface. Often, this request also creates a new protocol object that represents the role and adds additional functionality to wl_surface. When a client wants to destroy a wl_surface, they must destroy this 'role object' before the wl_surface.</p>

<p>Destroying the role object does not remove the role from the wl_surface, but it may stop the wl_surface from &quot;playing the role&quot;. For instance, if a wl_subsurface object is destroyed, the wl_surface it was created for will be unmapped and forget its position and z-order. It is allowed to create a wl_subsurface for the same wl_surface again, but it is not allowed to use the wl_surface as a cursor (cursor is a different role than sub-surface, and role switching is not allowed).</p>
<p><b>Examples</b> <br/> <b>egl.cpp</b>.</p>
<p>Definition at line <b>2005</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>Definition at line <b>117</b> of file <b>wayland-client.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void surface_t::attach (<b>buffer_t</b> const &amp; buffer, int32_t x, int32_t y)</h3>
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
<p>Definition at line <b>2693</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>wl_proxy * wayland::proxy_t::c_ptr () const [inherited]</h3>
<p>Get a pointer to the underlying C struct.</p>
<p><b>Returns</b></p>
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>bool surface_t::can_damage_buffer () const</h3>
<p>Check whether the <b>damage_buffer</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2757</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>bool surface_t::can_offset () const</h3>
<p>Check whether the <b>offset</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2768</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>bool surface_t::can_set_buffer_scale () const</h3>
<p>Check whether the <b>set_buffer_scale</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2746</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>bool surface_t::can_set_buffer_transform () const</h3>
<p>Check whether the <b>set_buffer_transform</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2735</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void surface_t::commit ()</h3>
<p>commit pending surface state Surface state (input, opaque, and damage regions, attached buffers, etc.) is double-buffered. Protocol requests modify the pending state, as opposed to the current state in use by the compositor. A commit request atomically applies all pending state, replacing the current state. After commit, the new pending state is as documented for each related request.</p>

<p>On commit, a pending wl_buffer is applied first, and all other state second. This means that all coordinates in double-buffered state are relative to the new wl_buffer coming into use, except for wl_surface.attach itself. If there is no pending wl_buffer, the coordinates are relative to the current surface contents.</p>

<p>All requests that need a commit to become effective are documented to affect double-buffered state.</p>

<p>Other interfaces may add further double-buffered surface state.</p>
<p>Definition at line <b>2724</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void surface_t::damage (int32_t x, int32_t y, int32_t width, int32_t height)</h3>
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
<p>Definition at line <b>2699</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void surface_t::damage_buffer (int32_t x, int32_t y, int32_t width, int32_t height)</h3>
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
<p>Definition at line <b>2752</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3><b>callback_t</b> surface_t::frame ()</h3>
<p>request a frame throttling hint</p>
<p><b>Returns</b></p>
<p>callback object for the frame request</p>
<p>Request a notification when it is a good time to start drawing a new frame, by creating a frame callback. This is useful for throttling redrawing operations, and driving animations.</p>

<p>When a client is animating on a wl_surface, it can use the 'frame' request to get notified when it is a good time to draw and commit the next frame of animation. If the client commits an update earlier than that, it is likely that some updates will not make it to the display, and the client is wasting resources by drawing too often.</p>

<p>The frame request will take effect on the next wl_surface.commit. The notification will only be posted for one frame unless requested again. For a wl_surface, the notifications are posted in the order the frame requests were committed.</p>

<p>The server must send the notifications so that a client will not send excessive updates, while still allowing the highest possible update rate for clients that wait for the reply before drawing again. The server should give some time for the client to draw and commit after sending the frame callback events to let it hit the next output refresh.</p>

<p>A server should avoid signaling the frame callbacks if the surface is not visible in any way, e.g. the surface is off-screen, or completely obscured by other opaque surfaces.</p>

<p>The object returned by this request will be destroyed by the compositor after the callback is fired and as such the client must not attempt to use it after that point.</p>

<p>The callback_data passed in the callback is the current time, in milliseconds, with an undefined base.</p>
<p>Definition at line <b>2705</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>void surface_t::offset (int32_t x, int32_t y)</h3>
<p>set the surface contents offset</p>
<p><b>Parameters</b></p>
<p><i>x</i> surface-local x coordinate
<br/>
<i>y</i> surface-local y coordinate</p>
<p>The x and y arguments specify the location of the new pending buffer's upper left corner, relative to the current buffer's upper left corner, in surface-local coordinates. In other words, the x and y, combined with the new surface size define in which directions the surface's size changes.</p>

<p>Surface location offset is double-buffered state, see wl_surface.commit.</p>

<p>This request is semantically equivalent to and the replaces the x and y arguments in the wl_surface.attach request in wl_surface versions prior to 5. See wl_surface.attach for details.</p>
<p>Definition at line <b>2763</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>output_t</b>)&gt; &amp; surface_t::on_enter ()</h3>
<p>surface enters an output</p>
<p><b>Parameters</b></p>
<p><i>output</i> output entered by the surface</p>
<p>This is emitted whenever a surface's creation, movement, or resizing results in some part of it being within the scanout region of an output.</p>

<p>Note that a surface may be overlapping with zero or more outputs.</p>
<p>Definition at line <b>2774</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>output_t</b>)&gt; &amp; surface_t::on_leave ()</h3>
<p>surface leaves an output</p>
<p><b>Parameters</b></p>
<p><i>output</i> output left by the surface</p>
<p>This is emitted whenever a surface's creation, movement, or resizing results in it no longer having any part of it within the scanout region of an output.</p>

<p>Clients should not use the number of outputs the surface is on for frame throttling purposes. The surface might be hidden even if no leave event has been sent, and the compositor might expect new surface content updates even if no enter event has been sent. The frame event should be used instead.</p>
<p>Definition at line <b>2779</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void surface_t::set_buffer_scale (int32_t scale)</h3>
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
<p>Definition at line <b>2741</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void surface_t::set_buffer_transform (<b>output_transform</b> const &amp; transform)</h3>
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
<p>Definition at line <b>2730</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void surface_t::set_input_region (<b>region_t</b> const &amp; region)</h3>
<p>set input region</p>
<p><b>Parameters</b></p>
<p><i>region</i> input region of the surface</p>
<p>This request sets the region of the surface that can receive pointer and touch events.</p>

<p>Input events happening outside of this region will try the next surface in the server surface stack. The compositor ignores the parts of the input region that fall outside of the surface.</p>

<p>The input region is specified in surface-local coordinates.</p>

<p>Input region is double-buffered state, see wl_surface.commit.</p>

<p>wl_surface.set_input_region changes the pending input region. wl_surface.commit copies the pending region to the current region. Otherwise the pending and current regions are never changed, except cursor and icon surfaces are special cases, see wl_pointer.set_cursor and wl_data_device.start_drag.</p>

<p>The initial value for an input region is infinite. That means the whole surface will accept input. Setting the pending input region has copy semantics, and the wl_region object can be destroyed immediately. A NULL wl_region causes the input region to be set to infinite.</p>
<p>Definition at line <b>2718</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void surface_t::set_opaque_region (<b>region_t</b> const &amp; region)</h3>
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
<p>Definition at line <b>2712</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::surface_t::attach_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>attach</b> function.</p>
<p>Definition at line <b>2096</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::surface_t::commit_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>commit</b> function.</p>
<p>Definition at line <b>2269</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::surface_t::damage_buffer_since_version = 4 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>damage_buffer</b> function.</p>
<p>Definition at line <b>2399</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::surface_t::damage_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>damage</b> function.</p>
<p>Definition at line <b>2131</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::surface_t::frame_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>frame</b> function.</p>
<p>Definition at line <b>2174</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::surface_t::offset_since_version = 5 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>offset</b> function.</p>
<p>Definition at line <b>2428</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::surface_t::set_buffer_scale_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_buffer_scale</b> function.</p>
<p>Definition at line <b>2348</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::surface_t::set_buffer_transform_since_version = 2 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_buffer_transform</b> function.</p>
<p>Definition at line <b>2309</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::surface_t::set_input_region_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_input_region</b> function.</p>
<p>Definition at line <b>2242</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::surface_t::set_opaque_region_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_opaque_region</b> function.</p>
<p>Definition at line <b>2209</b> of file <b>wayland-client-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
