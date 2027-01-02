---
title: "wayland_server_zwp_fullscreen_shell_v1_t(3)"
name: "wayland_server_zwp_fullscreen_shell_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_fullscreen_shell_v1_t/"
description: "wayland::server::zwp_fullscreen_shell_v1_t – displays a single surface per output"
---

<p>wayland::server::zwp_fullscreen_shell_v1_t – displays a single surface per output</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_release ()
release the wl_fullscreen_shell interface std::function&lt; void(surface_t, zwp_fullscreen_shell_v1_present_method, output_t)&gt; &amp; on_present_surface ()
present surface for display std::function&lt; void(surface_t, output_t, int32_t, zwp_fullscreen_shell_mode_feedback_v1_t)&gt; &amp; on_present_surface_for_mode ()
present surface for display at a particular mode void capability (zwp_fullscreen_shell_v1_capability const &amp;capability, bool post=true)
advertises a capability of the compositor void post_invalid_method (std::string const &amp;msg)
Post error: present_method is not known. void post_role (std::string const &amp;msg)
Post error: given wl_surface has another role. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t capability_since_version = 1 Minimum protocol version required for the capability function.</p><h2>Detailed Description</h2>
<p>displays a single surface per output</p>
<p>Displays a single surface per output.</p>

<p>This interface provides a mechanism for a single client to display simple full-screen surfaces. While there technically may be multiple clients bound to this interface, only one of those clients should be shown at a time.</p>

<p>To present a surface, the client uses either the present_surface or present_surface_for_mode requests. Presenting a surface takes effect on the next wl_surface.commit. See the individual requests for details about scaling and mode switches.</p>

<p>The client can have at most one surface per output at any time. Requesting a surface to be presented on an output that already has a surface replaces the previously presented surface. Presenting a null surface removes its content and effectively disables the output. Exactly what happens when an output is &quot;disabled&quot; is compositor-specific. The same surface may be presented on multiple outputs simultaneously.</p>

<p>Once a surface is presented on an output, it stays on that output until either the client removes it or the compositor destroys the output. This way, the client can update the output's contents by simply attaching a new buffer.</p>

<p>Warning! The protocol described in this file is experimental and backward incompatible changes may be made. Backward compatible changes may be added together with the corresponding interface version bump. Backward incompatible changes are done by bumping the version number in the protocol and interface names and resetting the interface version. Once the protocol is to be declared stable, the 'z' prefix and the version number in the protocol and interface names are removed and the interface version number is reset.</p>
<p>Definition at line <b>308</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_fullscreen_shell_v1_t::capability (zwp_fullscreen_shell_v1_capability const &amp; capability, bool post = true)</h3>
<p>advertises a capability of the compositor</p>
<p><b>Parameters</b></p>
<p><i>capability</i></p>
<p>Advertises a single capability of the compositor.</p>

<p>When the wl_fullscreen_shell interface is bound, this event is emitted once for each capability advertised. Valid capabilities are given by the wl_fullscreen_shell.capability enum. If clients want to take advantage of any of these capabilities, they should use a wl_display.sync request immediately after binding to ensure that they receive all the capability events.</p>
<p>Definition at line <b>4242</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(<b>surface_t</b>, zwp_fullscreen_shell_v1_present_method, <b>output_t</b>)&gt; &amp; zwp_fullscreen_shell_v1_t::on_present_surface ()</h3>
<p>present surface for display</p>
<p><b>Parameters</b></p>
<p><i>surface</i>
<br/>
<i>method</i>
<br/>
<i>output</i></p>
<p>Present a surface on the given output.</p>

<p>If the output is null, the compositor will present the surface on whatever display (or displays) it thinks best. In particular, this may replace any or all surfaces currently presented so it should not be used in combination with placing surfaces on specific outputs.</p>

<p>The method parameter is a hint to the compositor for how the surface is to be presented. In particular, it tells the compositor how to handle a size mismatch between the presented surface and the output. The compositor is free to ignore this parameter.</p>

<p>The &quot;zoom&quot;, &quot;zoom_crop&quot;, and &quot;stretch&quot; methods imply a scaling operation on the surface. This will override any kind of output scaling, so the buffer_scale property of the surface is effectively ignored.</p>

<p>This request gives the surface the role of a fullscreen shell surface. If the surface already has another role, it raises a role protocol error.</p>
<p>Definition at line <b>4230</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>surface_t</b>, <b>output_t</b>, int32_t, zwp_fullscreen_shell_mode_feedback_v1_t)&gt; &amp; zwp_fullscreen_shell_v1_t::on_present_surface_for_mode ()</h3>
<p>present surface for display at a particular mode</p>
<p><b>Parameters</b></p>
<p><i>surface</i>
<br/>
<i>output</i>
<br/>
<i>framerate</i>
<br/>
<i>feedback</i></p>
<p>Presents a surface on the given output for a particular mode.</p>

<p>If the current size of the output differs from that of the surface, the compositor will attempt to change the size of the output to match the surface. The result of the mode-switch operation will be returned via the provided wl_fullscreen_shell_mode_feedback object.</p>

<p>If the current output mode matches the one requested or if the compositor successfully switches the mode to match the surface, then the mode_successful event will be sent and the output will contain the contents of the given surface. If the compositor cannot match the output size to the surface size, the mode_failed will be sent and the output will contain the contents of the previously presented surface (if any). If another surface is presented on the given output before either of these has a chance to happen, the present_cancelled event will be sent.</p>

<p>Due to race conditions and other issues unknown to the client, no mode-switch operation is guaranteed to succeed. However, if the mode is one advertised by wl_output.mode or if the compositor advertises the ARBITRARY_MODES capability, then the client should expect that the mode-switch operation will usually succeed.</p>

<p>If the size of the presented surface changes, the resulting output is undefined. The compositor may attempt to change the output mode to compensate. However, there is no guarantee that a suitable mode will be found and the client has no way to be notified of success or failure.</p>

<p>The framerate parameter specifies the desired framerate for the output in mHz. The compositor is free to ignore this parameter. A value of 0 indicates that the client has no preference.</p>

<p>If the value of wl_output.scale differs from wl_surface.buffer_scale, then the compositor may choose a mode that matches either the buffer size or the surface size. In either case, the surface will fill the output.</p>

<p>This request gives the surface the role of a fullscreen shell surface. If the surface already has another role, it raises a role protocol error.</p>
<p>Definition at line <b>4236</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_fullscreen_shell_v1_t::on_release ()</h3>
<p>release the wl_fullscreen_shell interface Release the binding from the wl_fullscreen_shell interface.</p>

<p>This destroys the server-side object and frees this binding. If the client binds to wl_fullscreen_shell multiple times, it may wish to free some of those bindings.</p>
<p>Definition at line <b>4224</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_fullscreen_shell_v1_t::post_invalid_method (std::string const &amp; msg)</h3>
<p>Post error: present_method is not known.</p>
<p>Definition at line <b>4247</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void zwp_fullscreen_shell_v1_t::post_role (std::string const &amp; msg)</h3>
<p>Post error: given wl_surface has another role.</p>
<p>Definition at line <b>4252</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_fullscreen_shell_v1_t::capability_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>capability</b> function.</p>
<p>Definition at line <b>445</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
