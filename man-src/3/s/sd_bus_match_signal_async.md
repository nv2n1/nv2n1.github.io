---
title: "sd_bus_match_signal_async(3)"
name: "sd_bus_match_signal_async"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_match_signal_async/"
description: "sd_bus_add_match, sd_bus_add_match_async, sd_bus_match_signal, sd_bus_match_signal_async – Add a match rule for incoming message dispatching"
---

<p>sd_bus_add_match, sd_bus_add_match_async, sd_bus_match_signal, sd_bus_match_signal_async – Add a match rule for incoming message dispatching</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
typedef int (*sd_bus_message_handler_t)(sd_bus_message *m, void *userdata, sd_bus_error *ret_error);
int sd_bus_add_match(sd_bus *bus, sd_bus_slot **slot, const char *match, sd_bus_message_handler_t callback, void *userdata);
int sd_bus_add_match_async(sd_bus *bus, sd_bus_slot **slot, const char *match, sd_bus_message_handler_t callback, sd_bus_message_handler_t install_callback, void *userdata);
int sd_bus_match_signal(sd_bus *bus, sd_bus_slot **slot, const char *sender, const char *path, const char *interface, const char *member, sd_bus_message_handler_t callback, void *userdata);
int sd_bus_match_signal_async(sd_bus *bus, sd_bus_slot **slot, const char *sender, const char *path, const char *interface, const char *member, sd_bus_message_handler_t callback, sd_bus_message_handler_t install_callback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_add_match()</b> installs a match rule for messages received on the specified bus connection object <i>bus</i>. The syntax of the match rule expression passed in <i>match</i> is described in the <b>D-Bus Specification</b>[1]. The specified handler function <i>callback</i> is called for each incoming message matching the specified expression, the <i>userdata</i> parameter is passed as-is to the callback function. The match is installed synchronously when connected to a bus broker, i.e. the call sends a control message requested the match to be added to the broker and waits until the broker confirms the match has been installed successfully.</p>
<p><b>sd_bus_add_match_async()</b> operates very similarly to <b>sd_bus_add_match()</b>, however it installs the match asynchronously, in a non-blocking fashion: a request is sent to the broker, but the call does not wait for a response. The <i>install_callback</i> function is called when the response is later received, with the response message from the broker as parameter. If this function is specified as <b>NULL</b> a default implementation is used that terminates the bus connection should installing the match fail.</p>
<p><b>sd_bus_match_signal()</b> is very similar to <b>sd_bus_add_match()</b>, but only matches signals, and instead of a match expression accepts four parameters: <i>sender</i> (the service name of the sender), <i>path</i> (the object path of the emitting object), <i>interface</i> (the interface the signal belongs to), <i>member</i> (the signal name), from which the match string is internally generated. Optionally, these parameters may be specified as <b>NULL</b> in which case the relevant field of incoming signals is not tested.</p>
<p><b>sd_bus_match_signal_async()</b> combines the signal matching logic of <b>sd_bus_match_signal()</b> with the asynchronous behaviour of <b>sd_bus_add_match_async()</b>.</p>
<p>On success, and if non-<b>NULL</b>, the <i>slot</i> return parameter will be set to a slot object that may be used as a reference to the installed match, and may be utilized to remove it again at a later time with <b>sd_bus_slot_unref</b>(3). If specified as <b>NULL</b> the lifetime of the match is bound to the lifetime of the bus object itself, and the match is generally not removed independently. See <b>sd_bus_slot_set_floating</b>(3) for details.</p>
<p>The message <i>m</i> passed to the callback is only borrowed, that is, the callback should not call <b>sd_bus_message_unref</b>(3) on it. If the callback wants to hold on to the message beyond the lifetime of the callback, it needs to call <b>sd_bus_message_ref</b>(3) to create a new reference.</p>
<p>If an error occurs during the callback invocation, the callback should return a negative error number (optionally, a more precise error may be returned in <i>ret_error</i>, as well). If it wants other callbacks that match the same rule to be called, it should return 0. Otherwise, it should return a positive integer.</p>
<p>If the <i>bus</i> refers to a direct connection (i.e. not a bus connection, as set with <b>sd_bus_set_bus_client</b>(3)) the match is only installed on the client side, and the synchronous and asynchronous functions operate the same.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_add_match()</b> and the other calls return 0 or a positive integer. On failure, they return a negative errno-style error code.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_add_match()</b> and <b>sd_bus_message_handler_t()</b> were added in version 221.</p>
<p><b>sd_bus_add_match_async()</b>, <b>sd_bus_match_signal()</b>, and <b>sd_bus_match_signal_async()</b> were added in version 237.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_slot_unref</b>(3), <b>sd_bus_message_ref</b>(3), <b>sd_bus_set_bus_client</b>(3), <b>sd_bus_slot_set_floating</b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>D-Bus Specification</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html</p>
