---
title: "wayland_server_data_device_t(3)"
name: "wayland_server_data_device_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_data_device_t/"
description: "wayland::server::data_device_t – data transfer device"
---

<p>wayland::server::data_device_t – data transfer device</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(data_source_t, surface_t, surface_t, uint32_t)&gt; &amp; on_start_drag ()
start drag-and-drop operation std::function&lt; void(data_source_t, uint32_t)&gt; &amp; on_set_selection ()
copy data to the selection std::function&lt; void()&gt; &amp; on_release ()
destroy data device void data_offer (bool post=true)
introduce a new wl_data_offer void enter (uint32_t serial, surface_t const &amp;surface, double x, double y, data_offer_t const &amp;id, bool post=true)
initiate drag-and-drop session void leave (bool post=true)
end drag-and-drop session void motion (uint32_t time, double x, double y, bool post=true)
drag-and-drop session motion void drop (bool post=true)
end drag-and-drop session successfully void selection (data_offer_t const &amp;id, bool post=true)
advertise new selection void post_role (std::string const &amp;msg)
Post error: given wl_surface has another role. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t data_offer_since_version = 1 Minimum protocol version required for the data_offer function. static constexpr std::uint32_t enter_since_version = 1 Minimum protocol version required for the enter function. static constexpr std::uint32_t leave_since_version = 1 Minimum protocol version required for the leave function. static constexpr std::uint32_t motion_since_version = 1 Minimum protocol version required for the motion function. static constexpr std::uint32_t drop_since_version = 1 Minimum protocol version required for the drop function. static constexpr std::uint32_t selection_since_version = 1 Minimum protocol version required for the selection function.</p><h2>Detailed Description</h2>
<p>data transfer device</p>
<p>There is one wl_data_device per seat which can be obtained from the global wl_data_device_manager singleton.</p>

<p>A wl_data_device provides access to inter-client data transfer mechanisms such as copy-and-paste and drag-and-drop.</p>
<p>Definition at line <b>1334</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void data_device_t::data_offer (bool post = true)</h3>
<p>introduce a new wl_data_offer</p>
<p><b>Returns</b></p>
<p>the new data_offer object</p>
<p>The data_offer event introduces a new wl_data_offer object, which will subsequently be used in either the data_device.enter event (for drag-and-drop) or the data_device.selection event (for selections). Immediately following the data_device.data_offer event, the new data_offer object will send out data_offer.offer events to describe the mime types it offers.</p>
<p>Definition at line <b>2096</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void data_device_t::drop (bool post = true)</h3>
<p>end drag-and-drop session successfully The event is sent when a drag-and-drop operation is ended because the implicit grab is removed.</p>

<p>The drag-and-drop destination is expected to honor the last action received through wl_data_offer.action, if the resulting action is &quot;copy&quot; or &quot;move&quot;, the destination can still perform wl_data_offer.receive requests, and is expected to end all transfers with a wl_data_offer.finish request.</p>

<p>If the resulting action is &quot;ask&quot;, the action will not be considered final. The drag-and-drop destination is expected to perform one last wl_data_offer.set_actions request, or wl_data_offer.destroy in order to cancel the operation.</p>
<p>Definition at line <b>2116</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void data_device_t::enter (uint32_t serial, <b>surface_t</b> const &amp; surface, double x, double y, <b>data_offer_t</b> const &amp; id, bool post = true)</h3>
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
<p>Definition at line <b>2101</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void data_device_t::leave (bool post = true)</h3>
<p>end drag-and-drop session This event is sent when the drag-and-drop pointer leaves the surface and the session ends. The client must destroy the wl_data_offer introduced at enter time at this point.</p>
<p>Definition at line <b>2106</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void data_device_t::motion (uint32_t time, double x, double y, bool post = true)</h3>
<p>drag-and-drop session motion</p>
<p><b>Parameters</b></p>
<p><i>time</i> timestamp with millisecond granularity
<br/>
<i>x</i> surface-local x coordinate
<br/>
<i>y</i> surface-local y coordinate</p>
<p>This event is sent when the drag-and-drop pointer moves within the currently focused surface. The new position of the pointer is provided by the x and y arguments, in surface-local coordinates.</p>
<p>Definition at line <b>2111</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; data_device_t::on_release ()</h3>
<p>destroy data device This request destroys the data device.</p>
<p>Definition at line <b>2090</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>data_source_t</b>, uint32_t)&gt; &amp; data_device_t::on_set_selection ()</h3>
<p>copy data to the selection</p>
<p><b>Parameters</b></p>
<p><i>source</i> data source for the selection
<br/>
<i>serial</i> serial number of the event that triggered this request</p>
<p>This request asks the compositor to set the selection to the data from the source on behalf of the client.</p>

<p>To unset the selection, set the source to NULL.</p>
<p>Definition at line <b>2084</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>data_source_t</b>, <b>surface_t</b>, <b>surface_t</b>, uint32_t)&gt; &amp; data_device_t::on_start_drag ()</h3>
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
<p>Definition at line <b>2078</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void data_device_t::post_role (std::string const &amp; msg)</h3>
<p>Post error: given wl_surface has another role.</p>
<p>Definition at line <b>2126</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void data_device_t::selection (<b>data_offer_t</b> const &amp; id, bool post = true)</h3>
<p>advertise new selection</p>
<p><b>Parameters</b></p>
<p><i>id</i> selection data_offer object</p>
<p>The selection event is sent out to notify the client of a new wl_data_offer for the selection for this device. The data_device.data_offer and the data_offer.offer events are sent out immediately before this event to introduce the data offer object. The selection event is sent to a client immediately before receiving keyboard focus and when a new selection is set while the client has keyboard focus. The data_offer is valid until a new data_offer or NULL is received or until the client loses keyboard focus. Switching surface with keyboard focus within the same client doesn't mean a new selection will be sent. The client must destroy the previous selection data_offer, if any, upon receiving this event.</p>
<p>Definition at line <b>2121</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::data_device_t::data_offer_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>data_offer</b> function.</p>
<p>Definition at line <b>1435</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::data_device_t::drop_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>drop</b> function.</p>
<p>Definition at line <b>1507</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::data_device_t::enter_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>enter</b> function.</p>
<p>Definition at line <b>1454</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::data_device_t::leave_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>leave</b> function.</p>
<p>Definition at line <b>1467</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::data_device_t::motion_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>motion</b> function.</p>
<p>Definition at line <b>1484</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::data_device_t::selection_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>selection</b> function.</p>
<p>Definition at line <b>1530</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
