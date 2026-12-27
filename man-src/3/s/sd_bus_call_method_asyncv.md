---
title: "sd_bus_call_method_asyncv(3)"
name: "sd_bus_call_method_asyncv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_call_method_asyncv/"
description: "sd_bus_call_method, sd_bus_call_methodv, sd_bus_call_method_async, sd_bus_call_method_asyncv – Initialize a bus message object and invoke the corresponding D-Bus method call"
---

<p>sd_bus_call_method, sd_bus_call_methodv, sd_bus_call_method_async, sd_bus_call_method_asyncv – Initialize a bus message object and invoke the corresponding D-Bus method call</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
typedef int (*sd_bus_message_handler_t)(sd_bus_message *m, void *userdata, sd_bus_error *ret_error);
int sd_bus_call_method(sd_bus *bus, const char *destination, const char *path, const char *interface, const char *member, sd_bus_error *ret_error, sd_bus_message **reply, const char *types, ...);
int sd_bus_call_methodv(sd_bus *bus, const char *destination, const char *path, const char *interface, const char *member, sd_bus_error *ret_error, sd_bus_message **reply, const char *types, va_list ap);
int sd_bus_call_method_async(sd_bus *bus, sd_bus_slot **slot, const char *destination, const char *path, const char *interface, const char *member, sd_bus_message_handler_t callback, void *userdata, const char *types, ...);
int sd_bus_call_method_asyncv(sd_bus *bus, sd_bus_slot **slot, const char *destination, const char *path, const char *interface, const char *member, sd_bus_message_handler_t callback, void *userdata, const char *types, va_list ap);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_call_method()</b> is a convenience function for initializing a bus message object and calling the corresponding D-Bus method. It combines the <b>sd_bus_message_new_method_call</b>(3), <b>sd_bus_message_append</b>(3) and <b>sd_bus_call</b>(3) functions into a single function call.</p>
<p><b>sd_bus_call_method_async()</b> is a convenience function for initializing a bus message object and calling the corresponding D-Bus method asynchronously. It combines the <b>sd_bus_message_new_method_call</b>(3), <b>sd_bus_message_append</b>(3) and <b>sd_bus_call_async</b>(3) functions into a single function call.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>See the man pages of <b>sd_bus_message_new_method_call</b>(3), <b>sd_bus_message_append</b>(3), <b>sd_bus_call</b>(3) and <b>sd_bus_call_async</b>(3) for a list of possible errors.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Make a call to a D-Bus method that takes a single parameter</b></p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
/* This is equivalent to:
 * busctl call org.freedesktop.systemd1 /org/freedesktop/systemd1 \
 *       org.freedesktop.systemd1.Manager GetUnitByPID $$
 *
 * Compile with 'cc print-unit-path-call-method.c -lsystemd'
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
  _cleanup_(sd_bus_message_unrefp) sd_bus_message *reply = NULL;
  int r;
  r = sd_bus_open_system(&amp;bus);
  if (r &lt; 0)
    return log_error(r, &quot;Failed to acquire bus&quot;);
  r = sd_bus_call_method(bus, DESTINATION, PATH, INTERFACE, MEMBER, &amp;error, &amp;reply, &quot;u&quot;, (unsigned) getpid());
  if (r &lt; 0)
    return log_error(r, MEMBER &quot; call failed&quot;);
  const char *ans;
  r = sd_bus_message_read(reply, &quot;o&quot;, &amp;ans);
  if (r &lt; 0)
    return log_error(r, &quot;Failed to read reply&quot;);
  printf(&quot;Unit path is \&quot;%s\&quot;.\n&quot;, ans);
  return 0;
}</pre> <p>This defines a minimally useful program that will open a connection to the bus, call a method, wait for the reply, and finally extract and print the answer. It does error handling and proper memory management.</p> <h2>HISTORY</h2>
<p><b>sd_bus_call_method()</b>, and <b>sd_bus_call_method_async()</b> were added in version 221.</p>
<p><b>sd_bus_call_methodv()</b>, <b>sd_bus_call_method_asyncv()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_new_method_call</b>(3), <b>sd_bus_message_append</b>(3), <b>sd_bus_call</b>(3), <b>sd_bus_set_property</b>(3), <b>sd_bus_emit_signal</b>(3)</p>
