---
title: "sd_bus_message_new_method_return(3)"
name: "sd_bus_message_new_method_return"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_new_method_return/"
description: "sd_bus_message_new_method_call, sd_bus_message_new_method_return – Create a method call message"
---

<p>sd_bus_message_new_method_call, sd_bus_message_new_method_return – Create a method call message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_new_method_call(sd_bus *bus, sd_bus_message **m, const char *destination, const char *path, const char *interface, const char *member);
int sd_bus_message_new_method_return(sd_bus_message *call, sd_bus_message **m);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sd_bus_message_new_method_call()</b> function creates a new bus message object that encapsulates a D-Bus method call, and returns it in the <i>m</i> output parameter. The call will be made on the destination <i>destination</i>, path <i>path</i>, on the interface <i>interface</i>, member <i>member</i>.</p>
<p>Briefly, the <i>destination</i> is a dot-separated name that identifies a service connected to the bus. The <i>path</i> is a slash-separated identifier of an object within the destination that resembles a file system path. The meaning of this path is defined by the destination. The <i>interface</i> is a dot-separated name that resembles a Java interface name that identifies a group of methods and signals supported by the object identified by path. Methods and signals are collectively called <i>members</i> and are identified by a simple name composed of ASCII letters, numbers, and underscores. See the <b>D-Bus Tutorial</b>[1] for an in-depth explanation.</p>
<p>The <i>destination</i> parameter may be <b>NULL</b>. The <i>interface</i> parameter may be <b>NULL</b>, if the destination has only a single member with the given name and there is no ambiguity if the interface name is omitted.</p>
<p>Note that this is a low level interface. See <b>sd_bus_call_method</b>(3) for a more convenient way of calling D-Bus methods.</p>
<p>The <b>sd_bus_message_new_method_return()</b> function creates a new bus message object that is a reply to the method call <i>call</i> and returns it in the <i>m</i> output parameter. The <i>call</i> parameter must be a method call message. The sender of <i>call</i> is used as the destination.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The output parameter <i>m</i> is <b>NULL</b>.</p><p>The <i>destination</i> parameter is non-null and is not a valid D-Bus service name (&quot;org.somewhere.Something&quot;), the <i>path</i> parameter is not a valid D-Bus path (&quot;/an/object/path&quot;), the <i>interface</i> parameter is non-null and is not a valid D-Bus interface name (&quot;an.interface.name&quot;), or the <i>member</i> parameter is not a valid D-Bus member (&quot;Name&quot;).</p>
<p>The <i>call</i> parameter is not a method call object.</p> <p><b>-ENOTCONN</b></p>
<p>The bus parameter <i>bus</i> is <b>NULL</b> or the bus is not connected.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p>
<p><b>-EPERM</b></p>
<p>The <i>call</i> parameter is not sealed.</p>
<p><b>-EOPNOTSUPP</b></p>
<p>The <i>call</i> message does not have a cookie.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Make a call to a D-Bus method that takes a single parameter</b></p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
/* This is equivalent to:
 * busctl call org.freedesktop.systemd1 /org/freedesktop/systemd1 \
 *       org.freedesktop.systemd1.Manager GetUnitByPID $$
 *
 * Compile with 'cc print-unit-path.c -lsystemd'
 */
#include &lt;errno.h&gt;
#include &lt;stdio.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
#include &lt;systemd/sd-bus.h&gt;
#define _cleanup_(f) __attribute__((cleanup(f)))
#define DESTINATION &quot;org.freedesktop.systemd1&quot;
#define PATH        &quot;/org/freedesktop/systemd1&quot;
#define INTERFACE   &quot;org.freedesktop.systemd1.Manager&quot;
#define MEMBER      &quot;GetUnitByPID&quot;
static int log_error(int error, const char *message) {
  fprintf(stderr, &quot;%s: %s\n&quot;, message, strerror(-error));
  return error;
}
int main(int argc, char **argv) {
  _cleanup_(sd_bus_flush_close_unrefp) sd_bus *bus = NULL;
  _cleanup_(sd_bus_error_free) sd_bus_error error = SD_BUS_ERROR_NULL;
  _cleanup_(sd_bus_message_unrefp) sd_bus_message *reply = NULL, *m = NULL;
  int r;
  r = sd_bus_open_system(&amp;bus);
  if (r &lt; 0)
    return log_error(r, &quot;Failed to acquire bus&quot;);
  r = sd_bus_message_new_method_call(bus, &amp;m,
                                     DESTINATION, PATH, INTERFACE, MEMBER);
  if (r &lt; 0)
    return log_error(r, &quot;Failed to create bus message&quot;);
  r = sd_bus_message_append(m, &quot;u&quot;, (unsigned) getpid());
  if (r &lt; 0)
    return log_error(r, &quot;Failed to append to bus message&quot;);
  r = sd_bus_call(bus, m, -1, &amp;error, &amp;reply);
  if (r &lt; 0)
    return log_error(r, MEMBER &quot; call failed&quot;);
  const char *ans;
  r = sd_bus_message_read(reply, &quot;o&quot;, &amp;ans);
  if (r &lt; 0)
    return log_error(r, &quot;Failed to read reply&quot;);
  printf(&quot;Unit path is \&quot;%s\&quot;.\n&quot;, ans);
  return 0;
}</pre> <p>This defines a minimally useful program that will open a connection to the bus, create a message object, send it, wait for the reply, and finally extract and print the answer. It does error handling and proper memory management.</p> <h2>HISTORY</h2>
<p><b>sd_bus_message_new_method_call()</b> and <b>sd_bus_message_new_method_return()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_call</b>(3), <b>sd_bus_call_method</b>(3), <b>sd_bus_path_encode</b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>D-Bus Tutorial</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-tutorial.html#concepts</p>
