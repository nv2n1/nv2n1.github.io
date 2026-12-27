---
title: "sd_bus_message_is_method_error(3)"
name: "sd_bus_message_is_method_error"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_is_method_error/"
description: "sd_bus_message_get_type, sd_bus_message_get_error, sd_bus_message_get_errno, sd_bus_message_get_creds, sd_bus_message_is_signal, sd_bus_message_is_method_call, sd_bus_message_is_method_error – Query bus message addressing/credentials metadata"
---

<p>sd_bus_message_get_type, sd_bus_message_get_error, sd_bus_message_get_errno, sd_bus_message_get_creds, sd_bus_message_is_signal, sd_bus_message_is_method_call, sd_bus_message_is_method_error – Query bus message addressing/credentials metadata</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_get_type(sd_bus_message *m, uint8_t *type);
sd_bus_error* sd_bus_message_get_error(sd_bus_message *m);
int sd_bus_message_get_errno(sd_bus_message *m);
sd_bus_creds* sd_bus_message_get_creds(sd_bus_message *m);
int sd_bus_message_is_signal(sd_bus_message *m, const char *interface, const char *member);
int sd_bus_message_is_method_call(sd_bus_message *m, const char *interface, const char *member);
int sd_bus_message_is_method_error(sd_bus_message *m, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_get_type()</b> returns the type of a message in the output parameter <i>type</i>, one of <b>SD_BUS_MESSAGE_METHOD_CALL</b>, <b>SD_BUS_MESSAGE_METHOD_RETURN</b>, <b>SD_BUS_MESSAGE_METHOD_ERROR</b>, <b>SD_BUS_MESSAGE_SIGNAL</b>. This type is either specified as a parameter when the message is created using <b>sd_bus_message_new</b>(3), or is set automatically when the message is created using <b>sd_bus_message_new_signal</b>(3), <b>sd_bus_message_new_method_call</b>(3), <b>sd_bus_message_new_method_error</b>(3) and similar functions.</p>
<p><b>sd_bus_message_get_error()</b> returns the error stored in the message <i>m</i>, if there is any. Otherwise, it returns <b>NULL</b>. <b>sd_bus_message_get_errno()</b> returns the error stored in the message <i>m</i> as a positive errno-style value, if there is any. Otherwise, it returns zero. Errors are mapped to errno values according to the default and any additional registered error mappings. See <b>sd-bus-errors</b>(3) and <b>sd_bus_error_add_map</b>(3).</p>
<p><b>sd_bus_message_get_creds()</b> returns the message credentials attached to the message <i>m</i>. If no credentials are attached to the message, it returns <b>NULL</b>. Ownership of the credentials instance is not transferred to the caller and hence should not be freed.</p>
<p><b>sd_bus_message_is_signal()</b> checks if message <i>m</i> is a signal message. If <i>interface</i> is non-null, it also checks if the message has the same interface set. If <i>member</i> is non-null, it also checks if the message has the same member set. Also see <b>sd_bus_message_new_signal</b>(3). It returns true when all checks pass.</p>
<p><b>sd_bus_message_is_method_call()</b> checks if message <i>m</i> is a method call message. If <i>interface</i> is non-null, it also checks if the message has the same interface set. If <i>member</i> is non-null, it also checks if the message has the same member set. Also see <b>sd_bus_message_new_method_call</b>(3). It returns true when all checks pass.</p>
<p><b>sd_bus_message_is_method_error()</b> checks if message <i>m</i> is an error reply message. If <i>name</i> is non-null, it also checks if the message has the same error identifier set. Also see <b>sd_bus_message_new_method_error</b>(3). It returns true when all checks pass.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions (except <b>sd_bus_message_get_error()</b> and <b>sd_bus_message_get_creds()</b>) return a non-negative integer. On failure, they return a negative errno-style error code. <b>sd_bus_message_get_errno()</b> always returns a non-negative integer, even on failure.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The message parameter <i>m</i> or an output parameter is <b>NULL</b>.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_message_get_type()</b>, <b>sd_bus_message_is_signal()</b>, <b>sd_bus_message_is_method_call()</b>, and <b>sd_bus_message_is_method_error()</b> were added in version 240.</p>
<p><b>sd_bus_message_get_error()</b>, <b>sd_bus_message_get_errno()</b>, and <b>sd_bus_message_get_creds()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_new</b>(3), <b>sd_bus_message_set_destination</b>(3), <b>sd-bus-errors</b>(3), <b>sd_bus_error_add_map</b>(3)</p>
