---
title: "wl_signal(3)"
name: "wl_signal"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_signal/"
description: "wl_signal – A source of a type of observable event."
---

<p>wl_signal – A source of a type of observable event.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-core.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>void wl_signal_emit_mutable (struct wl_signal *signal, void *data)</code></pre><h3>Static Public Member Functions</h3><pre><code>static void wl_signal_init (struct wl_signal *signal)
static void wl_signal_add (struct wl_signal *signal, struct wl_listener *listener)
static struct wl_listener * wl_signal_get (struct wl_signal *signal, wl_notify_func_t notify)
static void wl_signal_emit (struct wl_signal *signal, void *data)</code></pre><h3>Data Fields</h3><p>struct wl_list listener_list</p><h2>Detailed Description</h2>
<p>A source of a type of observable event.</p>
<p>Signals are recognized points where significant events can be observed. Compositors as well as the server can provide signals. Observers are <b>wl_listener</b>'s that are added through <b>wl_signal_add</b>. Signals are emitted using <b>wl_signal_emit</b>, which will invoke all listeners until that listener is removed by wl_list_remove() (or whenever the signal is destroyed).</p>

<p><b>See also</b></p>
<p><b>wl_listener</b> for more information on using <b>wl_signal</b></p> <h2>Member Function Documentation</h2> <h3>void wl_signal_add (struct <b>wl_signal</b> * signal, struct <b>wl_listener</b> * listener) [inline], [static]</h3>
<p>Add the specified listener to this signal.</p>

<p><b>Parameters</b></p>
<p><i>signal</i> The signal that will emit events to the listener
<br/>
<i>listener</i> The listener to add</p> <h3>void wl_signal_emit (struct <b>wl_signal</b> * signal, void * data) [inline], [static]</h3>
<p>Emits this signal, notifying all registered listeners.</p>

<p><b>Parameters</b></p>
<p><i>signal</i> The signal object that will emit the signal
<br/>
<i>data</i> The data that will be emitted with the signal</p> <h3>void wl_signal_emit_mutable (struct <b>wl_signal</b> * signal, void * data)</h3>
<p>Emits this signal, notifying all registered listeners.</p>

<p>A safer version of <b>wl_signal_emit()</b> which can gracefully handle additions and deletions of any signal listener from within listener notification callbacks.</p>

<p>Listeners deleted during a signal emission and which have not already been notified at the time of deletion are not notified by that emission.</p>

<p>Listeners added (or readded) during signal emission are ignored by that emission.</p>

<p>Note that repurposing a listener without explicitly removing it and readding it is not supported and can lead to unexpected behavior.</p>

<p><b>Parameters</b></p>
<p><i>signal</i> The signal object that will emit the signal
<br/>
<i>data</i> The data that will be emitted with the signal</p>
<p><b>Since</b></p>
<p>1.20.90</p> <h3>struct <b>wl_listener</b> * wl_signal_get (struct <b>wl_signal</b> * signal, <b>wl_notify_func_t</b> notify) [inline], [static]</h3>
<p>Gets the listener struct for the specified callback.</p>

<p><b>Parameters</b></p>
<p><i>signal</i> The signal that contains the specified listener
<br/>
<i>notify</i> The listener that is the target of this search</p>
<p><b>Returns</b></p>
<p>the list item that corresponds to the specified listener, or NULL if none was found</p> <h3>void wl_signal_init (struct <b>wl_signal</b> * signal) [inline], [static]</h3>
<p>Initialize a new <b>wl_signal</b> for use.</p>

<p><b>Parameters</b></p>
<p><i>signal</i> The signal that will be initialized</p> <h2>Field Documentation</h2> <h3>struct <b>wl_list</b> wl_signal::listener_list</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
