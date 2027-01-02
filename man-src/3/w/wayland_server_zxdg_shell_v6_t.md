---
title: "wayland_server_zxdg_shell_v6_t(3)"
name: "wayland_server_zxdg_shell_v6_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zxdg_shell_v6_t/"
description: "wayland::server::zxdg_shell_v6_t – create desktop-style surfaces"
---

<p>wayland::server::zxdg_shell_v6_t – create desktop-style surfaces</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy xdg_shell std::function&lt; void(zxdg_positioner_v6_t)&gt; &amp; on_create_positioner ()
create a positioner object std::function&lt; void(zxdg_surface_v6_t, surface_t)&gt; &amp; on_get_xdg_surface ()
create a shell surface from a surface std::function&lt; void(uint32_t)&gt; &amp; on_pong ()
respond to a ping event void ping (uint32_t serial, bool post=true)
check if the client is alive void post_role (std::string const &amp;msg)
Post error: given wl_surface has another role. void post_defunct_surfaces (std::string const &amp;msg)
Post error: xdg_shell was destroyed before children. void post_not_the_topmost_popup (std::string const &amp;msg)
Post error: the client tried to map or destroy a non-topmost popup. void post_invalid_popup_parent (std::string const &amp;msg)
Post error: the client specified an invalid popup parent surface. void post_invalid_surface_state (std::string const &amp;msg)
Post error: the client provided an invalid surface state. void post_invalid_positioner (std::string const &amp;msg)
Post error: the client provided an invalid positioner. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t ping_since_version = 1 Minimum protocol version required for the ping function.</p><h2>Detailed Description</h2>
<p>create desktop-style surfaces</p>
<p>xdg_shell allows clients to turn a wl_surface into a &quot;real window&quot; which can be dragged, resized, stacked, and moved around by the user. Everything about this interface is suited towards traditional desktop environments.</p>
<p>Definition at line <b>8758</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(<b>zxdg_positioner_v6_t</b>)&gt; &amp; zxdg_shell_v6_t::on_create_positioner ()</h3>
<p>create a positioner object</p>
<p><b>Parameters</b></p>
<p><i>id</i></p>
<p>Create a positioner object. A positioner object is used to position surfaces relative to some parent surface. See the interface description and xdg_surface.get_popup for details.</p>
<p>Definition at line <b>8191</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zxdg_shell_v6_t::on_destroy ()</h3>
<p>destroy xdg_shell Destroy this xdg_shell object.</p>

<p>Destroying a bound xdg_shell object while there are surfaces still alive created by this xdg_shell object instance is illegal and will result in a protocol error.</p>
<p>Definition at line <b>8185</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zxdg_surface_v6_t</b>, <b>surface_t</b>)&gt; &amp; zxdg_shell_v6_t::on_get_xdg_surface ()</h3>
<p>create a shell surface from a surface</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>surface</i></p>
<p>This creates an xdg_surface for the given surface. While xdg_surface itself is not a role, the corresponding surface may only be assigned a role extending xdg_surface, such as xdg_toplevel or xdg_popup.</p>

<p>This creates an xdg_surface for the given surface. An xdg_surface is used as basis to define a role to a given surface, such as xdg_toplevel or xdg_popup. It also manages functionality shared between xdg_surface based surface roles.</p>

<p>See the documentation of xdg_surface for more details about what an xdg_surface is and how it is used.</p>
<p>Definition at line <b>8197</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; zxdg_shell_v6_t::on_pong ()</h3>
<p>respond to a ping event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the ping event</p>
<p>A client must respond to a ping event with a pong request or the client may be deemed unresponsive. See xdg_shell.ping.</p>
<p>Definition at line <b>8203</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_shell_v6_t::ping (uint32_t serial, bool post = true)</h3>
<p>check if the client is alive</p>
<p><b>Parameters</b></p>
<p><i>serial</i> pass this to the pong request</p>
<p>The ping event asks the client if it's still alive. Pass the serial specified in the event back to the compositor by sending a &quot;pong&quot; request back with the specified serial. See xdg_shell.ping.</p>

<p>Compositors can use this to determine if the client is still alive. It's unspecified what will happen if the client doesn't respond to the ping request, or in what timeframe. Clients should try to respond in a reasonable amount of time.</p>

<p>A compositor is free to ping in any way it wants, but a client must always respond to any xdg_shell object it created.</p>
<p>Definition at line <b>8209</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_shell_v6_t::post_defunct_surfaces (std::string const &amp; msg)</h3>
<p>Post error: xdg_shell was destroyed before children.</p>
<p>Definition at line <b>8219</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_shell_v6_t::post_invalid_popup_parent (std::string const &amp; msg)</h3>
<p>Post error: the client specified an invalid popup parent surface.</p>
<p>Definition at line <b>8229</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_shell_v6_t::post_invalid_positioner (std::string const &amp; msg)</h3>
<p>Post error: the client provided an invalid positioner.</p>
<p>Definition at line <b>8239</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_shell_v6_t::post_invalid_surface_state (std::string const &amp; msg)</h3>
<p>Post error: the client provided an invalid surface state.</p>
<p>Definition at line <b>8234</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void zxdg_shell_v6_t::post_not_the_topmost_popup (std::string const &amp; msg)</h3>
<p>Post error: the client tried to map or destroy a non-topmost popup.</p>
<p>Definition at line <b>8224</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_shell_v6_t::post_role (std::string const &amp; msg)</h3>
<p>Post error: given wl_surface has another role.</p>
<p>Definition at line <b>8214</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zxdg_shell_v6_t::ping_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>ping</b> function.</p>
<p>Definition at line <b>8856</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
