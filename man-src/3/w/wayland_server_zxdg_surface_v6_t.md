---
title: "wayland_server_zxdg_surface_v6_t(3)"
name: "wayland_server_zxdg_surface_v6_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zxdg_surface_v6_t/"
description: "wayland::server::zxdg_surface_v6_t – desktop user interface surface base interface"
---

<p>wayland::server::zxdg_surface_v6_t – desktop user interface surface base interface</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the xdg_surface std::function&lt; void(zxdg_toplevel_v6_t)&gt; &amp; on_get_toplevel ()
assign the xdg_toplevel surface role std::function&lt; void(zxdg_popup_v6_t, zxdg_surface_v6_t, zxdg_positioner_v6_t)&gt; &amp; on_get_popup ()
assign the xdg_popup surface role std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; on_set_window_geometry ()
set the new window geometry std::function&lt; void(uint32_t)&gt; &amp; on_ack_configure ()
ack a configure event void configure (uint32_t serial, bool post=true)
suggest a surface change void post_not_constructed (std::string const &amp;msg)
Post error: void post_already_constructed (std::string const &amp;msg)
Post error: void post_unconfigured_buffer (std::string const &amp;msg)
Post error: bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t configure_since_version = 1 Minimum protocol version required for the configure function.</p><h2>Detailed Description</h2>
<p>desktop user interface surface base interface</p>
<p>An interface that may be implemented by a wl_surface, for implementations that provide a desktop-style user interface.</p>

<p>It provides a base set of functionality required to construct user interface elements requiring management by the compositor, such as toplevel windows, menus, etc. The types of functionality are split into xdg_surface roles.</p>

<p>Creating an xdg_surface does not set the role for a wl_surface. In order to map an xdg_surface, the client must create a role-specific object using, e.g., get_toplevel, get_popup. The wl_surface for any given xdg_surface can have at most one role, and may not be assigned any role not based on xdg_surface.</p>

<p>A role must be assigned before any other requests are made to the xdg_surface object.</p>

<p>The client must call wl_surface.commit on the corresponding wl_surface for the xdg_surface state to take effect.</p>

<p>Creating an xdg_surface from a wl_surface which has a buffer attached or committed is a client error, and any attempts by a client to attach or manipulate a buffer prior to the first xdg_surface.configure call must also be treated as errors.</p>

<p>For a surface to be mapped by the compositor, the following conditions must be met: (1) the client has assigned an xdg_surface based role to the surface, (2) the client has set and committed the xdg_surface state and the role dependent state to the surface and (3) the client has committed a buffer to the surface.</p>
<p>Definition at line <b>9197</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zxdg_surface_v6_t::configure (uint32_t serial, bool post = true)</h3>
<p>suggest a surface change</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the configure event</p>
<p>The configure event marks the end of a configure sequence. A configure sequence is a set of one or more events configuring the state of the xdg_surface, including the final xdg_surface.configure event.</p>

<p>Where applicable, xdg_surface surface roles will during a configure sequence extend this event as a latched state sent as events before the xdg_surface.configure event. Such events should be considered to make up a set of atomically applied configuration states, where the xdg_surface.configure commits the accumulated state.</p>

<p>Clients should arrange their surface for the new states, and then send an ack_configure request with the serial sent in this configure event at some point before committing the new surface.</p>

<p>If the client receives multiple configure events before it can respond to one, it is free to discard all but the last event it received.</p>
<p>Definition at line <b>8432</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; zxdg_surface_v6_t::on_ack_configure ()</h3>
<p>ack a configure event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> the serial from the configure event</p>
<p>When a configure event is received, if a client commits the surface in response to the configure event, then the client must make an ack_configure request sometime before the commit request, passing along the serial of the configure event.</p>

<p>For instance, for toplevel surfaces the compositor might use this information to move a surface to the top left only when the client has drawn itself for the maximized or fullscreen state.</p>

<p>If the client receives multiple configure events before it can respond to one, it only has to ack the last configure event.</p>

<p>A client is not required to commit immediately after sending an ack_configure request - it may even ack_configure several times before its next surface commit.</p>

<p>A client may send multiple ack_configure requests before committing, but only the last request sent before a commit indicates which configure event the client really is responding to.</p>
<p>Definition at line <b>8426</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zxdg_surface_v6_t::on_destroy ()</h3>
<p>destroy the xdg_surface Destroy the xdg_surface object. An xdg_surface must only be destroyed after its role object has been destroyed.</p>
<p>Definition at line <b>8402</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zxdg_popup_v6_t</b>, zxdg_surface_v6_t, <b>zxdg_positioner_v6_t</b>)&gt; &amp; zxdg_surface_v6_t::on_get_popup ()</h3>
<p>assign the xdg_popup surface role</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>parent</i>
<br/>
<i>positioner</i></p>
<p>This creates an xdg_popup object for the given xdg_surface and gives the associated wl_surface the xdg_popup role.</p>

<p>See the documentation of xdg_popup for more details about what an xdg_popup is and how it is used.</p>
<p>Definition at line <b>8414</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zxdg_toplevel_v6_t</b>)&gt; &amp; zxdg_surface_v6_t::on_get_toplevel ()</h3>
<p>assign the xdg_toplevel surface role</p>
<p><b>Parameters</b></p>
<p><i>id</i></p>
<p>This creates an xdg_toplevel object for the given xdg_surface and gives the associated wl_surface the xdg_toplevel role.</p>

<p>See the documentation of xdg_toplevel for more details about what an xdg_toplevel is and how it is used.</p>
<p>Definition at line <b>8408</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; zxdg_surface_v6_t::on_set_window_geometry ()</h3>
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
<p>Definition at line <b>8420</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_surface_v6_t::post_already_constructed (std::string const &amp; msg)</h3>
<p>Post error:</p>
<p>Definition at line <b>8442</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void zxdg_surface_v6_t::post_not_constructed (std::string const &amp; msg)</h3>
<p>Post error:</p>
<p>Definition at line <b>8437</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_surface_v6_t::post_unconfigured_buffer (std::string const &amp; msg)</h3>
<p>Post error:</p>
<p>Definition at line <b>8447</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zxdg_surface_v6_t::configure_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>configure</b> function.</p>
<p>Definition at line <b>9346</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
