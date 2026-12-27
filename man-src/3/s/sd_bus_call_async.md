---
title: "sd_bus_call_async(3)"
name: "sd_bus_call_async"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_call_async/"
description: "sd_bus_call, sd_bus_call_async – Invoke a D-Bus method call"
---

<p>sd_bus_call, sd_bus_call_async – Invoke a D-Bus method call</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
typedef int (*sd_bus_message_handler_t)(sd_bus_message *m, void *userdata, sd_bus_error *ret_error);
int sd_bus_call(sd_bus *bus, sd_bus_message *m, uint64_t usec, sd_bus_error *ret_error, sd_bus_message **reply);
int sd_bus_call_async(sd_bus *bus, sd_bus_slot **slot, sd_bus_message *m, sd_bus_message_handler_t callback, void *userdata, uint64_t usec);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_call()</b> takes a complete bus message object and calls the corresponding D-Bus method. On success, the response is stored in <i>reply</i>. <i>usec</i> indicates the timeout in microseconds. If <i>ret_error</i> is not <b>NULL</b> and <b>sd_bus_call()</b> fails (either because of an internal error or because it received a D-Bus error reply), <i>ret_error</i> is initialized to an instance of sd_bus_error describing the error.</p>
<p><b>sd_bus_call_async()</b> is like <b>sd_bus_call()</b> but works asynchronously. The <i>callback</i> indicates the function to call when the response arrives. The <i>userdata</i> pointer will be passed to the callback function, and may be chosen freely by the caller. If <i>slot</i> is not <b>NULL</b> and <b>sd_bus_call_async()</b> succeeds, <i>slot</i> is set to a slot object which can be used to cancel the method call at a later time using <b>sd_bus_slot_unref</b>(3). If <i>slot</i> is <b>NULL</b>, the lifetime of the method call is bound to the lifetime of the bus object itself, and it cannot be cancelled independently. See <b>sd_bus_slot_set_floating</b>(3) for details. <i>callback</i> is called when a reply arrives with the reply, <i>userdata</i> and an sd_bus_error output parameter as its arguments. Unlike <b>sd_bus_call()</b>, the sd_bus_error output parameter passed to the callback will be empty. To determine whether the method call succeeded, use <b>sd_bus_message_is_method_error</b>(3) on the reply message passed to the callback instead. If the callback returns zero and the sd_bus_error output parameter is still empty when the callback finishes, other handlers registered with functions such as <b>sd_bus_add_filter</b>(3) or <b>sd_bus_add_match</b>(3) are given a chance to process the message. If the callback returns a non-zero value or the sd_bus_error output parameter is not empty when the callback finishes, no further processing of the message is done. Generally, you want to return zero from the callback to give other registered handlers a chance to process the reply as well. (Note that the sd_bus_error parameter is an output parameter of the callback function, not an input parameter; it can be used to propagate errors from the callback handler, it will not receive any error that was received as method reply.)</p>
<p>The message <i>m</i> passed to the callback is only borrowed, that is, the callback should not call <b>sd_bus_message_unref</b>(3) on it. If the callback wants to hold on to the message beyond the lifetime of the callback, it needs to call <b>sd_bus_message_ref</b>(3) to create a new reference.</p>
<p>If <i>usec</i> is zero, the default D-Bus method call timeout is used. See <b>sd_bus_get_method_call_timeout</b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>When <b>sd_bus_call()</b> internally receives a D-Bus error reply, it will set <i>ret_error</i> if it is not <b>NULL</b>, and will return a negative value mapped from the error reply, see <b>sd_bus_error_get_errno</b>(3).</p>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The input parameter <i>m</i> is <b>NULL</b>.</p><p>The input parameter <i>m</i> is not a D-Bus method call. To create a new D-Bus method call, use <b>sd_bus_message_new_method_call</b>(3).</p>
<p>The input parameter <i>m</i> has the <b>BUS_MESSAGE_NO_REPLY_EXPECTED</b> flag set.</p>
<p>The input parameter <i>error</i> is non-<b>NULL</b> but was not set to <b>SD_BUS_ERROR_NULL</b>.</p> <p><b>-ECHILD</b></p>
<p>The bus connection was allocated in a parent process and is being reused in a child process after <b>fork()</b>.</p>
<p><b>-ENOTCONN</b></p>
<p>The input parameter <i>bus</i> is <b>NULL</b> or the bus is not connected.</p>
<p><b>-ECONNRESET</b></p>
<p>The bus connection was closed while waiting for the response.</p>
<p><b>-ETIMEDOUT</b></p>
<p>A response was not received within the given timeout.</p>
<p><b>-ELOOP</b></p>
<p>The message <i>m</i> is addressed to its own client.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_call()</b> and <b>sd_bus_call_async()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_call_method</b>(3), <b>sd_bus_call_method_async</b>(3), <b>sd_bus_message_new_method_call</b>(3), <b>sd_bus_message_append</b>(3), <b>sd_bus_error</b>(3)</p>
