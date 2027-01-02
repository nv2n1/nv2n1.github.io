---
title: "wayland_xdg_activation_token_v1_t(3)"
name: "wayland_xdg_activation_token_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_xdg_activation_token_v1_t/"
description: "wayland::xdg_activation_token_v1_t – an exported activation handle"
---

<p>wayland::xdg_activation_token_v1_t – an exported activation handle</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void set_serial (uint32_t serial, seat_t const &amp;seat) specifies the seat and serial of the activating event void set_app_id (std::string const &amp;app_id) specifies the application being activated void set_surface (surface_t const &amp;surface) specifies the application being activated void commit () issues the token request std::function&lt; void(std::string)&gt; &amp; on_done () the exported activation token uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t set_serial_since_version = 1 Minimum protocol version required for the set_serial function. static constexpr std::uint32_t set_app_id_since_version = 1 Minimum protocol version required for the set_app_id function. static constexpr std::uint32_t set_surface_since_version = 1 Minimum protocol version required for the set_surface function. static constexpr std::uint32_t commit_since_version = 1 Minimum protocol version required for the commit function.</p><h2>Detailed Description</h2>
<p>an exported activation handle</p>
<p>An object for setting up a token and receiving a token handle that can be passed as an activation token to another client.</p>

<p>The object is created using the xdg_activation_v1.get_activation_token request. This object should then be populated with the app_id, surface and serial information and committed. The compositor shall then issue a done event with the token. In case the request's parameters are invalid, the compositor will provide an invalid token.</p>
<p>Definition at line <b>6743</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>void xdg_activation_token_v1_t::commit ()</h3>
<p>issues the token request Requests an activation token based on the different parameters that have been offered through set_serial, set_surface and set_app_id.</p>
<p>Definition at line <b>8758</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; xdg_activation_token_v1_t::on_done ()</h3>
<p>the exported activation token</p>
<p><b>Parameters</b></p>
<p><i>token</i> the exported activation token</p>
<p>The 'done' event contains the unique token of this activation request and notifies that the provider is done.</p>

<p>Applications will typically receive the token through the XDG_ACTIVATION_TOKEN environment variable as set by its launcher, and should unset the environment variable right after this request, in order to avoid propagating it to child processes.</p>

<p>Applications implementing the D-Bus interface org.freedesktop.Application should get their token under XDG_ACTIVATION_TOKEN on their platform_data.</p>

<p>Presentation tokens may be transferred across clients through means not described in this protocol.</p>
<p>Definition at line <b>8764</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void xdg_activation_token_v1_t::set_app_id (std::string const &amp; app_id)</h3>
<p>specifies the application being activated</p>
<p><b>Parameters</b></p>
<p><i>app_id</i> the application id of the client being activated.</p>
<p>The requesting client can specify an app_id to associate the token being created with it.</p>

<p>Must be sent before commit. This information is optional.</p>
<p>Definition at line <b>8746</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h3>void xdg_activation_token_v1_t::set_serial (uint32_t serial, <b>seat_t</b> const &amp; seat)</h3>
<p>specifies the seat and serial of the activating event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> the serial of the event that triggered the activation
<br/>
<i>seat</i> the wl_seat of the event</p>
<p>Provides information about the seat and serial event that requested the token.</p>

<p>Must be sent before commit. This information is optional.</p>
<p>Definition at line <b>8740</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void xdg_activation_token_v1_t::set_surface (<b>surface_t</b> const &amp; surface)</h3>
<p>specifies the application being activated</p>
<p><b>Parameters</b></p>
<p><i>surface</i> the requesting surface</p>
<p>The requesting client can specify a surface to associate the token being created with it.</p>

<p>Must be triggered before commit. This information is optional.</p>
<p>Definition at line <b>8752</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::xdg_activation_token_v1_t::commit_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>commit</b> function.</p>
<p>Definition at line <b>6822</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_activation_token_v1_t::set_app_id_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_app_id</b> function.</p>
<p>Definition at line <b>6795</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_activation_token_v1_t::set_serial_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_serial</b> function.</p>
<p>Definition at line <b>6780</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_activation_token_v1_t::set_surface_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_surface</b> function.</p>
<p>Definition at line <b>6810</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
