---
title: "wayland_zxdg_surface_v6_t(3)"
name: "wayland_zxdg_surface_v6_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zxdg_surface_v6_t/"
description: "wayland::zxdg_surface_v6_t – desktop user interface surface base interface"
---

<p>wayland::zxdg_surface_v6_t – desktop user interface surface base interface</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>zxdg_toplevel_v6_t get_toplevel () assign the xdg_toplevel surface role zxdg_popup_v6_t get_popup (zxdg_surface_v6_t const &amp;parent, zxdg_positioner_v6_t const &amp;positioner) assign the xdg_popup surface role void set_window_geometry (int32_t x, int32_t y, int32_t width, int32_t height) set the new window geometry void ack_configure (uint32_t serial) ack a configure event std::function&lt; void(uint32_t)&gt; &amp; on_configure () suggest a surface change uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t get_toplevel_since_version = 1 Minimum protocol version required for the get_toplevel function. static constexpr std::uint32_t get_popup_since_version = 1 Minimum protocol version required for the get_popup function. static constexpr std::uint32_t set_window_geometry_since_version = 1 Minimum protocol version required for the set_window_geometry function. static constexpr std::uint32_t ack_configure_since_version = 1 Minimum protocol version required for the ack_configure function.</p><h2>Detailed Description</h2>
<p>desktop user interface surface base interface</p>
<p>An interface that may be implemented by a wl_surface, for implementations that provide a desktop-style user interface.</p>

<p>It provides a base set of functionality required to construct user interface elements requiring management by the compositor, such as toplevel windows, menus, etc. The types of functionality are split into xdg_surface roles.</p>

<p>Creating an xdg_surface does not set the role for a wl_surface. In order to map an xdg_surface, the client must create a role-specific object using, e.g., get_toplevel, get_popup. The wl_surface for any given xdg_surface can have at most one role, and may not be assigned any role not based on xdg_surface.</p>

<p>A role must be assigned before any other requests are made to the xdg_surface object.</p>

<p>The client must call wl_surface.commit on the corresponding wl_surface for the xdg_surface state to take effect.</p>

<p>Creating an xdg_surface from a wl_surface which has a buffer attached or committed is a client error, and any attempts by a client to attach or manipulate a buffer prior to the first xdg_surface.configure call must also be treated as errors.</p>

<p>For a surface to be mapped by the compositor, the following conditions must be met: (1) the client has assigned an xdg_surface based role to the surface, (2) the client has set and committed the xdg_surface state and the role dependent state to the surface and (3) the client has committed a buffer to the surface.</p>
<p>Definition at line <b>8090</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>Definition at line <b>117</b> of file <b>wayland-client.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zxdg_surface_v6_t::ack_configure (uint32_t serial)</h3>
<p>ack a configure event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> the serial from the configure event</p>
<p>When a configure event is received, if a client commits the surface in response to the configure event, then the client must make an ack_configure request sometime before the commit request, passing along the serial of the configure event.</p>

<p>For instance, for toplevel surfaces the compositor might use this information to move a surface to the top left only when the client has drawn itself for the maximized or fullscreen state.</p>

<p>If the client receives multiple configure events before it can respond to one, it only has to ack the last configure event.</p>

<p>A client is not required to commit immediately after sending an ack_configure request - it may even ack_configure several times before its next surface commit.</p>

<p>A client may send multiple ack_configure requests before committing, but only the last request sent before a commit indicates which configure event the client really is responding to.</p>
<p>Definition at line <b>9901</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wl_proxy * wayland::proxy_t::c_ptr () const [inherited]</h3>
<p>Get a pointer to the underlying C struct.</p>
<p><b>Returns</b></p>
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
<p>Get the interface name (class) of a proxy object.</p>
<p><b>Returns</b></p>
<p>The interface name of the object associated with the proxy</p> <h3>uint32_t wayland::proxy_t::get_id () const [inherited]</h3>
<p>Get the id of a proxy object.</p>
<p><b>Returns</b></p>
<p>The id the object associated with the proxy</p> <h3><b>zxdg_popup_v6_t</b> zxdg_surface_v6_t::get_popup (zxdg_surface_v6_t const &amp; parent, <b>zxdg_positioner_v6_t</b> const &amp; positioner)</h3>
<p>assign the xdg_popup surface role</p>
<p><b>Parameters</b></p>
<p><i>parent</i>
<br/>
<i>positioner</i></p>
<p>This creates an xdg_popup object for the given xdg_surface and gives the associated wl_surface the xdg_popup role.</p>

<p>See the documentation of xdg_popup for more details about what an xdg_popup is and how it is used.</p>
<p>Definition at line <b>9888</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3><b>zxdg_toplevel_v6_t</b> zxdg_surface_v6_t::get_toplevel ()</h3>
<p>assign the xdg_toplevel surface role This creates an xdg_toplevel object for the given xdg_surface and gives the associated wl_surface the xdg_toplevel role.</p>

<p>See the documentation of xdg_toplevel for more details about what an xdg_toplevel is and how it is used.</p>
<p>Definition at line <b>9881</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>uint32_t wayland::proxy_t::get_version () const [inherited]</h3>
<p>Get the protocol object version of a proxy object. Gets the protocol object version of a proxy object, or 0 if the proxy was created with unversioned API.</p>

<p>A returned value of 0 means that no version information is available, so the caller must make safe assumptions about the object's real version.</p>

<p><b>display_t</b> will always return version 0.</p>

<p><b>Returns</b></p>
<p>The protocol object version of the proxy or 0</p> <h3><b>wrapper_type</b> wayland::proxy_t::get_wrapper_type () const [inline], [inherited]</h3>
<p>Get the type of a proxy object.</p>
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; zxdg_surface_v6_t::on_configure ()</h3>
<p>suggest a surface change</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the configure event</p>
<p>The configure event marks the end of a configure sequence. A configure sequence is a set of one or more events configuring the state of the xdg_surface, including the final xdg_surface.configure event.</p>

<p>Where applicable, xdg_surface surface roles will during a configure sequence extend this event as a latched state sent as events before the xdg_surface.configure event. Such events should be considered to make up a set of atomically applied configuration states, where the xdg_surface.configure commits the accumulated state.</p>

<p>Clients should arrange their surface for the new states, and then send an ack_configure request with the serial sent in this configure event at some point before committing the new surface.</p>

<p>If the client receives multiple configure events before it can respond to one, it is free to discard all but the last event it received.</p>
<p>Definition at line <b>9907</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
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
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h3>void zxdg_surface_v6_t::set_window_geometry (int32_t x, int32_t y, int32_t width, int32_t height)</h3>
<p>set the new window geometry</p>
<p><b>Parameters</b></p>
<p><i>x</i>
<br/>
<i>y</i>
<br/>
<i>width</i>
<br/>
<i>height</i></p>
<p>The window geometry of a surface is its &quot;visible bounds&quot; from the user's perspective. Client-side decorations often have invisible portions like drop-shadows which should be ignored for the purposes of aligning, placing and constraining windows.</p>

<p>The window geometry is double buffered, and will be applied at the time wl_surface.commit of the corresponding wl_surface is called.</p>

<p>Once the window geometry of the surface is set, it is not possible to unset it, and it will remain the same until set_window_geometry is called again, even if a new subsurface or buffer is attached.</p>

<p>If never set, the value is the full bounds of the surface, including any subsurfaces. This updates dynamically on every commit. This unset is meant for extremely simple clients.</p>

<p>The arguments are given in the surface-local coordinate space of the wl_surface associated with this xdg_surface.</p>

<p>The width and height must be greater than zero. Setting an invalid size will raise an error. When applied, the effective window geometry will be the set window geometry clamped to the bounding rectangle of the combined geometry of the surface of the xdg_surface and the associated subsurfaces.</p>
<p>Definition at line <b>9895</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::zxdg_surface_v6_t::ack_configure_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>ack_configure</b> function.</p>
<p>Definition at line <b>8211</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_surface_v6_t::get_popup_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>get_popup</b> function.</p>
<p>Definition at line <b>8143</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_surface_v6_t::get_toplevel_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>get_toplevel</b> function.</p>
<p>Definition at line <b>8126</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_surface_v6_t::set_window_geometry_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_window_geometry</b> function.</p>
<p>Definition at line <b>8181</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
