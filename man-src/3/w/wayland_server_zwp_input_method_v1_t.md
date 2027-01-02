---
title: "wayland_server_zwp_input_method_v1_t(3)"
name: "wayland_server_zwp_input_method_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_input_method_v1_t/"
description: "wayland::server::zwp_input_method_v1_t – input method"
---

<p>wayland::server::zwp_input_method_v1_t – input method</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>void activate (bool post=true)
activate event void deactivate (zwp_input_method_context_v1_t const &amp;context, bool post=true)
deactivate event bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t activate_since_version = 1 Minimum protocol version required for the activate function. static constexpr std::uint32_t deactivate_since_version = 1 Minimum protocol version required for the deactivate function.</p><h2>Detailed Description</h2>
<p>input method</p>
<p>An input method object is responsible for composing text in response to input from hardware or virtual keyboards. There is one input method object per seat. On activate there is a new input method context object created which allows the input method to communicate with the text input.</p>
<p>Definition at line <b>1047</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_input_method_v1_t::activate (bool post = true)</h3>
<p>activate event A text input was activated. Creates an input method context object which allows communication with the text input.</p>
<p>Definition at line <b>4603</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_input_method_v1_t::deactivate (<b>zwp_input_method_context_v1_t</b> const &amp; context, bool post = true)</h3>
<p>deactivate event</p>
<p><b>Parameters</b></p>
<p><i>context</i></p>
<p>The text input corresponding to the context argument was deactivated. The input method context should be destroyed after deactivation is handled.</p>
<p>Definition at line <b>4608</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_input_method_v1_t::activate_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>activate</b> function.</p>
<p>Definition at line <b>1082</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_input_method_v1_t::deactivate_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>deactivate</b> function.</p>
<p>Definition at line <b>1096</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
