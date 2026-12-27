---
title: "sd_bus_request_name_async(3)"
name: "sd_bus_request_name_async"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_request_name_async/"
description: "sd_bus_request_name, sd_bus_request_name_async, sd_bus_release_name, sd_bus_release_name_async – Request or release a well-known service name on a bus"
---

<p>sd_bus_request_name, sd_bus_request_name_async, sd_bus_release_name, sd_bus_release_name_async – Request or release a well-known service name on a bus</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
typedef int (*sd_bus_message_handler_t)(sd_bus_message *m, void *userdata, sd_bus_error *ret_error);
int sd_bus_request_name(sd_bus *bus, const char *name, uint64_t flags);
int sd_bus_request_name_async(sd_bus *bus, sd_bus_slot **slot, const char *name, uint64_t flags, sd_bus_message_handler_t callback, void *userdata);
int sd_bus_release_name(sd_bus *bus, const char *name);
int sd_bus_release_name_async(sd_bus *bus, sd_bus_slot **slot, const char *name, sd_bus_message_handler_t callback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_request_name()</b> requests a well-known service name on a bus. It takes a bus connection, a valid bus name, and a flags parameter. The flags parameter is a combination of zero or more of the following flags:</p>
<p><b>SD_BUS_NAME_ALLOW_REPLACEMENT</b></p>
<p>After acquiring the name successfully, permit other peers to take over the name when they try to acquire it with the <b>SD_BUS_NAME_REPLACE_EXISTING</b> flag set. If <b>SD_BUS_NAME_ALLOW_REPLACEMENT</b> is not set on the original request, such a request by other peers will be denied.</p><p>Added in version 209.</p> <p><b>SD_BUS_NAME_REPLACE_EXISTING</b></p>
<p>Take over the name if it was already acquired by another peer, and that other peer has permitted takeover by setting <b>SD_BUS_NAME_ALLOW_REPLACEMENT</b> while acquiring it.</p><p>Added in version 209.</p> <p><b>SD_BUS_NAME_QUEUE</b></p>
<p>Queue the acquisition of the name when the name is already taken.</p><p>Added in version 209.</p> <p><b>sd_bus_request_name()</b> operates in a synchronous fashion: a message requesting the name is sent to the bus broker, and the call waits until the broker responds.</p>
<p><b>sd_bus_request_name_async()</b> is an asynchronous version of <b>sd_bus_request_name()</b>. Instead of waiting for the request to complete, the request message is enqueued. The specified <i>callback</i> will be called when the broker's response is received. If the parameter is specified as <b>NULL</b> a default implementation is used instead which will terminate the connection when the name cannot be acquired. The function returns a slot object in its <i>slot</i> parameter — if it is passed as non-<b>NULL</b> — which may be used as a reference to the name request operation. Use <b>sd_bus_slot_unref</b>(3) to destroy this reference. Note that destroying the reference will not unregister the name, but simply ensure the specified callback is no longer called.</p>
<p><b>sd_bus_release_name()</b> releases an acquired well-known name. It takes a bus connection and a valid bus name as parameters. This function operates synchronously, sending a release request message to the bus broker and waiting for it to reply.</p>
<p><b>sd_bus_release_name_async()</b> is an asynchronous version of <b>sd_bus_release_name()</b>. The specified <i>callback</i> function is called when the name has been released successfully. If specified as <b>NULL</b> a generic implementation is used that ignores the result of the operation. As above, the <i>slot</i> (if non-<b>NULL</b>) is set to an object that may be used to reference the operation.</p>
<p>These functions are supported only on bus connections, i.e. connections to a bus broker and not on direct connections.</p> <h2>RETURN VALUE</h2>
<p>On success, these calls return 0 or a positive integer. On failure, these calls return a negative errno-style error code.</p>
<p>If <b>SD_BUS_NAME_QUEUE</b> is specified, <b>sd_bus_request_name()</b> will return 0 when the name is already taken by another peer and the client has been added to the queue for the name. In that case, the caller can subscribe to &quot;NameOwnerChanged&quot; signals to be notified when the name is successfully acquired. <b>sd_bus_request_name()</b> returns &gt; 0 when the name has immediately been acquired successfully.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EALREADY</b></p>
<p>The caller already is the owner of the specified name.</p>
<p><b>-EEXIST</b></p>
<p>The name has already been acquired by a different peer, and SD_BUS_NAME_REPLACE_EXISTING was not specified or the other peer did not specify SD_BUS_NAME_ALLOW_REPLACEMENT while acquiring the name.</p>
<p><b>-ESRCH</b></p>
<p>It was attempted to release a name that is currently not registered on the bus.</p>
<p><b>-EADDRINUSE</b></p>
<p>It was attempted to release a name that is owned by a different peer on the bus.</p>
<p><b>-EINVAL</b></p>
<p>A specified parameter is invalid. This is also generated when the requested name is a special service name reserved by the D-Bus specification, or when the operation is requested on a connection that does not refer to a bus.</p>
<p><b>-ENOTCONN</b></p>
<p>The bus connection has been disconnected.</p>
<p><b>-ECHILD</b></p>
<p>The bus connection has been created in a different process than the current one.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_request_name()</b> and <b>sd_bus_release_name()</b> were added in version 209.</p>
<p><b>sd_bus_request_name_async()</b> and <b>sd_bus_release_name_async()</b> were added in version 237.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_new</b>(3), <b>sd_bus_slot_unref</b>(3)</p>
