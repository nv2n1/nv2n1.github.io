---
title: "wayland_server_presentation_feedback_t(3)"
name: "wayland_server_presentation_feedback_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_presentation_feedback_t/"
description: "wayland::server::presentation_feedback_t – presentation time feedback event"
---

<p>wayland::server::presentation_feedback_t – presentation time feedback event</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-extra.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>void sync_output (output_t const &amp;output, bool post=true)
presentation synchronized to this output void presented (uint32_t tv_sec_hi, uint32_t tv_sec_lo, uint32_t tv_nsec, uint32_t refresh, uint32_t seq_hi, uint32_t seq_lo, presentation_feedback_kind const &amp;flags, bool post=true)
the content update was displayed void discarded (bool post=true)
the content update was not displayed bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t sync_output_since_version = 1 Minimum protocol version required for the sync_output function. static constexpr std::uint32_t presented_since_version = 1 Minimum protocol version required for the presented function. static constexpr std::uint32_t discarded_since_version = 1 Minimum protocol version required for the discarded function.</p><h2>Detailed Description</h2>
<p>presentation time feedback event</p>
<p>A presentation_feedback object returns an indication that a wl_surface content update has become visible to the user. One object corresponds to one content update submission (wl_surface.commit). There are two possible outcomes: the content update is presented to the user, and a presentation timestamp delivered; or, the user did not see the content update because it was superseded or its surface destroyed, and the content update is discarded.</p>

<p>Once a presentation_feedback object has delivered a 'presented' or 'discarded' event it is automatically destroyed.</p>
<p>Definition at line <b>214</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void presentation_feedback_t::discarded (bool post = true)</h3>
<p>the content update was not displayed The content update was never displayed to the user.</p>
<p>Definition at line <b>762</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void presentation_feedback_t::presented (uint32_t tv_sec_hi, uint32_t tv_sec_lo, uint32_t tv_nsec, uint32_t refresh, uint32_t seq_hi, uint32_t seq_lo, <b>presentation_feedback_kind</b> const &amp; flags, bool post = true)</h3>
<p>the content update was displayed</p>
<p><b>Parameters</b></p>
<p><i>tv_sec_hi</i> high 32 bits of the seconds part of the presentation timestamp
<br/>
<i>tv_sec_lo</i> low 32 bits of the seconds part of the presentation timestamp
<br/>
<i>tv_nsec</i> nanoseconds part of the presentation timestamp
<br/>
<i>refresh</i> nanoseconds till next refresh
<br/>
<i>seq_hi</i> high 32 bits of refresh counter
<br/>
<i>seq_lo</i> low 32 bits of refresh counter
<br/>
<i>flags</i> combination of 'kind' values</p>
<p>The associated content update was displayed to the user at the indicated time (tv_sec_hi/lo, tv_nsec). For the interpretation of the timestamp, see presentation.clock_id event.</p>

<p>The timestamp corresponds to the time when the content update turned into light the first time on the surface's main output. Compositors may approximate this from the framebuffer flip completion events from the system, and the latency of the physical display path if known.</p>

<p>This event is preceded by all related sync_output events telling which output's refresh cycle the feedback corresponds to, i.e. the main output for the surface. Compositors are recommended to choose the output containing the largest part of the wl_surface, or keeping the output they previously chose. Having a stable presentation output association helps clients predict future output refreshes (vblank).</p>

<p>The 'refresh' argument gives the compositor's prediction of how many nanoseconds after tv_sec, tv_nsec the very next output refresh may occur. This is to further aid clients in predicting future refreshes, i.e., estimating the timestamps targeting the next few vblanks. If such prediction cannot usefully be done, the argument is zero.</p>

<p>If the output does not have a constant refresh rate, explicit video mode switches excluded, then the refresh argument must be zero.</p>

<p>The 64-bit value combined from seq_hi and seq_lo is the value of the output's vertical retrace counter when the content update was first scanned out to the display. This value must be compatible with the definition of MSC in GLX_OML_sync_control specification. Note, that if the display path has a non-zero latency, the time instant specified by this counter may differ from the timestamp's.</p>

<p>If the output does not have a concept of vertical retrace or a refresh cycle, or the output device is self-refreshing without a way to query the refresh count, then the arguments seq_hi and seq_lo must be zero.</p>
<p>Definition at line <b>757</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void presentation_feedback_t::sync_output (<b>output_t</b> const &amp; output, bool post = true)</h3>
<p>presentation synchronized to this output</p>
<p><b>Parameters</b></p>
<p><i>output</i> presentation output</p>
<p>As presentation can be synchronized to only one output at a time, this event tells which output it was. This event is only sent prior to the presented event.</p>

<p>As clients may bind to the same global wl_output multiple times, this event is sent for each bound instance that matches the synchronized output. If a client has not bound to the right wl_output global at all, this event is not sent.</p>
<p>Definition at line <b>752</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::presentation_feedback_t::discarded_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>discarded</b> function.</p>
<p>Definition at line <b>325</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::server::presentation_feedback_t::presented_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>presented</b> function.</p>
<p>Definition at line <b>314</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::server::presentation_feedback_t::sync_output_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>sync_output</b> function.</p>
<p>Definition at line <b>256</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
