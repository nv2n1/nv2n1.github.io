---
title: "wayland_server_data_source_t(3)"
name: "wayland_server_data_source_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_data_source_t/"
description: "wayland::server::data_source_t – offer to transfer data"
---

<p>wayland::server::data_source_t – offer to transfer data</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(std::string)&gt; &amp; on_offer ()
add an offered mime type std::function&lt; void()&gt; &amp; on_destroy ()
destroy the data source std::function&lt; void(data_device_manager_dnd_action)&gt; &amp; on_set_actions ()
set the available drag-and-drop actions void target (std::string const &amp;mime_type, bool post=true)
a target accepts an offered mime type void send (std::string const &amp;mime_type, int fd, bool post=true)
send the data void cancelled (bool post=true)
selection was cancelled void dnd_drop_performed (bool post=true)
the drag-and-drop operation physically finished bool can_dnd_drop_performed () const
Check whether the dnd_drop_performed function is available with the currently bound version of the protocol. void dnd_finished (bool post=true)
the drag-and-drop operation concluded bool can_dnd_finished () const
Check whether the dnd_finished function is available with the currently bound version of the protocol. void action (data_device_manager_dnd_action const &amp;dnd_action, bool post=true)
notify the selected action bool can_action () const
Check whether the action function is available with the currently bound version of the protocol. void post_invalid_action_mask (std::string const &amp;msg)
Post error: action mask contains invalid values. void post_invalid_source (std::string const &amp;msg)
Post error: source doesn't accept this request. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t target_since_version = 1 Minimum protocol version required for the target function. static constexpr std::uint32_t send_since_version = 1 Minimum protocol version required for the send function. static constexpr std::uint32_t cancelled_since_version = 1 Minimum protocol version required for the cancelled function. static constexpr std::uint32_t dnd_drop_performed_since_version = 3 Minimum protocol version required for the dnd_drop_performed function. static constexpr std::uint32_t dnd_finished_since_version = 3 Minimum protocol version required for the dnd_finished function. static constexpr std::uint32_t action_since_version = 3 Minimum protocol version required for the action function.</p><h2>Detailed Description</h2>
<p>offer to transfer data</p>
<p>The wl_data_source object is the source side of a wl_data_offer. It is created by the source client in a data transfer and provides a way to describe the offered data and a way to respond to requests to transfer the data.</p>
<p>Definition at line <b>1090</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void data_source_t::action (<b>data_device_manager_dnd_action</b> const &amp; dnd_action, bool post = true)</h3>
<p>notify the selected action</p>
<p><b>Parameters</b></p>
<p><i>dnd_action</i> action selected by the compositor</p>
<p>This event indicates the action selected by the compositor after matching the source/destination side actions. Only one action (or none) will be offered here.</p>

<p>This event can be emitted multiple times during the drag-and-drop operation, mainly in response to destination side changes through wl_data_offer.set_actions, and as the data device enters/leaves surfaces.</p>

<p>It is only possible to receive this event after wl_data_source.dnd_drop_performed if the drag-and-drop operation ended in an &quot;ask&quot; action, in which case the final wl_data_source.action event will happen immediately before wl_data_source.dnd_finished.</p>

<p>Compositors may also change the selected action on the fly, mainly in response to keyboard modifier changes during the drag-and-drop operation.</p>

<p>The most recent action received is always the valid one. The chosen action may change alongside negotiation (e.g. an &quot;ask&quot; action can turn into a &quot;move&quot; operation), so the effects of the final action must always be applied in wl_data_offer.dnd_finished.</p>

<p>Clients can trigger cursor surface changes from this point, so they reflect the current action.</p>
<p>Definition at line <b>2020</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool data_source_t::can_action () const</h3>
<p>Check whether the <b>action</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2025</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool data_source_t::can_dnd_drop_performed () const</h3>
<p>Check whether the <b>dnd_drop_performed</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2005</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool data_source_t::can_dnd_finished () const</h3>
<p>Check whether the <b>dnd_finished</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2015</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void data_source_t::cancelled (bool post = true)</h3>
<p>selection was cancelled This data source is no longer valid. There are several reasons why this could happen:</p>

<ul> <li>The data source has been replaced by another data source.</li> <li>The drag-and-drop operation was performed, but the drop destination did not accept any of the mime types offered through wl_data_source.target.</li> <li>The drag-and-drop operation was performed, but the drop destination did not select any of the actions present in the mask offered through wl_data_source.action.</li> <li>The drag-and-drop operation was performed but didn't happen over a surface.</li> <li>The compositor cancelled the drag-and-drop operation (e.g. compositor dependent timeouts to avoid stale drag-and-drop transfers).</li>
</ul>
<p>The client should clean up and destroy this data source.</p>

<p>For objects of version 2 or older, wl_data_source.cancelled will only be emitted if the data source was replaced by another data source.</p>
<p>Definition at line <b>1995</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void data_source_t::dnd_drop_performed (bool post = true)</h3>
<p>the drag-and-drop operation physically finished The user performed the drop action. This event does not indicate acceptance, wl_data_source.cancelled may still be emitted afterwards if the drop destination does not accept any mime type.</p>

<p>However, this event might however not be received if the compositor cancelled the drag-and-drop operation before this event could happen.</p>

<p>Note that the data_source may still be used in the future and should not be destroyed here.</p>
<p>Definition at line <b>2000</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void data_source_t::dnd_finished (bool post = true)</h3>
<p>the drag-and-drop operation concluded The drop destination finished interoperating with this data source, so the client is now free to destroy this data source and free all associated data.</p>

<p>If the action used to perform the operation was &quot;move&quot;, the source can now delete the transferred data.</p>
<p>Definition at line <b>2010</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; data_source_t::on_destroy ()</h3>
<p>destroy the data source Destroy the data source.</p>
<p>Definition at line <b>1973</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; data_source_t::on_offer ()</h3>
<p>add an offered mime type</p>
<p><b>Parameters</b></p>
<p><i>mime_type</i> mime type offered by the data source</p>
<p>This request adds a mime type to the set of mime types advertised to targets. Can be called several times to offer multiple types.</p>
<p>Definition at line <b>1967</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>data_device_manager_dnd_action</b>)&gt; &amp; data_source_t::on_set_actions ()</h3>
<p>set the available drag-and-drop actions</p>
<p><b>Parameters</b></p>
<p><i>dnd_actions</i> actions supported by the data source</p>
<p>Sets the actions that the source side client supports for this operation. This request may trigger wl_data_source.action and wl_data_offer.action events if the compositor needs to change the selected action.</p>

<p>The dnd_actions argument must contain only values expressed in the wl_data_device_manager.dnd_actions enum, otherwise it will result in a protocol error.</p>

<p>This request must be made once only, and can only be made on sources used in drag-and-drop, so it must be performed before wl_data_device.start_drag. Attempting to use the source other than for drag-and-drop will raise a protocol error.</p>
<p>Definition at line <b>1979</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void data_source_t::post_invalid_action_mask (std::string const &amp; msg)</h3>
<p>Post error: action mask contains invalid values.</p>
<p>Definition at line <b>2030</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void data_source_t::post_invalid_source (std::string const &amp; msg)</h3>
<p>Post error: source doesn't accept this request.</p>
<p>Definition at line <b>2035</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void data_source_t::send (std::string const &amp; mime_type, int fd, bool post = true)</h3>
<p>send the data</p>
<p><b>Parameters</b></p>
<p><i>mime_type</i> mime type for the data
<br/>
<i>fd</i> file descriptor for the data</p>
<p>Request for data from the client. Send the data as the specified mime type over the passed file descriptor, then close it.</p>
<p>Definition at line <b>1990</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void data_source_t::target (std::string const &amp; mime_type, bool post = true)</h3>
<p>a target accepts an offered mime type</p>
<p><b>Parameters</b></p>
<p><i>mime_type</i> mime type accepted by the target</p>
<p>Sent when a target accepts pointer_focus or motion events. If a target does not accept any of the offered types, type is NULL.</p>

<p>Used for feedback during drag-and-drop.</p>
<p>Definition at line <b>1985</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::data_source_t::action_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>action</b> function.</p>
<p>Definition at line <b>1294</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::data_source_t::cancelled_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>cancelled</b> function.</p>
<p>Definition at line <b>1213</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::data_source_t::dnd_drop_performed_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>dnd_drop_performed</b> function.</p>
<p>Definition at line <b>1232</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::data_source_t::dnd_finished_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>dnd_finished</b> function.</p>
<p>Definition at line <b>1253</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::data_source_t::send_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>send</b> function.</p>
<p>Definition at line <b>1183</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::data_source_t::target_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>target</b> function.</p>
<p>Definition at line <b>1168</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
