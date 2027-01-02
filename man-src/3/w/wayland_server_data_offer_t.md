---
title: "wayland_server_data_offer_t(3)"
name: "wayland_server_data_offer_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_data_offer_t/"
description: "wayland::server::data_offer_t – offer to transfer data"
---

<p>wayland::server::data_offer_t – offer to transfer data</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(uint32_t, std::string)&gt; &amp; on_accept ()
accept one of the offered mime types std::function&lt; void(std::string, int)&gt; &amp; on_receive ()
request that the data is transferred std::function&lt; void()&gt; &amp; on_destroy ()
destroy data offer std::function&lt; void()&gt; &amp; on_finish ()
the offer will no longer be used std::function&lt; void(data_device_manager_dnd_action, data_device_manager_dnd_action)&gt; &amp; on_set_actions ()
set the available/preferred drag-and-drop actions void offer (std::string const &amp;mime_type, bool post=true)
advertise offered mime type void source_actions (data_device_manager_dnd_action const &amp;source_actions, bool post=true)
notify the source-side available actions bool can_source_actions () const
Check whether the source_actions function is available with the currently bound version of the protocol. void action (data_device_manager_dnd_action const &amp;dnd_action, bool post=true)
notify the selected action bool can_action () const
Check whether the action function is available with the currently bound version of the protocol. void post_invalid_finish (std::string const &amp;msg)
Post error: finish request was called untimely. void post_invalid_action_mask (std::string const &amp;msg)
Post error: action mask contains invalid values. void post_invalid_action (std::string const &amp;msg)
Post error: action argument has an invalid value. void post_invalid_offer (std::string const &amp;msg)
Post error: offer doesn't accept this request. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t offer_since_version = 1 Minimum protocol version required for the offer function. static constexpr std::uint32_t source_actions_since_version = 3 Minimum protocol version required for the source_actions function. static constexpr std::uint32_t action_since_version = 3 Minimum protocol version required for the action function.</p><h2>Detailed Description</h2>
<p>offer to transfer data</p>
<p>A wl_data_offer represents a piece of data offered for transfer by another client (the source client). It is used by the copy-and-paste and drag-and-drop mechanisms. The offer describes the different mime types that the data can be converted to and provides the mechanism for transferring the data directly from the source client.</p>
<p>Definition at line <b>822</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void data_offer_t::action (<b>data_device_manager_dnd_action</b> const &amp; dnd_action, bool post = true)</h3>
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
<p>Definition at line <b>1893</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool data_offer_t::can_action () const</h3>
<p>Check whether the <b>action</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>1898</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool data_offer_t::can_source_actions () const</h3>
<p>Check whether the <b>source_actions</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>1888</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void data_offer_t::offer (std::string const &amp; mime_type, bool post = true)</h3>
<p>advertise offered mime type</p>
<p><b>Parameters</b></p>
<p><i>mime_type</i> offered mime type</p>
<p>Sent immediately after creating the wl_data_offer object. One event per offered mime type.</p>
<p>Definition at line <b>1878</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, std::string)&gt; &amp; data_offer_t::on_accept ()</h3>
<p>accept one of the offered mime types</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the accept request
<br/>
<i>mime_type</i> mime type accepted by the client</p>
<p>Indicate that the client can accept the given mime type, or NULL for not accepted.</p>

<p>For objects of version 2 or older, this request is used by the client to give feedback whether the client can receive the given mime type, or NULL if none is accepted; the feedback does not determine whether the drag-and-drop operation succeeds or not.</p>

<p>For objects of version 3 or newer, this request determines the final result of the drag-and-drop operation. If the end result is that no mime types were accepted, the drag-and-drop operation will be cancelled and the corresponding drag source will receive wl_data_source.cancelled. Clients may still use this event in conjunction with wl_data_source.action for feedback.</p>
<p>Definition at line <b>1848</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; data_offer_t::on_destroy ()</h3>
<p>destroy data offer Destroy the data offer.</p>
<p>Definition at line <b>1860</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; data_offer_t::on_finish ()</h3>
<p>the offer will no longer be used Notifies the compositor that the drag destination successfully finished the drag-and-drop operation.</p>

<p>Upon receiving this request, the compositor will emit wl_data_source.dnd_finished on the drag source client.</p>

<p>It is a client error to perform other requests than wl_data_offer.destroy after this one. It is also an error to perform this request after a NULL mime type has been set in wl_data_offer.accept or no action was received through wl_data_offer.action.</p>

<p>If wl_data_offer.finish request is received for a non drag and drop operation, the invalid_finish protocol error is raised.</p>
<p>Definition at line <b>1866</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(std::string, int)&gt; &amp; data_offer_t::on_receive ()</h3>
<p>request that the data is transferred</p>
<p><b>Parameters</b></p>
<p><i>mime_type</i> mime type desired by receiver
<br/>
<i>fd</i> file descriptor for data transfer</p>
<p>To transfer the offered data, the client issues this request and indicates the mime type it wants to receive. The transfer happens through the passed file descriptor (typically created with the pipe system call). The source client writes the data in the mime type representation requested and then closes the file descriptor.</p>

<p>The receiving client reads from the read end of the pipe until EOF and then closes its end, at which point the transfer is complete.</p>

<p>This request may happen multiple times for different mime types, both before and after wl_data_device.drop. Drag-and-drop destination clients may preemptively fetch data or examine it more closely to determine acceptance.</p>
<p>Definition at line <b>1854</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>data_device_manager_dnd_action</b>, <b>data_device_manager_dnd_action</b>)&gt; &amp; data_offer_t::on_set_actions ()</h3>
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
<p>Definition at line <b>1872</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void data_offer_t::post_invalid_action (std::string const &amp; msg)</h3>
<p>Post error: action argument has an invalid value.</p>
<p>Definition at line <b>1913</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void data_offer_t::post_invalid_action_mask (std::string const &amp; msg)</h3>
<p>Post error: action mask contains invalid values.</p>
<p>Definition at line <b>1908</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void data_offer_t::post_invalid_finish (std::string const &amp; msg)</h3>
<p>Post error: finish request was called untimely.</p>
<p>Definition at line <b>1903</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void data_offer_t::post_invalid_offer (std::string const &amp; msg)</h3>
<p>Post error: offer doesn't accept this request.</p>
<p>Definition at line <b>1918</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void data_offer_t::source_actions (<b>data_device_manager_dnd_action</b> const &amp; source_actions, bool post = true)</h3>
<p>notify the source-side available actions</p>
<p><b>Parameters</b></p>
<p><i>source_actions</i> actions offered by the data source</p>
<p>This event indicates the actions offered by the data source. It will be sent right after wl_data_device.enter, or anytime the source side changes its offered actions through wl_data_source.set_actions.</p>
<p>Definition at line <b>1883</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::data_offer_t::action_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>action</b> function.</p>
<p>Definition at line <b>1039</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::data_offer_t::offer_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>offer</b> function.</p>
<p>Definition at line <b>974</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::data_offer_t::source_actions_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>source_actions</b> function.</p>
<p>Definition at line <b>988</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
