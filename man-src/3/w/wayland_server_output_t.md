---
title: "wayland_server_output_t(3)"
name: "wayland_server_output_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_output_t/"
description: "wayland::server::output_t – compositor output region"
---

<p>wayland::server::output_t – compositor output region</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_release ()
release the output object void geometry (int32_t x, int32_t y, int32_t physical_width, int32_t physical_height, output_subpixel const &amp;subpixel, std::string const &amp;make, std::string const &amp;model, output_transform const &amp;transform, bool post=true)
properties of the output void mode (output_mode const &amp;flags, int32_t width, int32_t height, int32_t refresh, bool post=true)
advertise available modes for the output void done (bool post=true)
sent all information about output bool can_done () const
Check whether the done function is available with the currently bound version of the protocol. void scale (int32_t factor, bool post=true)
output scaling properties bool can_scale () const
Check whether the scale function is available with the currently bound version of the protocol. void name (std::string const &amp;name, bool post=true)
name of this output bool can_name () const
Check whether the name function is available with the currently bound version of the protocol. void description (std::string const &amp;description, bool post=true)
human-readable description of this output bool can_description () const
Check whether the description function is available with the currently bound version of the protocol. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t geometry_since_version = 1 Minimum protocol version required for the geometry function. static constexpr std::uint32_t mode_since_version = 1 Minimum protocol version required for the mode function. static constexpr std::uint32_t done_since_version = 2 Minimum protocol version required for the done function. static constexpr std::uint32_t scale_since_version = 2 Minimum protocol version required for the scale function. static constexpr std::uint32_t name_since_version = 4 Minimum protocol version required for the name function. static constexpr std::uint32_t description_since_version = 4 Minimum protocol version required for the description function.</p><h2>Detailed Description</h2>
<p>compositor output region</p>
<p>An output describes part of the compositor geometry. The compositor works in the 'compositor coordinate system' and an output corresponds to a rectangular area in that space that is actually visible. This typically corresponds to a monitor that displays part of the compositor space. This object is published as global during start up, or when a monitor is hotplugged.</p>
<p>Definition at line <b>3706</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>bool output_t::can_description () const</h3>
<p>Check whether the <b>description</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2993</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool output_t::can_done () const</h3>
<p>Check whether the <b>done</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2963</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool output_t::can_name () const</h3>
<p>Check whether the <b>name</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2983</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool output_t::can_scale () const</h3>
<p>Check whether the <b>scale</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2973</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void output_t::description (std::string const &amp; description, bool post = true)</h3>
<p>human-readable description of this output</p>
<p><b>Parameters</b></p>
<p><i>description</i> output description</p>
<p>Many compositors can produce human-readable descriptions of their outputs. The client may wish to know this description as well, e.g. for output selection purposes.</p>

<p>The description is a UTF-8 string with no convention defined for its contents. The description is not guaranteed to be unique among all wl_output globals. Examples might include 'Foocorp 11&quot; Display' or 'Virtual X11 output via :1'.</p>

<p>The description event is sent after binding the output object and whenever the description changes. The description is optional, and may not be sent at all.</p>

<p>The description event will be followed by a done event.</p>
<p>Definition at line <b>2988</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void output_t::done (bool post = true)</h3>
<p>sent all information about output This event is sent after all other properties have been sent after binding to the output object and after any other property changes done after that. This allows changes to the output properties to be seen as atomic, even if they happen via multiple events.</p>
<p>Definition at line <b>2958</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void output_t::geometry (int32_t x, int32_t y, int32_t physical_width, int32_t physical_height, output_subpixel const &amp; subpixel, std::string const &amp; make, std::string const &amp; model, <b>output_transform</b> const &amp; transform, bool post = true)</h3>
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
<p>Definition at line <b>2948</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void output_t::mode (<b>output_mode</b> const &amp; flags, int32_t width, int32_t height, int32_t refresh, bool post = true)</h3>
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
<p>Definition at line <b>2953</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void output_t::name (std::string const &amp; name, bool post = true)</h3>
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
<p>Definition at line <b>2978</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; output_t::on_release ()</h3>
<p>release the output object Using this request a client can tell the server that it is not going to use the output object anymore.</p>
<p>Definition at line <b>2942</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void output_t::scale (int32_t factor, bool post = true)</h3>
<p>output scaling properties</p>
<p><b>Parameters</b></p>
<p><i>factor</i> scaling factor of output</p>
<p>This event contains scaling geometry information that is not in the geometry event. It may be sent after binding the output object or if the output scale changes later. If it is not sent, the client should assume a scale of 1.</p>

<p>A scale larger than 1 means that the compositor will automatically scale surface buffers by this amount when rendering. This is used for very high resolution displays where applications rendering at the native resolution would be too small to be legible.</p>

<p>It is intended that scaling aware clients track the current output of a surface, and if it is on a scaled output it should use wl_surface.set_buffer_scale with the scale of the output. That way the compositor can avoid scaling the surface, and the client can supply a higher detail image.</p>

<p>The scale event will be followed by a done event.</p>
<p>Definition at line <b>2968</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::output_t::description_since_version = 4 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>description</b> function.</p>
<p>Definition at line <b>3944</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::output_t::done_since_version = 2 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>done</b> function.</p>
<p>Definition at line <b>3834</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::output_t::geometry_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>geometry</b> function.</p>
<p>Definition at line <b>3772</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::output_t::mode_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>mode</b> function.</p>
<p>Definition at line <b>3819</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::output_t::name_since_version = 4 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>name</b> function.</p>
<p>Definition at line <b>3914</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::output_t::scale_since_version = 2 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>scale</b> function.</p>
<p>Definition at line <b>3870</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
