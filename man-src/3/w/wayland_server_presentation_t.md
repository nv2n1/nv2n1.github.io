---
title: "wayland_server_presentation_t(3)"
name: "wayland_server_presentation_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_presentation_t/"
description: "wayland::server::presentation_t – timed presentation related wl_surface requests"
---

<p>wayland::server::presentation_t – timed presentation related wl_surface requests</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-extra.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
unbind from the presentation interface std::function&lt; void(surface_t, presentation_feedback_t)&gt; &amp; on_feedback ()
request presentation feedback information void clock_id (uint32_t clk_id, bool post=true)
clock ID for timestamps void post_invalid_timestamp (std::string const &amp;msg)
Post error: invalid value in tv_nsec. void post_invalid_flag (std::string const &amp;msg)
Post error: invalid flag. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t clock_id_since_version = 1 Minimum protocol version required for the clock_id function.</p><h2>Detailed Description</h2>
<p>timed presentation related wl_surface requests</p>
<p>The main feature of this interface is accurate presentation timing feedback to ensure smooth video playback while maintaining audio/video synchronization. Some features use the concept of a presentation clock, which is defined in the presentation.clock_id event.</p>

<p>A content update for a wl_surface is submitted by a wl_surface.commit request. Request 'feedback' associates with the wl_surface.commit and provides feedback on the content update, particularly the final realized presentation time.</p>
<p>Definition at line <b>80</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void presentation_t::clock_id (uint32_t clk_id, bool post = true)</h3>
<p>clock ID for timestamps</p>
<p><b>Parameters</b></p>
<p><i>clk_id</i> platform clock identifier</p>
<p>This event tells the client in which clock domain the compositor interprets the timestamps used by the presentation extension. This clock is called the presentation clock.</p>

<p>The compositor sends this event when the client binds to the presentation interface. The presentation clock does not change during the lifetime of the client connection.</p>

<p>The clock identifier is platform dependent. On Linux/glibc, the identifier value is one of the clockid_t values accepted by clock_gettime(). clock_gettime() is defined by POSIX.1-2001.</p>

<p>Timestamps in this clock domain are expressed as tv_sec_hi, tv_sec_lo, tv_nsec triples, each component being an unsigned 32-bit value. Whole seconds are in tv_sec which is a 64-bit value combined from tv_sec_hi and tv_sec_lo, and the additional fractional part in tv_nsec as nanoseconds. Hence, for valid timestamps tv_nsec must be in [0, 999999999].</p>

<p>Note that clock_id applies only to the presentation clock, and implies nothing about e.g. the timestamps used in the Wayland core protocol input events.</p>

<p>Compositors should prefer a clock which does not jump and is not slewed e.g. by NTP. The absolute value of the clock is irrelevant. Precision of one millisecond or better is recommended. Clients must be able to query the current clock value directly, not by asking the compositor.</p>
<p>Definition at line <b>702</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; presentation_t::on_destroy ()</h3>
<p>unbind from the presentation interface Informs the server that the client will no longer be using this protocol object. Existing objects created by this object are not affected.</p>
<p>Definition at line <b>690</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(<b>surface_t</b>, <b>presentation_feedback_t</b>)&gt; &amp; presentation_t::on_feedback ()</h3>
<p>request presentation feedback information</p>
<p><b>Parameters</b></p>
<p><i>surface</i> target surface
<br/>
<i>callback</i> new feedback object</p>
<p>Request presentation feedback for the current content submission on the given surface. This creates a new presentation_feedback object, which will deliver the feedback information once. If multiple presentation_feedback objects are created for the same submission, they will all deliver the same information.</p>

<p>For details on what information is returned, see the presentation_feedback interface.</p>
<p>Definition at line <b>696</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void presentation_t::post_invalid_flag (std::string const &amp; msg)</h3>
<p>Post error: invalid flag.</p>
<p>Definition at line <b>712</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void presentation_t::post_invalid_timestamp (std::string const &amp; msg)</h3>
<p>Post error: invalid value in tv_nsec.</p>
<p>Definition at line <b>707</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::presentation_t::clock_id_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>clock_id</b> function.</p>
<p>Definition at line <b>170</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
