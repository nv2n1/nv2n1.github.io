---
title: "wayland_data_offer_t(3)"
name: "wayland_data_offer_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_data_offer_t/"
description: "wayland::data_offer_t – offer to transfer data"
---

<p>wayland::data_offer_t – offer to transfer data</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void accept (uint32_t serial, std::string const &amp;mime_type) accept one of the offered mime types void receive (std::string const &amp;mime_type, int fd) request that the data is transferred void finish () the offer will no longer be used bool can_finish () const Check whether the finish function is available with the currently bound version of the protocol. void set_actions (data_device_manager_dnd_action const &amp;dnd_actions, data_device_manager_dnd_action const &amp;preferred_action) set the available/preferred drag-and-drop actions bool can_set_actions () const Check whether the set_actions function is available with the currently bound version of the protocol. std::function&lt; void(std::string)&gt; &amp; on_offer () advertise offered mime type std::function&lt; void(data_device_manager_dnd_action)&gt; &amp; on_source_actions () notify the source-side available actions std::function&lt; void(data_device_manager_dnd_action)&gt; &amp; on_action () notify the selected action uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t accept_since_version = 1 Minimum protocol version required for the accept function. static constexpr std::uint32_t receive_since_version = 1 Minimum protocol version required for the receive function. static constexpr std::uint32_t finish_since_version = 3 Minimum protocol version required for the finish function. static constexpr std::uint32_t set_actions_since_version = 3 Minimum protocol version required for the set_actions function.</p><h2>Detailed Description</h2>
<p>offer to transfer data</p>
<p>A wl_data_offer represents a piece of data offered for transfer by another client (the source client). It is used by the copy-and-paste and drag-and-drop mechanisms. The offer describes the different mime types that the data can be converted to and provides the mechanism for transferring the data directly from the source client.</p>
<p>Definition at line <b>760</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>Definition at line <b>117</b> of file <b>wayland-client.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void data_offer_t::accept (uint32_t serial, std::string const &amp; mime_type)</h3>
<p>accept one of the offered mime types</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the accept request
<br/>
<i>mime_type</i> mime type accepted by the client</p>
<p>Indicate that the client can accept the given mime type, or NULL for not accepted.</p>

<p>For objects of version 2 or older, this request is used by the client to give feedback whether the client can receive the given mime type, or NULL if none is accepted; the feedback does not determine whether the drag-and-drop operation succeeds or not.</p>

<p>For objects of version 3 or newer, this request determines the final result of the drag-and-drop operation. If the end result is that no mime types were accepted, the drag-and-drop operation will be cancelled and the corresponding drag source will receive wl_data_source.cancelled. Clients may still use this event in conjunction with wl_data_source.action for feedback.</p>
<p>Definition at line <b>2028</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>wl_proxy * wayland::proxy_t::c_ptr () const [inherited]</h3>
<p>Get a pointer to the underlying C struct.</p>
<p><b>Returns</b></p>
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>bool data_offer_t::can_finish () const</h3>
<p>Check whether the <b>finish</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2045</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>bool data_offer_t::can_set_actions () const</h3>
<p>Check whether the <b>set_actions</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2056</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void data_offer_t::finish ()</h3>
<p>the offer will no longer be used Notifies the compositor that the drag destination successfully finished the drag-and-drop operation.</p>

<p>Upon receiving this request, the compositor will emit wl_data_source.dnd_finished on the drag source client.</p>

<p>It is a client error to perform other requests than wl_data_offer.destroy after this one. It is also an error to perform this request after a NULL mime type has been set in wl_data_offer.accept or no action was received through wl_data_offer.action.</p>

<p>If wl_data_offer.finish request is received for a non drag and drop operation, the invalid_finish protocol error is raised.</p>
<p>Definition at line <b>2040</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void(<b>data_device_manager_dnd_action</b>)&gt; &amp; data_offer_t::on_action ()</h3>
<p>notify the selected action</p>
<p><b>Parameters</b></p>
<p><i>dnd_action</i> action selected by the compositor</p>
<p>This event indicates the action selected by the compositor after matching the source/destination side actions. Only one action (or none) will be offered here.</p>

<p>This event can be emitted multiple times during the drag-and-drop operation in response to destination side action changes through wl_data_offer.set_actions.</p>

<p>This event will no longer be emitted after wl_data_device.drop happened on the drag-and-drop destination, the client must honor the last action received, or the last preferred one set through wl_data_offer.set_actions when handling an &quot;ask&quot; action.</p>

<p>Compositors may also change the selected action on the fly, mainly in response to keyboard modifier changes during the drag-and-drop operation.</p>

<p>The most recent action received is always the valid one. Prior to receiving wl_data_device.drop, the chosen action may change (e.g. due to keyboard modifiers being pressed). At the time of receiving wl_data_device.drop the drag-and-drop destination must honor the last action received.</p>

<p>Action changes may still happen after wl_data_device.drop, especially on &quot;ask&quot; actions, where the drag-and-drop destination may choose another action afterwards. Action changes happening at this stage are always the result of inter-client negotiation, the compositor shall no longer be able to induce a different action.</p>

<p>Upon &quot;ask&quot; actions, it is expected that the drag-and-drop destination may potentially choose a different action and/or mime type, based on wl_data_offer.source_actions and finally chosen by the user (e.g. popping up a menu with the available options). The final wl_data_offer.set_actions and wl_data_offer.accept requests must happen before the call to wl_data_offer.finish.</p>
<p>Definition at line <b>2072</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; data_offer_t::on_offer ()</h3>
<p>advertise offered mime type</p>
<p><b>Parameters</b></p>
<p><i>mime_type</i> offered mime type</p>
<p>Sent immediately after creating the wl_data_offer object. One event per offered mime type.</p>
<p>Definition at line <b>2062</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>data_device_manager_dnd_action</b>)&gt; &amp; data_offer_t::on_source_actions ()</h3>
<p>notify the source-side available actions</p>
<p><b>Parameters</b></p>
<p><i>source_actions</i> actions offered by the data source</p>
<p>This event indicates the actions offered by the data source. It will be sent right after wl_data_device.enter, or anytime the source side changes its offered actions through wl_data_source.set_actions.</p>
<p>Definition at line <b>2067</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void data_offer_t::receive (std::string const &amp; mime_type, int fd)</h3>
<p>request that the data is transferred</p>
<p><b>Parameters</b></p>
<p><i>mime_type</i> mime type desired by receiver
<br/>
<i>fd</i> file descriptor for data transfer</p>
<p>To transfer the offered data, the client issues this request and indicates the mime type it wants to receive. The transfer happens through the passed file descriptor (typically created with the pipe system call). The source client writes the data in the mime type representation requested and then closes the file descriptor.</p>

<p>The receiving client reads from the read end of the pipe until EOF and then closes its end, at which point the transfer is complete.</p>

<p>This request may happen multiple times for different mime types, both before and after wl_data_device.drop. Drag-and-drop destination clients may preemptively fetch data or examine it more closely to determine acceptance.</p>
<p>Definition at line <b>2034</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void data_offer_t::set_actions (<b>data_device_manager_dnd_action</b> const &amp; dnd_actions, <b>data_device_manager_dnd_action</b> const &amp; preferred_action)</h3>
<p>set the available/preferred drag-and-drop actions</p>
<p><b>Parameters</b></p>
<p><i>dnd_actions</i> actions supported by the destination client
<br/>
<i>preferred_action</i> action preferred by the destination client</p>
<p>Sets the actions that the destination side client supports for this operation. This request may trigger the emission of wl_data_source.action and wl_data_offer.action events if the compositor needs to change the selected action.</p>

<p>This request can be called multiple times throughout the drag-and-drop operation, typically in response to wl_data_device.enter or wl_data_device.motion events.</p>

<p>This request determines the final result of the drag-and-drop operation. If the end result is that no action is accepted, the drag source will receive wl_data_source.cancelled.</p>

<p>The dnd_actions argument must contain only values expressed in the wl_data_device_manager.dnd_actions enum, and the preferred_action argument must only contain one of those values set, otherwise it will result in a protocol error.</p>

<p>While managing an &quot;ask&quot; action, the destination drag-and-drop client may perform further wl_data_offer.receive requests, and is expected to perform one last wl_data_offer.set_actions request with a preferred action other than &quot;ask&quot; (and optionally wl_data_offer.accept) before requesting wl_data_offer.finish, in order to convey the action selected by the user. If the preferred action is not in the wl_data_offer.source_actions mask, an error will be raised.</p>

<p>If the &quot;ask&quot; action is dismissed (e.g. user cancellation), the client is expected to perform wl_data_offer.destroy right away.</p>

<p>This request can only be made on drag-and-drop offers, a protocol error will be raised otherwise.</p>
<p>Definition at line <b>2051</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::data_offer_t::accept_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>accept</b> function.</p>
<p>Definition at line <b>809</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::data_offer_t::finish_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>finish</b> function.</p>
<p>Definition at line <b>860</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::data_offer_t::receive_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>receive</b> function.</p>
<p>Definition at line <b>836</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::data_offer_t::set_actions_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_actions</b> function.</p>
<p>Definition at line <b>908</b> of file <b>wayland-client-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
