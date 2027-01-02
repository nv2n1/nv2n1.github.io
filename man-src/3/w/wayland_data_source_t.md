---
title: "wayland_data_source_t(3)"
name: "wayland_data_source_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_data_source_t/"
description: "wayland::data_source_t – offer to transfer data"
---

<p>wayland::data_source_t – offer to transfer data</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void offer (std::string const &amp;mime_type) add an offered mime type void set_actions (data_device_manager_dnd_action const &amp;dnd_actions) set the available drag-and-drop actions bool can_set_actions () const Check whether the set_actions function is available with the currently bound version of the protocol. std::function&lt; void(std::string)&gt; &amp; on_target () a target accepts an offered mime type std::function&lt; void(std::string, int)&gt; &amp; on_send () send the data std::function&lt; void()&gt; &amp; on_cancelled () selection was cancelled std::function&lt; void()&gt; &amp; on_dnd_drop_performed () the drag-and-drop operation physically finished std::function&lt; void()&gt; &amp; on_dnd_finished () the drag-and-drop operation concluded std::function&lt; void(data_device_manager_dnd_action)&gt; &amp; on_action () notify the selected action uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t offer_since_version = 1 Minimum protocol version required for the offer function. static constexpr std::uint32_t set_actions_since_version = 3 Minimum protocol version required for the set_actions function.</p><h2>Detailed Description</h2>
<p>offer to transfer data</p>
<p>The wl_data_source object is the source side of a wl_data_offer. It is created by the source client in a data transfer and provides a way to describe the offered data and a way to respond to requests to transfer the data.</p>
<p>Definition at line <b>1002</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>bool data_source_t::can_set_actions () const</h3>
<p>Check whether the <b>set_actions</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2158</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>void data_source_t::offer (std::string const &amp; mime_type)</h3>
<p>add an offered mime type</p>
<p><b>Parameters</b></p>
<p><i>mime_type</i> mime type offered by the data source</p>
<p>This request adds a mime type to the set of mime types advertised to targets. Can be called several times to offer multiple types.</p>
<p>Definition at line <b>2147</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>data_device_manager_dnd_action</b>)&gt; &amp; data_source_t::on_action ()</h3>
<p>notify the selected action</p>
<p><b>Parameters</b></p>
<p><i>dnd_action</i> action selected by the compositor</p>
<p>This event indicates the action selected by the compositor after matching the source/destination side actions. Only one action (or none) will be offered here.</p>

<p>This event can be emitted multiple times during the drag-and-drop operation, mainly in response to destination side changes through wl_data_offer.set_actions, and as the data device enters/leaves surfaces.</p>

<p>It is only possible to receive this event after wl_data_source.dnd_drop_performed if the drag-and-drop operation ended in an &quot;ask&quot; action, in which case the final wl_data_source.action event will happen immediately before wl_data_source.dnd_finished.</p>

<p>Compositors may also change the selected action on the fly, mainly in response to keyboard modifier changes during the drag-and-drop operation.</p>

<p>The most recent action received is always the valid one. The chosen action may change alongside negotiation (e.g. an &quot;ask&quot; action can turn into a &quot;move&quot; operation), so the effects of the final action must always be applied in wl_data_offer.dnd_finished.</p>

<p>Clients can trigger cursor surface changes from this point, so they reflect the current action.</p>
<p>Definition at line <b>2189</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; data_source_t::on_cancelled ()</h3>
<p>selection was cancelled This data source is no longer valid. There are several reasons why this could happen:</p>

<ul> <li>The data source has been replaced by another data source.</li> <li>The drag-and-drop operation was performed, but the drop destination did not accept any of the mime types offered through wl_data_source.target.</li> <li>The drag-and-drop operation was performed, but the drop destination did not select any of the actions present in the mask offered through wl_data_source.action.</li> <li>The drag-and-drop operation was performed but didn't happen over a surface.</li> <li>The compositor cancelled the drag-and-drop operation (e.g. compositor dependent timeouts to avoid stale drag-and-drop transfers).</li>
</ul>
<p>The client should clean up and destroy this data source.</p>

<p>For objects of version 2 or older, wl_data_source.cancelled will only be emitted if the data source was replaced by another data source.</p>
<p>Definition at line <b>2174</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; data_source_t::on_dnd_drop_performed ()</h3>
<p>the drag-and-drop operation physically finished The user performed the drop action. This event does not indicate acceptance, wl_data_source.cancelled may still be emitted afterwards if the drop destination does not accept any mime type.</p>

<p>However, this event might however not be received if the compositor cancelled the drag-and-drop operation before this event could happen.</p>

<p>Note that the data_source may still be used in the future and should not be destroyed here.</p>
<p>Definition at line <b>2179</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; data_source_t::on_dnd_finished ()</h3>
<p>the drag-and-drop operation concluded The drop destination finished interoperating with this data source, so the client is now free to destroy this data source and free all associated data.</p>

<p>If the action used to perform the operation was &quot;move&quot;, the source can now delete the transferred data.</p>
<p>Definition at line <b>2184</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(std::string, int)&gt; &amp; data_source_t::on_send ()</h3>
<p>send the data</p>
<p><b>Parameters</b></p>
<p><i>mime_type</i> mime type for the data
<br/>
<i>fd</i> file descriptor for the data</p>
<p>Request for data from the client. Send the data as the specified mime type over the passed file descriptor, then close it.</p>
<p>Definition at line <b>2169</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; data_source_t::on_target ()</h3>
<p>a target accepts an offered mime type</p>
<p><b>Parameters</b></p>
<p><i>mime_type</i> mime type accepted by the target</p>
<p>Sent when a target accepts pointer_focus or motion events. If a target does not accept any of the offered types, type is NULL.</p>

<p>Used for feedback during drag-and-drop.</p>
<p>Definition at line <b>2164</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void data_source_t::set_actions (<b>data_device_manager_dnd_action</b> const &amp; dnd_actions)</h3>
<p>set the available drag-and-drop actions</p>
<p><b>Parameters</b></p>
<p><i>dnd_actions</i> actions supported by the data source</p>
<p>Sets the actions that the source side client supports for this operation. This request may trigger wl_data_source.action and wl_data_offer.action events if the compositor needs to change the selected action.</p>

<p>The dnd_actions argument must contain only values expressed in the wl_data_device_manager.dnd_actions enum, otherwise it will result in a protocol error.</p>

<p>This request must be made once only, and can only be made on sources used in drag-and-drop, so it must be performed before wl_data_device.start_drag. Attempting to use the source other than for drag-and-drop will raise a protocol error.</p>
<p>Definition at line <b>2153</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::data_source_t::offer_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>offer</b> function.</p>
<p>Definition at line <b>1042</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::data_source_t::set_actions_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_actions</b> function.</p>
<p>Definition at line <b>1066</b> of file <b>wayland-client-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
