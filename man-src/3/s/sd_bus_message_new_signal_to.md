---
title: "sd_bus_message_new_signal_to(3)"
name: "sd_bus_message_new_signal_to"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_new_signal_to/"
description: "sd_bus_message_new_signal, sd_bus_message_new_signal_to – Create a signal message"
---

<p>sd_bus_message_new_signal, sd_bus_message_new_signal_to – Create a signal message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_new_signal(sd_bus *bus, sd_bus_message **m, const char *path, const char *interface, const char *member);
int sd_bus_message_new_signal_to(sd_bus *bus, sd_bus_message **m, const char *destination, const char *path, const char *interface, const char *member);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sd_bus_message_new_signal()</b> function creates a new bus message object that encapsulates a D-Bus signal, and returns it in the <i>m</i> output parameter. The signal will be sent to path <i>path</i>, on the interface <i>interface</i>, member <i>member</i>. When this message is sent, no reply is expected. See <b>sd_bus_message_new_method_call</b>(3) for a short description of the meaning of the <i>path</i>, <i>interface</i>, and <i>member</i> parameters.</p>
<p><b>sd_bus_message_new_signal_to()</b> is a shorthand for creating a new bus message to a specific destination. It's behavior is similar to calling <b>sd_bus_message_new_signal()</b> followed by calling <b>sd_bus_message_set_destination</b>(3).</p> <h2>RETURN VALUE</h2>
<p>This function returns 0 if the message object was successfully created, and a negative errno-style error code otherwise.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The output parameter <i>m</i> is <b>NULL</b>.</p><p>The <i>path</i> parameter is not a valid D-Bus path (&quot;/an/object/path&quot;), the <i>interface</i> parameter is not a valid D-Bus interface name (&quot;an.interface.name&quot;), or the <i>member</i> parameter is not a valid D-Bus member (&quot;Name&quot;).</p> <p><b>-ENOTCONN</b></p>
<p>The bus parameter <i>bus</i> is <b>NULL</b> or the bus is not connected.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Send a simple signal</b></p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
#include &lt;systemd/sd-bus.h&gt;
#define _cleanup_(f) __attribute__((cleanup(f)))
int send_unit_files_changed(sd_bus *bus) {
  _cleanup_(sd_bus_message_unrefp) sd_bus_message *message = NULL;
  int r;
  r = sd_bus_message_new_signal(bus, &amp;message,
                                &quot;/org/freedesktop/systemd1&quot;,
                                &quot;org.freedesktop.systemd1.Manager&quot;,
                                &quot;UnitFilesChanged&quot;);
  if (r &lt; 0)
    return r;
  return sd_bus_send(bus, message, NULL);
}</pre> <p>This function in systemd sources is used to emit the &quot;UnitFilesChanged&quot; signal when the unit files have been changed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_emit_signal</b>(3), <b>sd_bus_message_set_destination</b>(3)</p>
