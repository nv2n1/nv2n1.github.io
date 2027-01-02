---
title: "wayland_server_zwp_tablet_pad_v2_t(3)"
name: "wayland_server_zwp_tablet_pad_v2_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_tablet_pad_v2_t/"
description: "wayland::server::zwp_tablet_pad_v2_t – a set of buttons, rings and strips"
---

<p>wayland::server::zwp_tablet_pad_v2_t – a set of buttons, rings and strips</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(uint32_t, std::string, uint32_t)&gt; &amp; on_set_feedback ()
set compositor feedback std::function&lt; void()&gt; &amp; on_destroy ()
destroy the pad object void group (bool post=true)
group announced void path (std::string const &amp;path, bool post=true)
path to the device void buttons (uint32_t buttons, bool post=true)
buttons announced void done (bool post=true)
pad description event sequence complete void button (uint32_t time, uint32_t button, zwp_tablet_pad_v2_button_state const &amp;state, bool post=true)
physical button state void enter (uint32_t serial, zwp_tablet_v2_t const &amp;tablet, surface_t const &amp;surface, bool post=true)
enter event void leave (uint32_t serial, surface_t const &amp;surface, bool post=true)
enter event void removed (bool post=true)
pad removed event bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t group_since_version = 1 Minimum protocol version required for the group function. static constexpr std::uint32_t path_since_version = 1 Minimum protocol version required for the path function. static constexpr std::uint32_t buttons_since_version = 1 Minimum protocol version required for the buttons function. static constexpr std::uint32_t done_since_version = 1 Minimum protocol version required for the done function. static constexpr std::uint32_t button_since_version = 1 Minimum protocol version required for the button function. static constexpr std::uint32_t enter_since_version = 1 Minimum protocol version required for the enter function. static constexpr std::uint32_t leave_since_version = 1 Minimum protocol version required for the leave function. static constexpr std::uint32_t removed_since_version = 1 Minimum protocol version required for the removed function.</p><h2>Detailed Description</h2>
<p>a set of buttons, rings and strips</p>
<p>A pad device is a set of buttons, rings and strips usually physically present on the tablet device itself. Some exceptions exist where the pad device is physically detached, e.g. the Wacom ExpressKey Remote.</p>

<p>Pad devices have no axes that control the cursor and are generally auxiliary devices to the tool devices used on the tablet surface.</p>

<p>A pad device has a number of static characteristics, e.g. the number of rings. These capabilities are sent in an event sequence after the wp_tablet_seat.pad_added event before any actual events from this pad. This initial event sequence is terminated by a wp_tablet_pad.done event.</p>

<p>All pad features (buttons, rings and strips) are logically divided into groups and all pads have at least one group. The available groups are notified through the wp_tablet_pad.group event; the compositor will emit one event per group before emitting wp_tablet_pad.done.</p>

<p>Groups may have multiple modes. Modes allow clients to map multiple actions to a single pad feature. Only one mode can be active per group, although different groups may have different active modes.</p>
<p>Definition at line <b>6189</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_tablet_pad_v2_t::button (uint32_t time, uint32_t button, zwp_tablet_pad_v2_button_state const &amp; state, bool post = true)</h3>
<p>physical button state</p>
<p><b>Parameters</b></p>
<p><i>time</i> the time of the event with millisecond granularity
<br/>
<i>button</i> the index of the button that changed state
<br/>
<i>state</i></p>
<p>Sent whenever the physical state of a button changes.</p>
<p>Definition at line <b>6932</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_tablet_pad_v2_t::buttons (uint32_t buttons, bool post = true)</h3>
<p>buttons announced</p>
<p><b>Parameters</b></p>
<p><i>buttons</i> the number of buttons</p>
<p>Sent on wp_tablet_pad initialization to announce the available buttons.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_pad.done event. This event is only sent when at least one button is available.</p>
<p>Definition at line <b>6922</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_tablet_pad_v2_t::done (bool post = true)</h3>
<p>pad description event sequence complete This event signals the end of the initial burst of descriptive events. A client may consider the static description of the pad to be complete and finalize initialization of the pad.</p>
<p>Definition at line <b>6927</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_tablet_pad_v2_t::enter (uint32_t serial, <b>zwp_tablet_v2_t</b> const &amp; tablet, <b>surface_t</b> const &amp; surface, bool post = true)</h3>
<p>enter event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the enter event
<br/>
<i>tablet</i> the tablet the pad is attached to
<br/>
<i>surface</i> surface the pad is focused on</p>
<p>Notification that this pad is focused on the specified surface.</p>
<p>Definition at line <b>6937</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void zwp_tablet_pad_v2_t::group (bool post = true)</h3>
<p>group announced Sent on wp_tablet_pad initialization to announce available groups. One event is sent for each pad group available.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_pad.done event. At least one group will be announced.</p>
<p>Definition at line <b>6912</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_tablet_pad_v2_t::leave (uint32_t serial, <b>surface_t</b> const &amp; surface, bool post = true)</h3>
<p>enter event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the leave event
<br/>
<i>surface</i> surface the pad is no longer focused on</p>
<p>Notification that this pad is no longer focused on the specified surface.</p>
<p>Definition at line <b>6942</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_tablet_pad_v2_t::on_destroy ()</h3>
<p>destroy the pad object Destroy the wp_tablet_pad object. Objects created from this object are unaffected and should be destroyed separately.</p>
<p>Definition at line <b>6906</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, std::string, uint32_t)&gt; &amp; zwp_tablet_pad_v2_t::on_set_feedback ()</h3>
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
<p>Definition at line <b>6900</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_tablet_pad_v2_t::path (std::string const &amp; path, bool post = true)</h3>
<p>path to the device</p>
<p><b>Parameters</b></p>
<p><i>path</i> path to local device</p>
<p>A system-specific device path that indicates which device is behind this wp_tablet_pad. This information may be used to gather additional information about the device, e.g. through libwacom.</p>

<p>The format of the path is unspecified, it may be a device node, a sysfs path, or some other identifier. It is up to the client to identify the string provided.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_pad.done event.</p>
<p>Definition at line <b>6917</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void zwp_tablet_pad_v2_t::removed (bool post = true)</h3>
<p>pad removed event Sent when the pad has been removed from the system. When a tablet is removed its pad(s) will be removed too.</p>

<p>When this event is received, the client must destroy all rings, strips and groups that were offered by this pad, and issue wp_tablet_pad.destroy the pad itself.</p>
<p>Definition at line <b>6947</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_tablet_pad_v2_t::button_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>button</b> function.</p>
<p>Definition at line <b>6335</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_pad_v2_t::buttons_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>buttons</b> function.</p>
<p>Definition at line <b>6308</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_pad_v2_t::done_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>done</b> function.</p>
<p>Definition at line <b>6321</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_pad_v2_t::enter_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>enter</b> function.</p>
<p>Definition at line <b>6349</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_pad_v2_t::group_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>group</b> function.</p>
<p>Definition at line <b>6270</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_pad_v2_t::leave_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>leave</b> function.</p>
<p>Definition at line <b>6363</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_pad_v2_t::path_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>path</b> function.</p>
<p>Definition at line <b>6291</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_pad_v2_t::removed_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>removed</b> function.</p>
<p>Definition at line <b>6379</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
