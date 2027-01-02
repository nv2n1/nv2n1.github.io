---
title: "wayland_output_t(3)"
name: "wayland_output_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_output_t/"
description: "wayland::output_t – compositor output region"
---

<p>wayland::output_t – compositor output region</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void release () release the output object bool can_release () const Check whether the release function is available with the currently bound version of the protocol. std::function&lt; void(int32_t, int32_t, int32_t, int32_t, output_subpixel, std::string, std::string, output_transform)&gt; &amp; on_geometry () properties of the output std::function&lt; void(output_mode, int32_t, int32_t, int32_t)&gt; &amp; on_mode () advertise available modes for the output std::function&lt; void()&gt; &amp; on_done () sent all information about output std::function&lt; void(int32_t)&gt; &amp; on_scale () output scaling properties std::function&lt; void(std::string)&gt; &amp; on_name () name of this output std::function&lt; void(std::string)&gt; &amp; on_description () human-readable description of this output uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t release_since_version = 3 Minimum protocol version required for the release function.</p><h2>Detailed Description</h2>
<p>compositor output region</p>
<p>An output describes part of the compositor geometry. The compositor works in the 'compositor coordinate system' and an output corresponds to a rectangular area in that space that is actually visible. This typically corresponds to a monitor that displays part of the compositor space. This object is published as global during start up, or when a monitor is hotplugged.</p>
<p>Definition at line <b>3484</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>bool output_t::can_release () const</h3>
<p>Check whether the <b>release</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>3368</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; output_t::on_description ()</h3>
<p>human-readable description of this output</p>
<p><b>Parameters</b></p>
<p><i>description</i> output description</p>
<p>Many compositors can produce human-readable descriptions of their outputs. The client may wish to know this description as well, e.g. for output selection purposes.</p>

<p>The description is a UTF-8 string with no convention defined for its contents. The description is not guaranteed to be unique among all wl_output globals. Examples might include 'Foocorp 11&quot; Display' or 'Virtual X11 output via :1'.</p>

<p>The description event is sent after binding the output object and whenever the description changes. The description is optional, and may not be sent at all.</p>

<p>The description event will be followed by a done event.</p>
<p>Definition at line <b>3399</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; output_t::on_done ()</h3>
<p>sent all information about output This event is sent after all other properties have been sent after binding to the output object and after any other property changes done after that. This allows changes to the output properties to be seen as atomic, even if they happen via multiple events.</p>
<p>Definition at line <b>3384</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t, int32_t, int32_t, output_subpixel, std::string, std::string, <b>output_transform</b>)&gt; &amp; output_t::on_geometry ()</h3>
<p>properties of the output</p>
<p><b>Parameters</b></p>
<p><i>x</i> x position within the global compositor space
<br/>
<i>y</i> y position within the global compositor space
<br/>
<i>physical_width</i> width in millimeters of the output
<br/>
<i>physical_height</i> height in millimeters of the output
<br/>
<i>subpixel</i> subpixel orientation of the output
<br/>
<i>make</i> textual description of the manufacturer
<br/>
<i>model</i> textual description of the model
<br/>
<i>transform</i> transform that maps framebuffer to output</p>
<p>The geometry event describes geometric properties of the output. The event is sent when binding to the output object and whenever any of the properties change.</p>

<p>The physical size can be set to zero if it doesn't make sense for this output (e.g. for projectors or virtual outputs).</p>

<p>The geometry event will be followed by a done event (starting from version 2).</p>

<p>Note: wl_output only advertises partial information about the output position and identification. Some compositors, for instance those not implementing a desktop-style output layout or those exposing virtual outputs, might fake this information. Instead of using x and y, clients should use xdg_output.logical_position. Instead of using make and model, clients should use name and description.</p>
<p>Definition at line <b>3374</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>output_mode</b>, int32_t, int32_t, int32_t)&gt; &amp; output_t::on_mode ()</h3>
<p>advertise available modes for the output</p>
<p><b>Parameters</b></p>
<p><i>flags</i> bitfield of mode flags
<br/>
<i>width</i> width of the mode in hardware units
<br/>
<i>height</i> height of the mode in hardware units
<br/>
<i>refresh</i> vertical refresh rate in mHz</p>
<p>The mode event describes an available mode for the output.</p>

<p>The event is sent when binding to the output object and there will always be one mode, the current mode. The event is sent again if an output changes mode, for the mode that is now current. In other words, the current mode is always the last mode that was received with the current flag set.</p>

<p>Non-current modes are deprecated. A compositor can decide to only advertise the current mode and never send other modes. Clients should not rely on non-current modes.</p>

<p>The size of a mode is given in physical hardware units of the output device. This is not necessarily the same as the output size in the global compositor space. For instance, the output may be scaled, as described in wl_output.scale, or transformed, as described in wl_output.transform. Clients willing to retrieve the output size in the global compositor space should use xdg_output.logical_size instead.</p>

<p>The vertical refresh rate can be set to zero if it doesn't make sense for this output (e.g. for virtual outputs).</p>

<p>The mode event will be followed by a done event (starting from version 2).</p>

<p>Clients should not use the refresh rate to schedule frames. Instead, they should use the wl_surface.frame event or the presentation-time protocol.</p>

<p>Note: this information is not always meaningful for all outputs. Some compositors, such as those exposing virtual outputs, might fake the refresh rate or the size.</p>
<p>Definition at line <b>3379</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; output_t::on_name ()</h3>
<p>name of this output</p>
<p><b>Parameters</b></p>
<p><i>name</i> output name</p>
<p>Many compositors will assign user-friendly names to their outputs, show them to the user, allow the user to refer to an output, etc. The client may wish to know this name as well to offer the user similar behaviors.</p>

<p>The name is a UTF-8 string with no convention defined for its contents. Each name is unique among all wl_output globals. The name is only guaranteed to be unique for the compositor instance.</p>

<p>The same output name is used for all clients for a given wl_output global. Thus, the name can be shared across processes to refer to a specific wl_output global.</p>

<p>The name is not guaranteed to be persistent across sessions, thus cannot be used to reliably identify an output in e.g. configuration files.</p>

<p>Examples of names include 'HDMI-A-1', 'WL-1', 'X11-1', etc. However, do not assume that the name is a reflection of an underlying DRM connector, X11 connection, etc.</p>

<p>The name event is sent after binding the output object. This event is only sent once per output object, and the name does not change over the lifetime of the wl_output global.</p>

<p>Compositors may re-use the same output name if the wl_output global is destroyed and re-created later. Compositors should avoid re-using the same name if possible.</p>

<p>The name event will be followed by a done event.</p>
<p>Definition at line <b>3394</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(int32_t)&gt; &amp; output_t::on_scale ()</h3>
<p>output scaling properties</p>
<p><b>Parameters</b></p>
<p><i>factor</i> scaling factor of output</p>
<p>This event contains scaling geometry information that is not in the geometry event. It may be sent after binding the output object or if the output scale changes later. If it is not sent, the client should assume a scale of 1.</p>

<p>A scale larger than 1 means that the compositor will automatically scale surface buffers by this amount when rendering. This is used for very high resolution displays where applications rendering at the native resolution would be too small to be legible.</p>

<p>It is intended that scaling aware clients track the current output of a surface, and if it is on a scaled output it should use wl_surface.set_buffer_scale with the scale of the output. That way the compositor can avoid scaling the surface, and the client can supply a higher detail image.</p>

<p>The scale event will be followed by a done event.</p>
<p>Definition at line <b>3389</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void output_t::release ()</h3>
<p>release the output object Using this request a client can tell the server that it is not going to use the output object anymore.</p>
<p>Definition at line <b>3363</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::output_t::release_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>release</b> function.</p>
<p>Definition at line <b>3522</b> of file <b>wayland-client-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
