---
title: "wayland_server_shell_surface_t(3)"
name: "wayland_server_shell_surface_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_shell_surface_t/"
description: "wayland::server::shell_surface_t – desktop-style metadata interface"
---

<p>wayland::server::shell_surface_t – desktop-style metadata interface</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(uint32_t)&gt; &amp; on_pong ()
respond to a ping event std::function&lt; void(seat_t, uint32_t)&gt; &amp; on_move ()
start an interactive move std::function&lt; void(seat_t, uint32_t, shell_surface_resize)&gt; &amp; on_resize ()
start an interactive resize std::function&lt; void()&gt; &amp; on_set_toplevel ()
make the surface a toplevel surface std::function&lt; void(surface_t, int32_t, int32_t, shell_surface_transient)&gt; &amp; on_set_transient ()
make the surface a transient surface std::function&lt; void(shell_surface_fullscreen_method, uint32_t, output_t)&gt; &amp; on_set_fullscreen ()
make the surface a fullscreen surface std::function&lt; void(seat_t, uint32_t, surface_t, int32_t, int32_t, shell_surface_transient)&gt; &amp; on_set_popup ()
make the surface a popup surface std::function&lt; void(output_t)&gt; &amp; on_set_maximized ()
make the surface a maximized surface std::function&lt; void(std::string)&gt; &amp; on_set_title ()
set surface title std::function&lt; void(std::string)&gt; &amp; on_set_class ()
set surface class void ping (uint32_t serial, bool post=true)
ping client void configure (shell_surface_resize const &amp;edges, int32_t width, int32_t height, bool post=true)
suggest resize void popup_done (bool post=true)
popup interaction is done bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t ping_since_version = 1 Minimum protocol version required for the ping function. static constexpr std::uint32_t configure_since_version = 1 Minimum protocol version required for the configure function. static constexpr std::uint32_t popup_done_since_version = 1 Minimum protocol version required for the popup_done function.</p><h2>Detailed Description</h2>
<p>desktop-style metadata interface</p>
<p>An interface that may be implemented by a wl_surface, for implementations that provide a desktop-style user interface.</p>

<p>It provides requests to treat surfaces like toplevel, fullscreen or popup windows, move, resize or maximize them, associate metadata like title and class, etc.</p>

<p>On the server side the object is automatically destroyed when the related wl_surface is destroyed. On the client side, wl_shell_surface_destroy() must be called before destroying the wl_surface object.</p>
<p>Definition at line <b>1741</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void shell_surface_t::configure (<b>shell_surface_resize</b> const &amp; edges, int32_t width, int32_t height, bool post = true)</h3>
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
<p>Definition at line <b>2328</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(<b>seat_t</b>, uint32_t)&gt; &amp; shell_surface_t::on_move ()</h3>
<p>start an interactive move</p>
<p><b>Parameters</b></p>
<p><i>seat</i> seat whose pointer is used
<br/>
<i>serial</i> serial number of the implicit grab on the pointer</p>
<p>Start a pointer-driven move of the surface.</p>

<p>This request must be used in response to a button press event. The server may ignore move requests depending on the state of the surface (e.g. fullscreen or maximized).</p>
<p>Definition at line <b>2269</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; shell_surface_t::on_pong ()</h3>
<p>respond to a ping event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the ping event</p>
<p>A client must respond to a ping event with a pong request or the client may be deemed unresponsive.</p>
<p>Definition at line <b>2263</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>seat_t</b>, uint32_t, <b>shell_surface_resize</b>)&gt; &amp; shell_surface_t::on_resize ()</h3>
<p>start an interactive resize</p>
<p><b>Parameters</b></p>
<p><i>seat</i> seat whose pointer is used
<br/>
<i>serial</i> serial number of the implicit grab on the pointer
<br/>
<i>edges</i> which edge or corner is being dragged</p>
<p>Start a pointer-driven resizing of the surface.</p>

<p>This request must be used in response to a button press event. The server may ignore resize requests depending on the state of the surface (e.g. fullscreen or maximized).</p>
<p>Definition at line <b>2275</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; shell_surface_t::on_set_class ()</h3>
<p>set surface class</p>
<p><b>Parameters</b></p>
<p><i>class_</i> surface class</p>
<p>Set a class for the surface.</p>

<p>The surface class identifies the general class of applications to which the surface belongs. A common convention is to use the file name (or the full path if it is a non-standard location) of the application's .desktop file as the class.</p>
<p>Definition at line <b>2317</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(shell_surface_fullscreen_method, uint32_t, <b>output_t</b>)&gt; &amp; shell_surface_t::on_set_fullscreen ()</h3>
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
<p>Definition at line <b>2293</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>output_t</b>)&gt; &amp; shell_surface_t::on_set_maximized ()</h3>
<p>make the surface a maximized surface</p>
<p><b>Parameters</b></p>
<p><i>output</i> output on which the surface is to be maximized</p>
<p>Map the surface as a maximized surface.</p>

<p>If an output parameter is given then the surface will be maximized on that output. If the client does not specify the output then the compositor will apply its policy - usually choosing the output on which the surface has the biggest surface area.</p>

<p>The compositor will reply with a configure event telling the expected new surface size. The operation is completed on the next buffer attach to this surface.</p>

<p>A maximized surface typically fills the entire output it is bound to, except for desktop elements such as panels. This is the main difference between a maximized shell surface and a fullscreen shell surface.</p>

<p>The details depend on the compositor implementation.</p>
<p>Definition at line <b>2305</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>seat_t</b>, uint32_t, <b>surface_t</b>, int32_t, int32_t, <b>shell_surface_transient</b>)&gt; &amp; shell_surface_t::on_set_popup ()</h3>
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
<p>Definition at line <b>2299</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; shell_surface_t::on_set_title ()</h3>
<p>set surface title</p>
<p><b>Parameters</b></p>
<p><i>title</i> surface title</p>
<p>Set a short title for the surface.</p>

<p>This string may be used to identify the surface in a task bar, window list, or other user interface elements provided by the compositor.</p>

<p>The string must be encoded in UTF-8.</p>
<p>Definition at line <b>2311</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; shell_surface_t::on_set_toplevel ()</h3>
<p>make the surface a toplevel surface Map the surface as a toplevel surface.</p>

<p>A toplevel surface is not fullscreen, maximized or transient.</p>
<p>Definition at line <b>2281</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>surface_t</b>, int32_t, int32_t, <b>shell_surface_transient</b>)&gt; &amp; shell_surface_t::on_set_transient ()</h3>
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
<p>Definition at line <b>2287</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void shell_surface_t::ping (uint32_t serial, bool post = true)</h3>
<p>ping client</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the ping</p>
<p>Ping a client to check if it is receiving events and sending requests. A client is expected to reply with a pong request.</p>
<p>Definition at line <b>2323</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void shell_surface_t::popup_done (bool post = true)</h3>
<p>popup interaction is done The popup_done event is sent out when a popup grab is broken, that is, when the user clicks a surface that doesn't belong to the client owning the popup surface.</p>
<p>Definition at line <b>2333</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::shell_surface_t::configure_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>configure</b> function.</p>
<p>Definition at line <b>2004</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::shell_surface_t::ping_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>ping</b> function.</p>
<p>Definition at line <b>1974</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::shell_surface_t::popup_done_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>popup_done</b> function.</p>
<p>Definition at line <b>2017</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
