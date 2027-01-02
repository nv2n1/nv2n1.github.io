---
title: "wayland_shell_surface_t(3)"
name: "wayland_shell_surface_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_shell_surface_t/"
description: "wayland::shell_surface_t – desktop-style metadata interface"
---

<p>wayland::shell_surface_t – desktop-style metadata interface</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void pong (uint32_t serial) respond to a ping event void move (seat_t const &amp;seat, uint32_t serial) start an interactive move void resize (seat_t const &amp;seat, uint32_t serial, shell_surface_resize const &amp;edges) start an interactive resize void set_toplevel () make the surface a toplevel surface void set_transient (surface_t const &amp;parent, int32_t x, int32_t y, shell_surface_transient const &amp;flags) make the surface a transient surface void set_fullscreen (shell_surface_fullscreen_method const &amp;method, uint32_t framerate, output_t const &amp;output) make the surface a fullscreen surface void set_popup (seat_t const &amp;seat, uint32_t serial, surface_t const &amp;parent, int32_t x, int32_t y, shell_surface_transient const &amp;flags) make the surface a popup surface void set_maximized (output_t const &amp;output) make the surface a maximized surface void set_title (std::string const &amp;title) set surface title void set_class (std::string const &amp;class_) set surface class std::function&lt; void(uint32_t)&gt; &amp; on_ping () ping client std::function&lt; void(shell_surface_resize, int32_t, int32_t)&gt; &amp; on_configure () suggest resize std::function&lt; void()&gt; &amp; on_popup_done () popup interaction is done uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t pong_since_version = 1 Minimum protocol version required for the pong function. static constexpr std::uint32_t move_since_version = 1 Minimum protocol version required for the move function. static constexpr std::uint32_t resize_since_version = 1 Minimum protocol version required for the resize function. static constexpr std::uint32_t set_toplevel_since_version = 1 Minimum protocol version required for the set_toplevel function. static constexpr std::uint32_t set_transient_since_version = 1 Minimum protocol version required for the set_transient function. static constexpr std::uint32_t set_fullscreen_since_version = 1 Minimum protocol version required for the set_fullscreen function. static constexpr std::uint32_t set_popup_since_version = 1 Minimum protocol version required for the set_popup function. static constexpr std::uint32_t set_maximized_since_version = 1 Minimum protocol version required for the set_maximized function. static constexpr std::uint32_t set_title_since_version = 1 Minimum protocol version required for the set_title function. static constexpr std::uint32_t set_class_since_version = 1 Minimum protocol version required for the set_class function.</p><h2>Detailed Description</h2>
<p>desktop-style metadata interface</p>
<p>An interface that may be implemented by a wl_surface, for implementations that provide a desktop-style user interface.</p>

<p>It provides requests to treat surfaces like toplevel, fullscreen or popup windows, move, resize or maximize them, associate metadata like title and class, etc.</p>

<p>On the server side the object is automatically destroyed when the related wl_surface is destroyed. On the client side, wl_shell_surface_destroy() must be called before destroying the wl_surface object.</p>
<p><b>Examples</b> <br/> <b>egl.cpp</b>.</p>
<p>Definition at line <b>1592</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>void shell_surface_t::move (<b>seat_t</b> const &amp; seat, uint32_t serial)</h3>
<p>start an interactive move</p>
<p><b>Parameters</b></p>
<p><i>seat</i> seat whose pointer is used
<br/>
<i>serial</i> serial number of the implicit grab on the pointer</p>
<p>Start a pointer-driven move of the surface.</p>

<p>This request must be used in response to a button press event. The server may ignore move requests depending on the state of the surface (e.g. fullscreen or maximized).</p>
<p>Definition at line <b>2542</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>shell_surface_resize</b>, int32_t, int32_t)&gt; &amp; shell_surface_t::on_configure ()</h3>
<p>suggest resize</p>
<p><b>Parameters</b></p>
<p><i>edges</i> how the surface was resized
<br/>
<i>width</i> new width of the surface
<br/>
<i>height</i> new height of the surface</p>
<p>The configure event asks the client to resize its surface.</p>

<p>The size is a hint, in the sense that the client is free to ignore it if it doesn't resize, pick a smaller size (to satisfy aspect ratio or resize in steps of NxM pixels).</p>

<p>The edges parameter provides a hint about how the surface was resized. The client may use this information to decide how to adjust its content to the new size (e.g. a scrolling area might adjust its content position to leave the viewable content unmoved).</p>

<p>The client is free to dismiss all but the last configure event it received.</p>

<p>The width and height arguments specify the size of the window in surface-local coordinates.</p>
<p>Definition at line <b>2601</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; shell_surface_t::on_ping ()</h3>
<p>ping client</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the ping</p>
<p>Ping a client to check if it is receiving events and sending requests. A client is expected to reply with a pong request.</p>
<p>Definition at line <b>2596</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; shell_surface_t::on_popup_done ()</h3>
<p>popup interaction is done The popup_done event is sent out when a popup grab is broken, that is, when the user clicks a surface that doesn't belong to the client owning the popup surface.</p>
<p>Definition at line <b>2606</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>void shell_surface_t::pong (uint32_t serial)</h3>
<p>respond to a ping event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the ping event</p>
<p>A client must respond to a ping event with a pong request or the client may be deemed unresponsive.</p>
<p>Definition at line <b>2536</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void shell_surface_t::resize (<b>seat_t</b> const &amp; seat, uint32_t serial, <b>shell_surface_resize</b> const &amp; edges)</h3>
<p>start an interactive resize</p>
<p><b>Parameters</b></p>
<p><i>seat</i> seat whose pointer is used
<br/>
<i>serial</i> serial number of the implicit grab on the pointer
<br/>
<i>edges</i> which edge or corner is being dragged</p>
<p>Start a pointer-driven resizing of the surface.</p>

<p>This request must be used in response to a button press event. The server may ignore resize requests depending on the state of the surface (e.g. fullscreen or maximized).</p>
<p>Definition at line <b>2548</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void shell_surface_t::set_class (std::string const &amp; class_)</h3>
<p>set surface class</p>
<p><b>Parameters</b></p>
<p><i>class_</i> surface class</p>
<p>Set a class for the surface.</p>

<p>The surface class identifies the general class of applications to which the surface belongs. A common convention is to use the file name (or the full path if it is a non-standard location) of the application's .desktop file as the class.</p>
<p>Definition at line <b>2590</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void shell_surface_t::set_fullscreen (shell_surface_fullscreen_method const &amp; method, uint32_t framerate, <b>output_t</b> const &amp; output)</h3>
<p>make the surface a fullscreen surface</p>
<p><b>Parameters</b></p>
<p><i>method</i> method for resolving size conflict
<br/>
<i>framerate</i> framerate in mHz
<br/>
<i>output</i> output on which the surface is to be fullscreen</p>
<p>Map the surface as a fullscreen surface.</p>

<p>If an output parameter is given then the surface will be made fullscreen on that output. If the client does not specify the output then the compositor will apply its policy - usually choosing the output on which the surface has the biggest surface area.</p>

<p>The client may specify a method to resolve a size conflict between the output size and the surface size - this is provided through the method parameter.</p>

<p>The framerate parameter is used only when the method is set to &quot;driver&quot;, to indicate the preferred framerate. A value of 0 indicates that the client does not care about framerate. The framerate is specified in mHz, that is framerate of 60000 is 60Hz.</p>

<p>A method of &quot;scale&quot; or &quot;driver&quot; implies a scaling operation of the surface, either via a direct scaling operation or a change of the output mode. This will override any kind of output scaling, so that mapping a surface with a buffer size equal to the mode can fill the screen independent of buffer_scale.</p>

<p>A method of &quot;fill&quot; means we don't scale up the buffer, however any output scale is applied. This means that you may run into an edge case where the application maps a buffer with the same size of the output mode but buffer_scale 1 (thus making a surface larger than the output). In this case it is allowed to downscale the results to fit the screen.</p>

<p>The compositor must reply to this request with a configure event with the dimensions for the output on which the surface will be made fullscreen.</p>
<p>Definition at line <b>2566</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void shell_surface_t::set_maximized (<b>output_t</b> const &amp; output)</h3>
<p>make the surface a maximized surface</p>
<p><b>Parameters</b></p>
<p><i>output</i> output on which the surface is to be maximized</p>
<p>Map the surface as a maximized surface.</p>

<p>If an output parameter is given then the surface will be maximized on that output. If the client does not specify the output then the compositor will apply its policy - usually choosing the output on which the surface has the biggest surface area.</p>

<p>The compositor will reply with a configure event telling the expected new surface size. The operation is completed on the next buffer attach to this surface.</p>

<p>A maximized surface typically fills the entire output it is bound to, except for desktop elements such as panels. This is the main difference between a maximized shell surface and a fullscreen shell surface.</p>

<p>The details depend on the compositor implementation.</p>
<p>Definition at line <b>2578</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void shell_surface_t::set_popup (<b>seat_t</b> const &amp; seat, uint32_t serial, <b>surface_t</b> const &amp; parent, int32_t x, int32_t y, <b>shell_surface_transient</b> const &amp; flags)</h3>
<p>make the surface a popup surface</p>
<p><b>Parameters</b></p>
<p><i>seat</i> seat whose pointer is used
<br/>
<i>serial</i> serial number of the implicit grab on the pointer
<br/>
<i>parent</i> parent surface
<br/>
<i>x</i> surface-local x coordinate
<br/>
<i>y</i> surface-local y coordinate
<br/>
<i>flags</i> transient surface behavior</p>
<p>Map the surface as a popup.</p>

<p>A popup surface is a transient surface with an added pointer grab.</p>

<p>An existing implicit grab will be changed to owner-events mode, and the popup grab will continue after the implicit grab ends (i.e. releasing the mouse button does not cause the popup to be unmapped).</p>

<p>The popup grab continues until the window is destroyed or a mouse button is pressed in any other client's window. A click in any of the client's surfaces is reported as normal, however, clicks in other clients' surfaces will be discarded and trigger the callback.</p>

<p>The x and y arguments specify the location of the upper left corner of the surface relative to the upper left corner of the parent surface, in surface-local coordinates.</p>
<p>Definition at line <b>2572</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h3>void shell_surface_t::set_title (std::string const &amp; title)</h3>
<p>set surface title</p>
<p><b>Parameters</b></p>
<p><i>title</i> surface title</p>
<p>Set a short title for the surface.</p>

<p>This string may be used to identify the surface in a task bar, window list, or other user interface elements provided by the compositor.</p>

<p>The string must be encoded in UTF-8.</p>
<p>Definition at line <b>2584</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void shell_surface_t::set_toplevel ()</h3>
<p>make the surface a toplevel surface Map the surface as a toplevel surface.</p>

<p>A toplevel surface is not fullscreen, maximized or transient.</p>
<p>Definition at line <b>2554</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void shell_surface_t::set_transient (<b>surface_t</b> const &amp; parent, int32_t x, int32_t y, <b>shell_surface_transient</b> const &amp; flags)</h3>
<p>make the surface a transient surface</p>
<p><b>Parameters</b></p>
<p><i>parent</i> parent surface
<br/>
<i>x</i> surface-local x coordinate
<br/>
<i>y</i> surface-local y coordinate
<br/>
<i>flags</i> transient surface behavior</p>
<p>Map the surface relative to an existing surface.</p>

<p>The x and y arguments specify the location of the upper left corner of the surface relative to the upper left corner of the parent surface, in surface-local coordinates.</p>

<p>The flags argument controls details of the transient behaviour.</p>
<p>Definition at line <b>2560</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::shell_surface_t::move_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>move</b> function.</p>
<p>Definition at line <b>1645</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::shell_surface_t::pong_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>pong</b> function.</p>
<p>Definition at line <b>1628</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::shell_surface_t::resize_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>resize</b> function.</p>
<p>Definition at line <b>1663</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::shell_surface_t::set_class_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_class</b> function.</p>
<p>Definition at line <b>1842</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::shell_surface_t::set_fullscreen_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_fullscreen</b> function.</p>
<p>Definition at line <b>1743</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::shell_surface_t::set_maximized_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_maximized</b> function.</p>
<p>Definition at line <b>1807</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::shell_surface_t::set_popup_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_popup</b> function.</p>
<p>Definition at line <b>1778</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::shell_surface_t::set_title_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_title</b> function.</p>
<p>Definition at line <b>1825</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::shell_surface_t::set_toplevel_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_toplevel</b> function.</p>
<p>Definition at line <b>1676</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::shell_surface_t::set_transient_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_transient</b> function.</p>
<p>Definition at line <b>1697</b> of file <b>wayland-client-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
