---
title: "sd_bus_get_watch_bind(3)"
name: "sd_bus_get_watch_bind"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_get_watch_bind/"
description: "sd_bus_set_watch_bind, sd_bus_get_watch_bind – Control socket binding watching on bus connections"
---

<p>sd_bus_set_watch_bind, sd_bus_get_watch_bind – Control socket binding watching on bus connections</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_set_watch_bind(sd_bus *bus, int b);
int sd_bus_get_watch_bind(sd_bus *bus);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_set_watch_bind()</b> may be used to enable or disable client-side watching of server socket binding for a bus connection object. If the <i>b</i> is true, the feature is enabled, otherwise disabled (which is the default). When enabled, and the selected bus address refers to an AF_UNIX socket in the file system which does not exist while the connection attempt is made an <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) watch is installed on it, waiting for the socket to appear. As soon as the socket appears the connection is made. This functionality is useful in particular in early-boot programs that need to run before the system bus is available, but want to connect to it the instant it may be connected to.</p>
<p><b>sd_bus_get_watch_bind()</b> may be used to query the current setting of this feature. It returns zero when the feature is disabled, and positive if enabled.</p>
<p>Note that no timeout is applied while we wait for the socket to appear. This means that any synchronous remote operation (such as <b>sd_bus_call</b>(3), <b>sd_bus_add_match</b>(3) or <b>sd_bus_request_name</b>(3)), that is used on a connection with this feature enabled that has not been established yet, might block forever if the socket is never created. However, asynchronous remote operations (such as <b>sd_bus_send</b>(3), <b>sd_bus_call_async</b>(3), <b>sd_bus_add_match_async</b>(3)) do not block in this case, and safely enqueue the requested operations to be dispatched the instant the connection is set up.</p>
<p>Use <b>sd_bus_is_ready</b>(3) to determine whether the connection is fully established, i.e. whether the peer socket has been bound, connected to and authenticated. Use <b>sd_bus_set_connected_signal</b>(3) to be notified when the connection is fully established.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0 or a positive integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ECHILD</b></p>
<p>The bus connection has been created in a different process, library or module instance.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>EXAMPLE</h2>
<p><b>Example 1. Create a simple system service that publishes a property on the system bus and can reconnect when D-Bus disconnects and reconnects</b></p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
/* A D-Bus service that automatically reconnects when the system bus is
 * restarted.
 *
 * Compile with 'cc sd_bus_service_reconnect.c $(pkg-config --libs --cflags libsystemd)'
 *
 * To allow the program to take ownership of the name 'org.freedesktop.ReconnectExample',
 * add the following as /etc/dbus-1/system.d/org.freedesktop.ReconnectExample.conf
 * and then reload the broker with 'systemctl reload dbus':
&lt;?xml version=&quot;1.0&quot;?&gt; &lt;!--*-nxml-*--&gt;
&lt;!DOCTYPE busconfig PUBLIC &quot;-//freedesktop//DTD D-BUS Bus Configuration 1.0//EN&quot;
  &quot;http://www.freedesktop.org/standards/dbus/1.0/busconfig.dtd&quot;&gt;
&lt;busconfig&gt;
  &lt;policy user=&quot;root&quot;&gt;
    &lt;allow own=&quot;org.freedesktop.ReconnectExample&quot;/&gt;
    &lt;allow send_destination=&quot;org.freedesktop.ReconnectExample&quot;/&gt;
    &lt;allow receive_sender=&quot;org.freedesktop.ReconnectExample&quot;/&gt;
  &lt;/policy&gt;
  &lt;policy context=&quot;default&quot;&gt;
    &lt;allow send_destination=&quot;org.freedesktop.ReconnectExample&quot;/&gt;
    &lt;allow receive_sender=&quot;org.freedesktop.ReconnectExample&quot;/&gt;
  &lt;/policy&gt;
&lt;/busconfig&gt;
 *
 * To get the property via busctl:
 *
 * $ busctl --user get-property org.freedesktop.ReconnectExample \
 *                              /org/freedesktop/ReconnectExample \
 *                              org.freedesktop.ReconnectExample \
 *                              Example
 * s &quot;example&quot;
 */
#include &lt;errno.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;systemd/sd-bus.h&gt;
#define _cleanup_(f) __attribute__((cleanup(f)))
static int log_error(int r, const char *str) {
  fprintf(stderr, &quot;%s failed: %s\n&quot;, str, strerror(-r));
  return r;
}
typedef struct object {
  const char *example;
  sd_bus **bus;
  sd_event **event;
} object;
static int property_get(
                sd_bus *bus,
                const char *path,
                const char *interface,
                const char *property,
                sd_bus_message *reply,
                void *userdata,
                sd_bus_error *error) {
  object *o = userdata;
  if (strcmp(property, &quot;Example&quot;) == 0)
    return sd_bus_message_append(reply, &quot;s&quot;, o-&gt;example);
  return sd_bus_error_setf(error,
                           SD_BUS_ERROR_UNKNOWN_PROPERTY,
                           &quot;Unknown property '%s'&quot;,
                           property);
}
/* https://www.freedesktop.org/software/systemd/man/sd_bus_add_object.html */
static const sd_bus_vtable vtable[] = {
  SD_BUS_VTABLE_START(0),
  SD_BUS_PROPERTY(
    &quot;Example&quot;, &quot;s&quot;,
    property_get,
    0,
    SD_BUS_VTABLE_PROPERTY_CONST),
  SD_BUS_VTABLE_END
};
static int setup(object *o);
static int on_disconnect(sd_bus_message *message, void *userdata, sd_bus_error *ret_error) {
  int r;
  r = setup((object *)userdata);
  if (r &lt; 0) {
    object *o = userdata;
    r = sd_event_exit(*o-&gt;event, r);
    if (r &lt; 0)
      return log_error(r, &quot;sd_event_exit()&quot;);
  }
  return 1;
}
/* Ensure the event loop exits with a clear error if acquiring the well-known
 * service name fails */
static int request_name_callback(sd_bus_message *m, void *userdata, sd_bus_error *ret_error) {
  int r;
  if (!sd_bus_message_is_method_error(m, NULL))
    return 1;
  const sd_bus_error *error = sd_bus_message_get_error(m);
  if (sd_bus_error_has_names(error, SD_BUS_ERROR_TIMEOUT, SD_BUS_ERROR_NO_REPLY))
    return 1; /* The bus is not available, try again later */
  fprintf(stderr, &quot;Failed to request name: %s\n&quot;, error-&gt;message);
  object *o = userdata;
  r = sd_event_exit(*o-&gt;event, -sd_bus_error_get_errno(error));
  if (r &lt; 0)
    return log_error(r, &quot;sd_event_exit()&quot;);
  return 1;
}
static int setup(object *o) {
  int r;
  /* If we are reconnecting, then the bus object needs to be closed, detached
   * from the event loop and recreated.
   * https://www.freedesktop.org/software/systemd/man/sd_bus_detach_event.html
   * https://www.freedesktop.org/software/systemd/man/sd_bus_close_unref.html
   */
  if (*o-&gt;bus) {
    r = sd_bus_detach_event(*o-&gt;bus);
    if (r &lt; 0)
      return log_error(r, &quot;sd_bus_detach_event()&quot;);
    *o-&gt;bus = sd_bus_close_unref(*o-&gt;bus);
  }
  /* Set up a new bus object for the system bus, configure it to wait for D-Bus
   * to be available instead of failing if it is not, and start it. All the
   * following operations are asynchronous and will not block waiting for D-Bus
   * to be available.
   * https://www.freedesktop.org/software/systemd/man/sd_bus_new.html
   * https://www.freedesktop.org/software/systemd/man/sd_bus_set_address.html
   * https://www.freedesktop.org/software/systemd/man/sd_bus_set_bus_client.html
   * https://www.freedesktop.org/software/systemd/man/sd_bus_negotiate_creds.html
   * https://www.freedesktop.org/software/systemd/man/sd_bus_set_watch_bind.html
   * https://www.freedesktop.org/software/systemd/man/sd_bus_set_connected_signal.html
   * https://www.freedesktop.org/software/systemd/man/sd_bus_start.html
   */
  r = sd_bus_new(o-&gt;bus);
  if (r &lt; 0)
    return log_error(r, &quot;sd_bus_new()&quot;);
  r = sd_bus_set_address(*o-&gt;bus, &quot;unix:path=/run/dbus/system_bus_socket&quot;);
  if (r &lt; 0)
    return log_error(r, &quot;sd_bus_set_address()&quot;);
  r = sd_bus_set_bus_client(*o-&gt;bus, 1);
  if (r &lt; 0)
    return log_error(r, &quot;sd_bus_set_bus_client()&quot;);
  r = sd_bus_negotiate_creds(*o-&gt;bus, 1, SD_BUS_CREDS_UID|SD_BUS_CREDS_EUID|SD_BUS_CREDS_EFFECTIVE_CAPS);
  if (r &lt; 0)
    return log_error(r, &quot;sd_bus_negotiate_creds()&quot;);
  r = sd_bus_set_watch_bind(*o-&gt;bus, 1);
  if (r &lt; 0)
    return log_error(r, &quot;sd_bus_set_watch_bind()&quot;);
  r = sd_bus_start(*o-&gt;bus);
  if (r &lt; 0)
    return log_error(r, &quot;sd_bus_start()&quot;);
  /* Publish an interface on the bus, specifying our well-known object access
   * path and public interface name.
   * https://www.freedesktop.org/software/systemd/man/sd_bus_add_object.html
   * https://dbus.freedesktop.org/doc/dbus-tutorial.html
   */
  r = sd_bus_add_object_vtable(*o-&gt;bus,
                               NULL,
                               &quot;/org/freedesktop/ReconnectExample&quot;,
                               &quot;org.freedesktop.ReconnectExample&quot;,
                               vtable,
                               o);
  if (r &lt; 0)
    return log_error(r, &quot;sd_bus_add_object_vtable()&quot;);
  /* By default, the service is only assigned an ephemeral name. Also add a
   * well-known one, so that clients know whom to call. This needs to be
   * asynchronous, as D-Bus might not be yet available. The callback will check
   * whether the error is expected or not, in case it fails.
   * https://www.freedesktop.org/software/systemd/man/sd_bus_request_name.html
   */
  r = sd_bus_request_name_async(*o-&gt;bus,
                                NULL,
                                &quot;org.freedesktop.ReconnectExample&quot;,
                                0,
                                request_name_callback,
                                o);
  if (r &lt; 0)
    return log_error(r, &quot;sd_bus_request_name_async()&quot;);
  /* When D-Bus is disconnected this callback will be invoked, which will set up
   * the connection again. This needs to be asynchronous, as D-Bus might not yet
   * be available.
   * https://www.freedesktop.org/software/systemd/man/sd_bus_match_signal_async.html
   */
  r = sd_bus_match_signal_async(*o-&gt;bus,
                                NULL,
                                &quot;org.freedesktop.DBus.Local&quot;,
                                NULL,
                                &quot;org.freedesktop.DBus.Local&quot;,
                                &quot;Disconnected&quot;,
                                on_disconnect,
                                NULL,
                                o);
  if (r &lt; 0)
    return log_error(r, &quot;sd_bus_match_signal_async()&quot;);
  /* Attach the bus object to the event loop so that calls and signals are
   * processed.
   * https://www.freedesktop.org/software/systemd/man/sd_bus_attach_event.html
   */
  r = sd_bus_attach_event(*o-&gt;bus, *o-&gt;event, 0);
  if (r &lt; 0)
    return log_error(r, &quot;sd_bus_attach_event()&quot;);
  return 0;
}
int main(int argc, char **argv) {
  /* The bus should be relinquished before the program terminates. The cleanup
   * attribute allows us to do it nicely and cleanly whenever we exit the block.
   */
  _cleanup_(sd_bus_flush_close_unrefp) sd_bus *bus = NULL;
  _cleanup_(sd_event_unrefp) sd_event *event = NULL;
  object o = {
    .example = &quot;example&quot;,
    .bus = &amp;bus,
    .event = &amp;event,
  };
  int r;
  /* Create an event loop data structure, with default parameters.
   * https://www.freedesktop.org/software/systemd/man/sd_event_default.html
   */
  r = sd_event_default(&amp;event);
  if (r &lt; 0)
    return log_error(r, &quot;sd_event_default()&quot;);
  /* By default, the event loop will terminate when all sources have disappeared,
   * so we have to keep it 'occupied'. Register signal handling to do so.
   * https://www.freedesktop.org/software/systemd/man/sd_event_add_signal.html
   */
  r = sd_event_add_signal(event, NULL, SIGINT|SD_EVENT_SIGNAL_PROCMASK, NULL, NULL);
  if (r &lt; 0)
    return log_error(r, &quot;sd_event_add_signal(SIGINT)&quot;);
  r = sd_event_add_signal(event, NULL, SIGTERM|SD_EVENT_SIGNAL_PROCMASK, NULL, NULL);
  if (r &lt; 0)
    return log_error(r, &quot;sd_event_add_signal(SIGTERM)&quot;);
  r = setup(&amp;o);
  if (r &lt; 0)
    return EXIT_FAILURE;
  /* Enter the main loop, it will exit only on sigint/sigterm.
   * https://www.freedesktop.org/software/systemd/man/sd_event_loop.html
   */
  r = sd_event_loop(event);
  if (r &lt; 0)
    return log_error(r, &quot;sd_event_loop()&quot;);
  /* https://www.freedesktop.org/software/systemd/man/sd_bus_release_name.html */
  r = sd_bus_release_name(bus, &quot;org.freedesktop.ReconnectExample&quot;);
  if (r &lt; 0)
    return log_error(r, &quot;sd_bus_release_name()&quot;);
  return 0;
}</pre> <p>This is particularly useful for services that are configured to survive a soft-reboot, see <b><a href="/docs/linux/man/8-systemd-soft-reboot-service/">systemd-soft-reboot.service</a></b>(8) for more details.</p> <h2>HISTORY</h2>
<p><b>sd_bus_set_watch_bind()</b> and <b>sd_bus_get_watch_bind()</b> were added in version 237.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7), <b>sd_bus_call</b>(3), <b>sd_bus_add_match</b>(3), <b>sd_bus_request_name</b>(3), <b>sd_bus_is_ready</b>(3), <b>sd_bus_set_connected_signal</b>(3)</p>
