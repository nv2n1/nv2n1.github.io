---
title: "wayland_xdg_wm_base_t(3)"
name: "wayland_xdg_wm_base_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_xdg_wm_base_t/"
description: "wayland::xdg_wm_base_t – create desktop-style surfaces"
---

<p>wayland::xdg_wm_base_t – create desktop-style surfaces</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-extra.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>xdg_positioner_t create_positioner () create a positioner object xdg_surface_t get_xdg_surface (surface_t const &amp;surface) create a shell surface from a surface void pong (uint32_t serial) respond to a ping event std::function&lt; void(uint32_t)&gt; &amp; on_ping () check if the client is alive uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t create_positioner_since_version = 1 Minimum protocol version required for the create_positioner function. static constexpr std::uint32_t get_xdg_surface_since_version = 1 Minimum protocol version required for the get_xdg_surface function. static constexpr std::uint32_t pong_since_version = 1 Minimum protocol version required for the pong function.</p><h2>Detailed Description</h2>
<p>create desktop-style surfaces</p>
<p>The xdg_wm_base interface is exposed as a global object enabling clients to turn their wl_surfaces into windows in a desktop environment. It defines the basic functionality needed for clients and the compositor to create windows that can be dragged, resized, maximized, etc, as well as creating transient windows such as popup menus.</p>
<p><b>Examples</b> <br/> <b>egl.cpp</b>.</p>
<p>Definition at line <b>534</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3><b>xdg_positioner_t</b> xdg_wm_base_t::create_positioner ()</h3>
<p>create a positioner object Create a positioner object. A positioner object is used to position surfaces relative to some parent surface. See the interface description and xdg_surface.get_popup for details.</p>
<p>Definition at line <b>1016</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3><b>xdg_surface_t</b> xdg_wm_base_t::get_xdg_surface (<b>surface_t</b> const &amp; surface)</h3>
<p>create a shell surface from a surface</p>
<p><b>Parameters</b></p>
<p><i>surface</i></p>
<p>This creates an xdg_surface for the given surface. While xdg_surface itself is not a role, the corresponding surface may only be assigned a role extending xdg_surface, such as xdg_toplevel or xdg_popup. It is illegal to create an xdg_surface for a wl_surface which already has an assigned role and this will result in a protocol error.</p>

<p>This creates an xdg_surface for the given surface. An xdg_surface is used as basis to define a role to a given surface, such as xdg_toplevel or xdg_popup. It also manages functionality shared between xdg_surface based surface roles.</p>

<p>See the documentation of xdg_surface for more details about what an xdg_surface is and how it is used.</p>
<p>Definition at line <b>1023</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; xdg_wm_base_t::on_ping ()</h3>
<p>check if the client is alive</p>
<p><b>Parameters</b></p>
<p><i>serial</i> pass this to the pong request</p>
<p>The ping event asks the client if it's still alive. Pass the serial specified in the event back to the compositor by sending a &quot;pong&quot; request back with the specified serial. See xdg_wm_base.pong.</p>

<p>Compositors can use this to determine if the client is still alive. It's unspecified what will happen if the client doesn't respond to the ping request, or in what timeframe. Clients should try to respond in a reasonable amount of time.</p>

<p>A compositor is free to ping in any way it wants, but a client must always respond to any xdg_wm_base object it created.</p>
<p>Definition at line <b>1036</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>void xdg_wm_base_t::pong (uint32_t serial)</h3>
<p>respond to a ping event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the ping event</p>
<p>A client must respond to a ping event with a pong request or the client may be deemed unresponsive. See xdg_wm_base.ping.</p>
<p>Definition at line <b>1030</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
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
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::xdg_wm_base_t::create_positioner_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>create_positioner</b> function.</p>
<p>Definition at line <b>568</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_wm_base_t::get_xdg_surface_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>get_xdg_surface</b> function.</p>
<p>Definition at line <b>592</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_wm_base_t::pong_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>pong</b> function.</p>
<p>Definition at line <b>605</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
