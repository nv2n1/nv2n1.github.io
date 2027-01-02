---
title: "wayland_server_registry_t(3)"
name: "wayland_server_registry_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_registry_t/"
description: "wayland::server::registry_t – global registry object"
---

<p>wayland::server::registry_t – global registry object</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(uint32_t, resource_t)&gt; &amp; on_bind ()
bind an object to the display void global (uint32_t name, std::string const &amp;interface, uint32_t version, bool post=true)
announce global object void global_remove (uint32_t name, bool post=true)
announce removal of global object bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t global_since_version = 1 Minimum protocol version required for the global function. static constexpr std::uint32_t global_remove_since_version = 1 Minimum protocol version required for the global_remove function.</p><h2>Detailed Description</h2>
<p>global registry object</p>
<p>The singleton global registry object. The server has a number of global objects that are available to all clients. These objects typically represent an actual object in the server (for example, an input device) or they are singleton objects that provide extension functionality.</p>

<p>When a client creates a registry object, the registry object will emit a global event for each global currently in the registry. Globals come and go as a result of device or monitor hotplugs, reconfiguration or other events, and the registry will send out global and global_remove events to keep the client up to date with the changes. To mark the end of the initial burst of events, the client can use the wl_display.sync request immediately after calling wl_display.get_registry.</p>

<p>A client can bind to a global object by using the bind request. This creates a client-side handle that lets the object emit events to the client and lets the client invoke requests on the object.</p>
<p>Definition at line <b>134</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void registry_t::global (uint32_t name, std::string const &amp; interface, uint32_t version, bool post = true)</h3>
<p>announce global object</p>
<p><b>Parameters</b></p>
<p><i>name</i> numeric name of the global object
<br/>
<i>interface</i> interface implemented by the object
<br/>
<i>version</i> interface version</p>
<p>Notify the client of global objects.</p>

<p>The event notifies the client that a global object with the given name is now available, and it implements the given version of the given interface.</p>
<p>Definition at line <b>1576</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void registry_t::global_remove (uint32_t name, bool post = true)</h3>
<p>announce removal of global object</p>
<p><b>Parameters</b></p>
<p><i>name</i> numeric name of the global object</p>
<p>Notify the client of removed global objects.</p>

<p>This event notifies the client that the global identified by name is no longer available. If the client bound to the global using the bind request, the client should now destroy that object.</p>

<p>The object remains valid and requests to the object will be ignored until the client destroys it, to avoid races between the global going away and a client sending a request to it.</p>
<p>Definition at line <b>1581</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, resource_t)&gt; &amp; registry_t::on_bind ()</h3>
<p>bind an object to the display</p>
<p><b>Parameters</b></p>
<p><i>name</i> unique numeric name of the object
<br/>
<i>id</i> bounded object</p>
<p>Binds a new, client-created object to the server using the specified name as the identifier.</p>
<p>Definition at line <b>1570</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::registry_t::global_remove_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>global_remove</b> function.</p>
<p>Definition at line <b>207</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::registry_t::global_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>global</b> function.</p>
<p>Definition at line <b>186</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
