---
title: "sd_bus_message_get_destination(3)"
name: "sd_bus_message_get_destination"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_get_destination/"
description: "sd_bus_message_set_destination, sd_bus_message_get_destination, sd_bus_message_get_path, sd_bus_message_get_interface, sd_bus_message_get_member, sd_bus_message_set_sender, sd_bus_message_get_sender – Set and query bus message addressing information"
---

<p>sd_bus_message_set_destination, sd_bus_message_get_destination, sd_bus_message_get_path, sd_bus_message_get_interface, sd_bus_message_get_member, sd_bus_message_set_sender, sd_bus_message_get_sender – Set and query bus message addressing information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_set_destination(sd_bus_message *message, const char *destination);
const char* sd_bus_message_get_destination(sd_bus_message *message);
const char* sd_bus_message_get_path(sd_bus_message *message);
const char* sd_bus_message_get_interface(sd_bus_message *message);
const char* sd_bus_message_get_member(sd_bus_message *message);
int sd_bus_message_set_sender(sd_bus_message *message, const char *sender);
const char* sd_bus_message_get_sender(sd_bus_message *message);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_set_destination()</b> sets the destination service name for the specified bus message object. The specified name must be a valid unique or well-known service name.</p>
<p><b>sd_bus_message_get_destination()</b>, <b>sd_bus_message_get_path()</b>, <b>sd_bus_message_get_interface()</b>, and <b>sd_bus_message_get_member()</b> return the destination, path, interface, and member fields from <i>message</i> header. The return value will be <b>NULL</b> if <i>message</i> is <b>NULL</b> or the message is of a type that does not use those fields or the message does not have them set. See <b>sd_bus_message_new_method_call</b>(3) and <b>sd_bus_message_set_destination</b>(3) for more discussion of those values.</p>
<p><b>sd_bus_message_set_sender()</b> sets the sender service name for the specified bus message object. The specified name must be a valid unique or well-known service name. This function is useful only for messages to send on direct connections as for connections to bus brokers the broker will fill in the destination field anyway, and the sender field set by original sender is ignored.</p>
<p><b>sd_bus_message_get_sender()</b> returns the sender field from <i>message</i>.</p>
<p>When a string is returned, it is a pointer to internal storage, and may not be modified or freed. It is only valid as long as the <i>message</i> remains referenced and this field has not been changed by a different call.</p> <h2>RETURN VALUE</h2>
<p>On success, these calls return 0 or a positive integer. On failure, these calls return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The <i>message</i> parameter or the output parameter are <b>NULL</b>.</p>
<p><b>-EPERM</b></p>
<p>For <b>sd_bus_message_set_destination()</b> and <b>sd_bus_message_set_sender()</b>, the message is already sealed.</p>
<p><b>-EEXIST</b></p>
<p>The message already has a destination or sender field set.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_message_set_destination()</b> and <b>sd_bus_message_set_sender()</b> were added in version 237.</p>
<p><b>sd_bus_message_get_destination()</b>, <b>sd_bus_message_get_path()</b>, <b>sd_bus_message_get_interface()</b>, <b>sd_bus_message_get_member()</b>, and <b>sd_bus_message_get_sender()</b> were added in version 240.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_new</b>(3), <b>sd_bus_set_sender</b>(3)</p>
