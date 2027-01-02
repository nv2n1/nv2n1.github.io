---
title: "wayland_read_intent(3)"
name: "wayland_read_intent"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_read_intent/"
description: "wayland::read_intent – Represents an intention to read from the display file descriptor."
---

<p>wayland::read_intent – Represents an intention to read from the display file descriptor.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client.hpp&gt;</code></pre><h3>Public Member Functions</h3><p>bool is_finalized () const Check whether this intent was already finalized with cancel or read. void cancel () Cancel read intent. void read () Read events from display file descriptor.</p><h2>Detailed Description</h2>
<p>Represents an intention to read from the display file descriptor.</p>
<p>When not using the convenience method <b>display_t::dispatch</b> that takes care of this automatically, threads that want to read events from a Wayland display file descriptor must announce their intention to do so beforehand - in the C API, this is done using wl_display_prepare_read. This intention must then be resolved either by actually invoking a read from the file descriptor or cancelling.</p>

<p>This RAII class makes sure that when it goes out of scope, the intent is cancelled automatically if it was not finalized by manually cancelling or reading before. Otherwise, it would be easy to forget resolving the intent e.g. when handling errors, potentially leading to a deadlock.</p>

<p>Read intents can only be created by a <b>display_t</b> with <b>display_t::obtain_read_intent</b> and <b>display_t::obtain_queue_read_intent</b>.</p>

<p>Undefined behavior occurs when the associated <b>display_t</b> or <b>event_queue_t</b> is destroyed when a <b>read_intent</b> has not been finalized yet.</p>
<p>Definition at line <b>372</b> of file <b>wayland-client.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void wayland::read_intent::cancel ()</h3>
<p>Cancel read intent. An exception is thrown when the read intent was already finalized.</p> <h3>bool wayland::read_intent::is_finalized () const</h3>
<p>Check whether this intent was already finalized with <b>cancel</b> or <b>read</b>.</p> <h3>void wayland::read_intent::read ()</h3>
<p>Read events from display file descriptor. This will read events from the file descriptor for the display. This function does not dispatch events, it only reads and queues events into their corresponding event queues. If no data is avilable on the file descriptor, <b>read()</b> returns immediately. To dispatch events that may have been queued, call <b>display_t::dispatch_pending</b> or <b>display_t::dispatch_queue_pending</b>.</p>

<p>An exception is thrown when the read intent was already finalized. Each read intent can only be used for reading once. A new one must be obtained for any further read requests.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
