---
title: "wayland_data_device_t(3)"
name: "wayland_data_device_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_data_device_t/"
description: "wayland::data_device_t – data transfer device"
---

<p>wayland::data_device_t – data transfer device</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void start_drag (data_source_t const &amp;source, surface_t const &amp;origin, surface_t const &amp;icon, uint32_t serial) start drag-and-drop operation void set_selection (data_source_t const &amp;source, uint32_t serial) copy data to the selection void release () destroy data device bool can_release () const Check whether the release function is available with the currently bound version of the protocol. std::function&lt; void(data_offer_t)&gt; &amp; on_data_offer () introduce a new wl_data_offer std::function&lt; void(uint32_t, surface_t, double, double, data_offer_t)&gt; &amp; on_enter () initiate drag-and-drop session std::function&lt; void()&gt; &amp; on_leave () end drag-and-drop session std::function&lt; void(uint32_t, double, double)&gt; &amp; on_motion () drag-and-drop session motion std::function&lt; void()&gt; &amp; on_drop () end drag-and-drop session successfully std::function&lt; void(data_offer_t)&gt; &amp; on_selection () advertise new selection uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t start_drag_since_version = 1 Minimum protocol version required for the start_drag function. static constexpr std::uint32_t set_selection_since_version = 1 Minimum protocol version required for the set_selection function. static constexpr std::uint32_t release_since_version = 2 Minimum protocol version required for the release function.</p><h2>Detailed Description</h2>
<p>data transfer device</p>
<p>There is one wl_data_device per seat which can be obtained from the global wl_data_device_manager singleton.</p>

<p>A wl_data_device provides access to inter-client data transfer mechanisms such as copy-and-paste and drag-and-drop.</p>
<p>Definition at line <b>1203</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>bool data_device_t::can_release () const</h3>
<p>Check whether the <b>release</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2288</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void(<b>data_offer_t</b>)&gt; &amp; data_device_t::on_data_offer ()</h3>
<p>introduce a new wl_data_offer</p>
<p><b>Parameters</b></p>
<p><i>id</i> the new data_offer object</p>
<p>The data_offer event introduces a new wl_data_offer object, which will subsequently be used in either the data_device.enter event (for drag-and-drop) or the data_device.selection event (for selections). Immediately following the data_device.data_offer event, the new data_offer object will send out data_offer.offer events to describe the mime types it offers.</p>
<p>Definition at line <b>2294</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; data_device_t::on_drop ()</h3>
<p>end drag-and-drop session successfully The event is sent when a drag-and-drop operation is ended because the implicit grab is removed.</p>

<p>The drag-and-drop destination is expected to honor the last action received through wl_data_offer.action, if the resulting action is &quot;copy&quot; or &quot;move&quot;, the destination can still perform wl_data_offer.receive requests, and is expected to end all transfers with a wl_data_offer.finish request.</p>

<p>If the resulting action is &quot;ask&quot;, the action will not be considered final. The drag-and-drop destination is expected to perform one last wl_data_offer.set_actions request, or wl_data_offer.destroy in order to cancel the operation.</p>
<p>Definition at line <b>2314</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, <b>surface_t</b>, double, double, <b>data_offer_t</b>)&gt; &amp; data_device_t::on_enter ()</h3>
<p>initiate drag-and-drop session</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the enter event
<br/>
<i>surface</i> client surface entered
<br/>
<i>x</i> surface-local x coordinate
<br/>
<i>y</i> surface-local y coordinate
<br/>
<i>id</i> source data_offer object</p>
<p>This event is sent when an active drag-and-drop pointer enters a surface owned by the client. The position of the pointer at enter time is provided by the x and y arguments, in surface-local coordinates.</p>
<p>Definition at line <b>2299</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; data_device_t::on_leave ()</h3>
<p>end drag-and-drop session This event is sent when the drag-and-drop pointer leaves the surface and the session ends. The client must destroy the wl_data_offer introduced at enter time at this point.</p>
<p>Definition at line <b>2304</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, double, double)&gt; &amp; data_device_t::on_motion ()</h3>
<p>drag-and-drop session motion</p>
<p><b>Parameters</b></p>
<p><i>time</i> timestamp with millisecond granularity
<br/>
<i>x</i> surface-local x coordinate
<br/>
<i>y</i> surface-local y coordinate</p>
<p>This event is sent when the drag-and-drop pointer moves within the currently focused surface. The new position of the pointer is provided by the x and y arguments, in surface-local coordinates.</p>
<p>Definition at line <b>2309</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>data_offer_t</b>)&gt; &amp; data_device_t::on_selection ()</h3>
<p>advertise new selection</p>
<p><b>Parameters</b></p>
<p><i>id</i> selection data_offer object</p>
<p>The selection event is sent out to notify the client of a new wl_data_offer for the selection for this device. The data_device.data_offer and the data_offer.offer events are sent out immediately before this event to introduce the data offer object. The selection event is sent to a client immediately before receiving keyboard focus and when a new selection is set while the client has keyboard focus. The data_offer is valid until a new data_offer or NULL is received or until the client loses keyboard focus. Switching surface with keyboard focus within the same client doesn't mean a new selection will be sent. The client must destroy the previous selection data_offer, if any, upon receiving this event.</p>
<p>Definition at line <b>2319</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void data_device_t::release ()</h3>
<p>destroy data device This request destroys the data device.</p>
<p>Definition at line <b>2283</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h3>void data_device_t::set_selection (<b>data_source_t</b> const &amp; source, uint32_t serial)</h3>
<p>copy data to the selection</p>
<p><b>Parameters</b></p>
<p><i>source</i> data source for the selection
<br/>
<i>serial</i> serial number of the event that triggered this request</p>
<p>This request asks the compositor to set the selection to the data from the source on behalf of the client.</p>

<p>To unset the selection, set the source to NULL.</p>
<p>Definition at line <b>2277</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void data_device_t::start_drag (<b>data_source_t</b> const &amp; source, <b>surface_t</b> const &amp; origin, <b>surface_t</b> const &amp; icon, uint32_t serial)</h3>
<p>start drag-and-drop operation</p>
<p><b>Parameters</b></p>
<p><i>source</i> data source for the eventual transfer
<br/>
<i>origin</i> surface where the drag originates
<br/>
<i>icon</i> drag-and-drop icon surface
<br/>
<i>serial</i> serial number of the implicit grab on the origin</p>
<p>This request asks the compositor to start a drag-and-drop operation on behalf of the client.</p>

<p>The source argument is the data source that provides the data for the eventual data transfer. If source is NULL, enter, leave and motion events are sent only to the client that initiated the drag and the client is expected to handle the data passing internally. If source is destroyed, the drag-and-drop session will be cancelled.</p>

<p>The origin surface is the surface where the drag originates and the client must have an active implicit grab that matches the serial.</p>

<p>The icon surface is an optional (can be NULL) surface that provides an icon to be moved around with the cursor. Initially, the top-left corner of the icon surface is placed at the cursor hotspot, but subsequent wl_surface.attach request can move the relative position. Attach requests must be confirmed with wl_surface.commit as usual. The icon surface is given the role of a drag-and-drop icon. If the icon surface already has another role, it raises a protocol error.</p>

<p>The current and pending input regions of the icon wl_surface are cleared, and wl_surface.set_input_region is ignored until the wl_surface is no longer used as the icon surface. When the use as an icon ends, the current and pending input regions become undefined, and the wl_surface is unmapped.</p>
<p>Definition at line <b>2271</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::data_device_t::release_since_version = 2 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>release</b> function.</p>
<p>Definition at line <b>1298</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::data_device_t::set_selection_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_selection</b> function.</p>
<p>Definition at line <b>1287</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::data_device_t::start_drag_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>start_drag</b> function.</p>
<p>Definition at line <b>1271</b> of file <b>wayland-client-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
