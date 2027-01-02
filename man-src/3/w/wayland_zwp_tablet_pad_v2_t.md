---
title: "wayland_zwp_tablet_pad_v2_t(3)"
name: "wayland_zwp_tablet_pad_v2_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zwp_tablet_pad_v2_t/"
description: "wayland::zwp_tablet_pad_v2_t – a set of buttons, rings and strips"
---

<p>wayland::zwp_tablet_pad_v2_t – a set of buttons, rings and strips</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void set_feedback (uint32_t button, std::string const &amp;description, uint32_t serial) set compositor feedback std::function&lt; void(zwp_tablet_pad_group_v2_t)&gt; &amp; on_group () group announced std::function&lt; void(std::string)&gt; &amp; on_path () path to the device std::function&lt; void(uint32_t)&gt; &amp; on_buttons () buttons announced std::function&lt; void()&gt; &amp; on_done () pad description event sequence complete std::function&lt; void(uint32_t, uint32_t, zwp_tablet_pad_v2_button_state)&gt; &amp; on_button () physical button state std::function&lt; void(uint32_t, zwp_tablet_v2_t, surface_t)&gt; &amp; on_enter () enter event std::function&lt; void(uint32_t, surface_t)&gt; &amp; on_leave () enter event std::function&lt; void()&gt; &amp; on_removed () pad removed event uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t set_feedback_since_version = 1 Minimum protocol version required for the set_feedback function.</p><h2>Detailed Description</h2>
<p>a set of buttons, rings and strips</p>
<p>A pad device is a set of buttons, rings and strips usually physically present on the tablet device itself. Some exceptions exist where the pad device is physically detached, e.g. the Wacom ExpressKey Remote.</p>

<p>Pad devices have no axes that control the cursor and are generally auxiliary devices to the tool devices used on the tablet surface.</p>

<p>A pad device has a number of static characteristics, e.g. the number of rings. These capabilities are sent in an event sequence after the wp_tablet_seat.pad_added event before any actual events from this pad. This initial event sequence is terminated by a wp_tablet_pad.done event.</p>

<p>All pad features (buttons, rings and strips) are logically divided into groups and all pads have at least one group. The available groups are notified through the wp_tablet_pad.group event; the compositor will emit one event per group before emitting wp_tablet_pad.done.</p>

<p>Groups may have multiple modes. Modes allow clients to map multiple actions to a single pad feature. Only one mode can be active per group, although different groups may have different active modes.</p>
<p>Definition at line <b>5415</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t, zwp_tablet_pad_v2_button_state)&gt; &amp; zwp_tablet_pad_v2_t::on_button ()</h3>
<p>physical button state</p>
<p><b>Parameters</b></p>
<p><i>time</i> the time of the event with millisecond granularity
<br/>
<i>button</i> the index of the button that changed state
<br/>
<i>state</i></p>
<p>Sent whenever the physical state of a button changes.</p>
<p>Definition at line <b>8033</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; zwp_tablet_pad_v2_t::on_buttons ()</h3>
<p>buttons announced</p>
<p><b>Parameters</b></p>
<p><i>buttons</i> the number of buttons</p>
<p>Sent on wp_tablet_pad initialization to announce the available buttons.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_pad.done event. This event is only sent when at least one button is available.</p>
<p>Definition at line <b>8023</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_tablet_pad_v2_t::on_done ()</h3>
<p>pad description event sequence complete This event signals the end of the initial burst of descriptive events. A client may consider the static description of the pad to be complete and finalize initialization of the pad.</p>
<p>Definition at line <b>8028</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, <b>zwp_tablet_v2_t</b>, <b>surface_t</b>)&gt; &amp; zwp_tablet_pad_v2_t::on_enter ()</h3>
<p>enter event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the enter event
<br/>
<i>tablet</i> the tablet the pad is attached to
<br/>
<i>surface</i> surface the pad is focused on</p>
<p>Notification that this pad is focused on the specified surface.</p>
<p>Definition at line <b>8038</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_tablet_pad_group_v2_t</b>)&gt; &amp; zwp_tablet_pad_v2_t::on_group ()</h3>
<p>group announced</p>
<p><b>Parameters</b></p>
<p><i>pad_group</i></p>
<p>Sent on wp_tablet_pad initialization to announce available groups. One event is sent for each pad group available.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_pad.done event. At least one group will be announced.</p>
<p>Definition at line <b>8013</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, <b>surface_t</b>)&gt; &amp; zwp_tablet_pad_v2_t::on_leave ()</h3>
<p>enter event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the leave event
<br/>
<i>surface</i> surface the pad is no longer focused on</p>
<p>Notification that this pad is no longer focused on the specified surface.</p>
<p>Definition at line <b>8043</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; zwp_tablet_pad_v2_t::on_path ()</h3>
<p>path to the device</p>
<p><b>Parameters</b></p>
<p><i>path</i> path to local device</p>
<p>A system-specific device path that indicates which device is behind this wp_tablet_pad. This information may be used to gather additional information about the device, e.g. through libwacom.</p>

<p>The format of the path is unspecified, it may be a device node, a sysfs path, or some other identifier. It is up to the client to identify the string provided.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_pad.done event.</p>
<p>Definition at line <b>8018</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_tablet_pad_v2_t::on_removed ()</h3>
<p>pad removed event Sent when the pad has been removed from the system. When a tablet is removed its pad(s) will be removed too.</p>

<p>When this event is received, the client must destroy all rings, strips and groups that were offered by this pad, and issue wp_tablet_pad.destroy the pad itself.</p>
<p>Definition at line <b>8048</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void zwp_tablet_pad_v2_t::set_feedback (uint32_t button, std::string const &amp; description, uint32_t serial)</h3>
<p>set compositor feedback</p>
<p><b>Parameters</b></p>
<p><i>button</i> button index
<br/>
<i>description</i> button description
<br/>
<i>serial</i> serial of the mode switch event</p>
<p>Requests the compositor to use the provided feedback string associated with this button. This request should be issued immediately after a wp_tablet_pad_group.mode_switch event from the corresponding group is received, or whenever a button is mapped to a different action. See wp_tablet_pad_group.mode_switch for more details.</p>

<p>Clients are encouraged to provide context-aware descriptions for the actions associated with each button, and compositors may use this information to offer visual feedback on the button layout (e.g. on-screen displays).</p>

<p>Button indices start at 0. Setting the feedback string on a button that is reserved by the compositor (i.e. not belonging to any wp_tablet_pad_group) does not generate an error but the compositor is free to ignore the request.</p>

<p>The provided string 'description' is a UTF-8 encoded string to be associated with this ring, and is considered user-visible; general internationalization rules apply.</p>

<p>The serial argument will be that of the last wp_tablet_pad_group.mode_switch event received for the group of this button. Requests providing other serials than the most recent one will be ignored.</p>
<p>Definition at line <b>8007</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::zwp_tablet_pad_v2_t::set_feedback_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_feedback</b> function.</p>
<p>Definition at line <b>5480</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
