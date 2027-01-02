---
title: "wayland_server_zxdg_output_v1_t(3)"
name: "wayland_server_zxdg_output_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zxdg_output_v1_t/"
description: "wayland::server::zxdg_output_v1_t – compositor logical output region"
---

<p>wayland::server::zxdg_output_v1_t – compositor logical output region</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the xdg_output object void logical_position (int32_t x, int32_t y, bool post=true)
position of the output within the global compositor space void logical_size (int32_t width, int32_t height, bool post=true)
size of the output in the global compositor space void done (bool post=true)
all information about the output have been sent void name (std::string const &amp;name, bool post=true)
name of this output bool can_name () const
Check whether the name function is available with the currently bound version of the protocol. void description (std::string const &amp;description, bool post=true)
human-readable description of this output bool can_description () const
Check whether the description function is available with the currently bound version of the protocol. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t logical_position_since_version = 1 Minimum protocol version required for the logical_position function. static constexpr std::uint32_t logical_size_since_version = 1 Minimum protocol version required for the logical_size function. static constexpr std::uint32_t done_since_version = 1 Minimum protocol version required for the done function. static constexpr std::uint32_t name_since_version = 2 Minimum protocol version required for the name function. static constexpr std::uint32_t description_since_version = 2 Minimum protocol version required for the description function.</p><h2>Detailed Description</h2>
<p>compositor logical output region</p>
<p>An xdg_output describes part of the compositor geometry.</p>

<p>This typically corresponds to a monitor that displays part of the compositor space.</p>

<p>For objects version 3 onwards, after all xdg_output properties have been sent (when the object is created and when properties are updated), a wl_output.done event is sent. This allows changes to the output properties to be seen as atomic, even if they happen via multiple events.</p>
<p>Definition at line <b>8563</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>bool zxdg_output_v1_t::can_description () const</h3>
<p>Check whether the <b>description</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>8149</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>bool zxdg_output_v1_t::can_name () const</h3>
<p>Check whether the <b>name</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>8139</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_output_v1_t::description (std::string const &amp; description, bool post = true)</h3>
<p>human-readable description of this output</p>
<p><b>Parameters</b></p>
<p><i>description</i> output description</p>
<p>Many compositors can produce human-readable descriptions of their outputs. The client may wish to know this description as well, to communicate the user for various purposes.</p>

<p>The description is a UTF-8 string with no convention defined for its contents. Examples might include 'Foocorp 11&quot; Display' or 'Virtual X11 output via :1'.</p>

<p>The description event is sent after creating an xdg_output (see xdg_output_manager.get_xdg_output) and whenever the description changes. The description is optional, and may not be sent at all.</p>

<p>For objects of version 2 and lower, this event is only sent once per xdg_output, and the description does not change over the lifetime of the wl_output global.</p>
<p>Definition at line <b>8144</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_output_v1_t::done (bool post = true)</h3>
<p>all information about the output have been sent This event is sent after all other properties of an xdg_output have been sent.</p>

<p>This allows changes to the xdg_output properties to be seen as atomic, even if they happen via multiple events.</p>

<p>For objects version 3 onwards, this event is deprecated. Compositors are not required to send it anymore and must send wl_output.done instead.</p>
<p>Definition at line <b>8129</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void zxdg_output_v1_t::logical_position (int32_t x, int32_t y, bool post = true)</h3>
<p>position of the output within the global compositor space</p>
<p><b>Parameters</b></p>
<p><i>x</i> x position within the global compositor space
<br/>
<i>y</i> y position within the global compositor space</p>
<p>The position event describes the location of the wl_output within the global compositor space.</p>

<p>The logical_position event is sent after creating an xdg_output (see xdg_output_manager.get_xdg_output) and whenever the location of the output changes within the global compositor space.</p>
<p>Definition at line <b>8119</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_output_v1_t::logical_size (int32_t width, int32_t height, bool post = true)</h3>
<p>size of the output in the global compositor space</p>
<p><b>Parameters</b></p>
<p><i>width</i> width in global compositor space
<br/>
<i>height</i> height in global compositor space</p>
<p>The logical_size event describes the size of the output in the global compositor space.</p>

<p>For example, a surface without any buffer scale, transformation nor rotation set, with the size matching the logical_size will have the same size as the corresponding output when displayed.</p>

<p>Most regular Wayland clients should not pay attention to the logical size and would rather rely on xdg_shell interfaces.</p>

<p>Some clients such as Xwayland, however, need this to configure their surfaces in the global compositor space as the compositor may apply a different scale from what is advertised by the output scaling property (to achieve fractional scaling, for example).</p>

<p>For example, for a wl_output mode 3840×2160 and a scale factor 2:</p>

<ul> <li>A compositor not scaling the surface buffers will advertise a logical size of 3840×2160,</li> <li>A compositor automatically scaling the surface buffers will advertise a logical size of 1920×1080,</li> <li>A compositor using a fractional scale of 1.5 will advertise a logical size of 2560×1440.</li>
</ul>
<p>For example, for a wl_output mode 1920×1080 and a 90 degree rotation, the compositor will advertise a logical size of 1080x1920.</p>

<p>The logical_size event is sent after creating an xdg_output (see xdg_output_manager.get_xdg_output) and whenever the logical size of the output changes, either as a result of a change in the applied scale or because of a change in the corresponding output mode(see wl_output.mode) or transform (see wl_output.transform).</p>
<p>Definition at line <b>8124</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_output_v1_t::name (std::string const &amp; name, bool post = true)</h3>
<p>name of this output</p>
<p><b>Parameters</b></p>
<p><i>name</i> output name</p>
<p>Many compositors will assign names to their outputs, show them to the user, allow them to be configured by name, etc. The client may wish to know this name as well to offer the user similar behaviors.</p>

<p>The naming convention is compositor defined, but limited to alphanumeric characters and dashes (-). Each name is unique among all wl_output globals, but if a wl_output global is destroyed the same name may be reused later. The names will also remain consistent across sessions with the same hardware and software configuration.</p>

<p>Examples of names include 'HDMI-A-1', 'WL-1', 'X11-1', etc. However, do not assume that the name is a reflection of an underlying DRM connector, X11 connection, etc.</p>

<p>The name event is sent after creating an xdg_output (see xdg_output_manager.get_xdg_output). This event is only sent once per xdg_output, and the name does not change over the lifetime of the wl_output global.</p>
<p>Definition at line <b>8134</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zxdg_output_v1_t::on_destroy ()</h3>
<p>destroy the xdg_output object Using this request a client can tell the server that it is not going to use the xdg_output object anymore.</p>
<p>Definition at line <b>8113</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zxdg_output_v1_t::description_since_version = 2 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>description</b> function.</p>
<p>Definition at line <b>8738</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zxdg_output_v1_t::done_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>done</b> function.</p>
<p>Definition at line <b>8678</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zxdg_output_v1_t::logical_position_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>logical_position</b> function.</p>
<p>Definition at line <b>8613</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zxdg_output_v1_t::logical_size_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>logical_size</b> function.</p>
<p>Definition at line <b>8659</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zxdg_output_v1_t::name_since_version = 2 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>name</b> function.</p>
<p>Definition at line <b>8707</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
