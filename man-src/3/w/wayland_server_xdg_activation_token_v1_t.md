---
title: "wayland_server_xdg_activation_token_v1_t(3)"
name: "wayland_server_xdg_activation_token_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_xdg_activation_token_v1_t/"
description: "wayland::server::xdg_activation_token_v1_t – an exported activation handle"
---

<p>wayland::server::xdg_activation_token_v1_t – an exported activation handle</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(uint32_t, seat_t)&gt; &amp; on_set_serial ()
specifies the seat and serial of the activating event std::function&lt; void(std::string)&gt; &amp; on_set_app_id ()
specifies the application being activated std::function&lt; void(surface_t)&gt; &amp; on_set_surface ()
specifies the application being activated std::function&lt; void()&gt; &amp; on_commit ()
issues the token request std::function&lt; void()&gt; &amp; on_destroy ()
destroy the xdg_activation_token_v1 object void done (std::string const &amp;token, bool post=true)
the exported activation token void post_already_used (std::string const &amp;msg)
Post error: The token has already been used previously. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t done_since_version = 1 Minimum protocol version required for the done function.</p><h2>Detailed Description</h2>
<p>an exported activation handle</p>
<p>An object for setting up a token and receiving a token handle that can be passed as an activation token to another client.</p>

<p>The object is created using the xdg_activation_v1.get_activation_token request. This object should then be populated with the app_id, surface and serial information and committed. The compositor shall then issue a done event with the token. In case the request's parameters are invalid, the compositor will provide an invalid token.</p>
<p>Definition at line <b>7599</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void xdg_activation_token_v1_t::done (std::string const &amp; token, bool post = true)</h3>
<p>the exported activation token</p>
<p><b>Parameters</b></p>
<p><i>token</i> the exported activation token</p>
<p>The 'done' event contains the unique token of this activation request and notifies that the provider is done.</p>

<p>Applications will typically receive the token through the XDG_ACTIVATION_TOKEN environment variable as set by its launcher, and should unset the environment variable right after this request, in order to avoid propagating it to child processes.</p>

<p>Applications implementing the D-Bus interface org.freedesktop.Application should get their token under XDG_ACTIVATION_TOKEN on their platform_data.</p>

<p>Presentation tokens may be transferred across clients through means not described in this protocol.</p>
<p>Definition at line <b>7508</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; xdg_activation_token_v1_t::on_commit ()</h3>
<p>issues the token request Requests an activation token based on the different parameters that have been offered through set_serial, set_surface and set_app_id.</p>
<p>Definition at line <b>7496</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; xdg_activation_token_v1_t::on_destroy ()</h3>
<p>destroy the xdg_activation_token_v1 object Notify the compositor that the xdg_activation_token_v1 object will no longer be used.</p>
<p>Definition at line <b>7502</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; xdg_activation_token_v1_t::on_set_app_id ()</h3>
<p>specifies the application being activated</p>
<p><b>Parameters</b></p>
<p><i>app_id</i> the application id of the client being activated.</p>
<p>The requesting client can specify an app_id to associate the token being created with it.</p>

<p>Must be sent before commit. This information is optional.</p>
<p>Definition at line <b>7484</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, <b>seat_t</b>)&gt; &amp; xdg_activation_token_v1_t::on_set_serial ()</h3>
<p>specifies the seat and serial of the activating event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> the serial of the event that triggered the activation
<br/>
<i>seat</i> the wl_seat of the event</p>
<p>Provides information about the seat and serial event that requested the token.</p>

<p>Must be sent before commit. This information is optional.</p>
<p>Definition at line <b>7478</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>surface_t</b>)&gt; &amp; xdg_activation_token_v1_t::on_set_surface ()</h3>
<p>specifies the application being activated</p>
<p><b>Parameters</b></p>
<p><i>surface</i> the requesting surface</p>
<p>The requesting client can specify a surface to associate the token being created with it.</p>

<p>Must be triggered before commit. This information is optional.</p>
<p>Definition at line <b>7490</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void xdg_activation_token_v1_t::post_already_used (std::string const &amp; msg)</h3>
<p>Post error: The token has already been used previously.</p>
<p>Definition at line <b>7513</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::xdg_activation_token_v1_t::done_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>done</b> function.</p>
<p>Definition at line <b>7701</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
