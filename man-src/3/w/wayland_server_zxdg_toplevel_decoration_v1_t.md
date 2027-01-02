---
title: "wayland_server_zxdg_toplevel_decoration_v1_t(3)"
name: "wayland_server_zxdg_toplevel_decoration_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zxdg_toplevel_decoration_v1_t/"
description: "wayland::server::zxdg_toplevel_decoration_v1_t – decoration object for a toplevel surface"
---

<p>wayland::server::zxdg_toplevel_decoration_v1_t – decoration object for a toplevel surface</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the decoration object std::function&lt; void(zxdg_toplevel_decoration_v1_mode)&gt; &amp; on_set_mode ()
set the decoration mode std::function&lt; void()&gt; &amp; on_unset_mode ()
unset the decoration mode void configure (zxdg_toplevel_decoration_v1_mode const &amp;mode, bool post=true)
suggest a surface change void post_unconfigured_buffer (std::string const &amp;msg)
Post error: xdg_toplevel has a buffer attached before configure. void post_already_constructed (std::string const &amp;msg)
Post error: xdg_toplevel already has a decoration object. void post_orphaned (std::string const &amp;msg)
Post error: xdg_toplevel destroyed before the decoration object. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t configure_since_version = 1 Minimum protocol version required for the configure function.</p><h2>Detailed Description</h2>
<p>decoration object for a toplevel surface</p>
<p>The decoration object allows the compositor to toggle server-side window decorations for a toplevel surface. The client can request to switch to another mode.</p>

<p>The xdg_toplevel_decoration object must be destroyed before its xdg_toplevel.</p>
<p>Definition at line <b>7812</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zxdg_toplevel_decoration_v1_t::configure (zxdg_toplevel_decoration_v1_mode const &amp; mode, bool post = true)</h3>
<p>suggest a surface change</p>
<p><b>Parameters</b></p>
<p><i>mode</i> the decoration mode</p>
<p>The configure event asks the client to change its decoration mode. The configured state should not be applied immediately. Clients must send an ack_configure in response to this event. See xdg_surface.configure and xdg_surface.ack_configure for details.</p>

<p>A configure event can be sent at any time. The specified mode must be obeyed by the client.</p>
<p>Definition at line <b>7626</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zxdg_toplevel_decoration_v1_t::on_destroy ()</h3>
<p>destroy the decoration object Switch back to a mode without any server-side decorations at the next commit.</p>
<p>Definition at line <b>7608</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(zxdg_toplevel_decoration_v1_mode)&gt; &amp; zxdg_toplevel_decoration_v1_t::on_set_mode ()</h3>
<p>set the decoration mode</p>
<p><b>Parameters</b></p>
<p><i>mode</i> the decoration mode</p>
<p>Set the toplevel surface decoration mode. This informs the compositor that the client prefers the provided decoration mode.</p>

<p>After requesting a decoration mode, the compositor will respond by emitting an xdg_surface.configure event. The client should then update its content, drawing it without decorations if the received mode is server-side decorations. The client must also acknowledge the configure when committing the new content (see xdg_surface.ack_configure).</p>

<p>The compositor can decide not to use the client's mode and enforce a different mode instead.</p>

<p>Clients whose decoration mode depend on the xdg_toplevel state may send a set_mode request in response to an xdg_surface.configure event and wait for the next xdg_surface.configure event to prevent unwanted state. Such clients are responsible for preventing configure loops and must make sure not to send multiple successive set_mode requests with the same decoration mode.</p>
<p>Definition at line <b>7614</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zxdg_toplevel_decoration_v1_t::on_unset_mode ()</h3>
<p>unset the decoration mode Unset the toplevel surface decoration mode. This informs the compositor that the client doesn't prefer a particular decoration mode.</p>

<p>This request has the same semantics as set_mode.</p>
<p>Definition at line <b>7620</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_toplevel_decoration_v1_t::post_already_constructed (std::string const &amp; msg)</h3>
<p>Post error: xdg_toplevel already has a decoration object.</p>
<p>Definition at line <b>7636</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void zxdg_toplevel_decoration_v1_t::post_orphaned (std::string const &amp; msg)</h3>
<p>Post error: xdg_toplevel destroyed before the decoration object.</p>
<p>Definition at line <b>7641</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_toplevel_decoration_v1_t::post_unconfigured_buffer (std::string const &amp; msg)</h3>
<p>Post error: xdg_toplevel has a buffer attached before configure.</p>
<p>Definition at line <b>7631</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zxdg_toplevel_decoration_v1_t::configure_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>configure</b> function.</p>
<p>Definition at line <b>7899</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
