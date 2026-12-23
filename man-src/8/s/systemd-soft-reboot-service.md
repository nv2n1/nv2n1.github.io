---
title: "systemd-soft-reboot.service(8)"
name: "systemd-soft-reboot-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-soft-reboot-service/"
description: "systemd-soft-reboot.service – Userspace reboot operation"
---

<p>systemd-soft-reboot.service – Userspace reboot operation</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-soft-reboot.service</code></pre><h2>DESCRIPTION</h2>
<p>systemd-soft-reboot.service is a system service that is pulled in by soft-reboot.target and is responsible for performing a userspace-only reboot operation. When invoked, it will send the <b>SIGTERM</b> signal to any processes left running (but does not wait for the processes to exit), and follow up with <b>SIGKILL</b>. If the /run/nextroot/ directory exists (which may be a regular directory, a directory mount point or a symlink to either) then it will switch the file system root to it. It then reexecutes the service manager off the (possibly now new) root file system, which will enqueue a new boot transaction as in a normal reboot.</p>
<p>Such a userspace-only reboot operation permits updating or resetting the entirety of userspace with minimal downtime, as the reboot operation does <i>not</i> transition through:</p>

<p>•The second phase of regular shutdown, as implemented by <b><a href="/docs/linux/man/8-systemd-shutdown/">systemd-shutdown</a></b>(8).</p>

<p>•The third phase of regular shutdown, i.e. the return to the initrd context.</p>

<p>•The hardware reboot operation.</p>

<p>•The firmware initialization.</p>

<p>•The boot loader initialization.</p>

<p>•The kernel initialization.</p>

<p>•The initrd initialization.</p>
<p>However, this form of reboot comes with drawbacks as well:</p>

<p>•The OS update remains incomplete, as the kernel is not reset and continues running.</p>

<p>•Kernel settings (such as /proc/sys/ settings, a.k.a. &quot;sysctl&quot;, or /sys/ settings) are not reset.</p>
<p>These limitations may be addressed by various means, which are outside of the scope of this documentation, such as kernel live-patching and sufficiently comprehensive /etc/sysctl.d/ files.</p> <h2>RESOURCE PASS-THROUGH</h2>
<p>Various runtime OS resources can passed from a system runtime to the next, through the userspace reboot operation. Specifically:</p>

<p>•File descriptors placed in the file descriptor store of services that remain active until the very end are passed to the next boot, where they are placed in the file descriptor store of the same unit. For this to work, units must declare <i>DefaultDependencies=no</i> (and avoid a manual <i>Conflicts=shutdown.target</i> or similar) to ensure they are not terminated as usual during the system shutdown operation. Alternatively, use <i>FileDescriptorStorePreserve=</i> to allow the file descriptor store to remain pinned even when the unit is down. See <b>systemd.service</b>(5) for details about the file descriptor store.</p>

<p>•Similar to this, file descriptors associated with .socket units remain open (and connectible) if the units are not stopped during the transition. (Achieved by <i>DefaultDependencies=no</i>.)</p>

<p>•The /run/ file system remains mounted and populated and may be used to pass state information between such userspace reboot cycles.</p>

<p>•Service processes may continue to run over the transition, past soft-reboot and into the next session, if they are placed in services that remain active until the very end of shutdown (which again is achieved via <i>DefaultDependencies=no</i>). They must also be set up to avoid being killed by the aforementioned <b>SIGTERM</b> and <b>SIGKILL</b> via <i>SurviveFinalKillSignal=yes</i>, and also be configured to avoid being stopped on isolate via <i>IgnoreOnIsolate=yes</i>. They also have to be configured to be stopped on normal shutdown, reboot and maintenance mode. Finally, they have to be ordered after <b>basic.target</b> to ensure correct ordering on boot. Note that in case any new or custom units are used to isolate to, or that implement an equivalent shutdown functionality, they will also have to be configured manually for correct ordering and conflicting. For example:</p> <pre>[Unit]
Description=My Surviving Service
SurviveFinalKillSignal=yes
IgnoreOnIsolate=yes
DefaultDependencies=no
After=basic.target
Conflicts=reboot.target kexec.target poweroff.target halt.target rescue.target emergency.target
Before=shutdown.target rescue.target emergency.target
[Service]
Type=oneshot
ExecStart=sleep infinity</pre> 
<p>•On top of the above, templated units also need a configuration file for their slice, as they by default use a slice named after the non-templated part of the unit. For example, for a foo@test.service instance, a system-foo.slice unit may be added with the following content:</p> <pre>[Unit]
SurviveFinalKillSignal=yes
IgnoreOnIsolate=yes
DefaultDependencies=no</pre> 
<p>•File system mounts may remain mounted during the transition, and complex storage attached, if configured to remain until the very end of the shutdown process. (Also achieved via <i>DefaultDependencies=no</i>, and by avoiding <i>Conflicts=umount.target</i>)</p>

<p>•If the unit publishes a service over D-Bus, the connection needs to be re-established after soft-reboot as the D-Bus broker will be stopped and then started again. When using the <b>sd-bus</b>(3) library this can be achieved by adapting the following example.</p> <pre>/* SPDX-License-Identifier: MIT-0 */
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
}</pre>  <p>Even though passing resources from one soft reboot cycle to the next is possible this way, we strongly suggest to use this functionality sparingly only, as it creates a more fragile system as resources from different versions of the OS and applications might be mixed with unforeseen consequences. In particular it is recommended to <i>avoid</i> allowing processes to survive the soft reboot operation, as this means code updates will necessarily be incomplete, and processes typically pin various other resources (such as the file system they are backed by), thus increasing memory usage (as two versions of the OS/application/file system might be kept in memory). Leaving processes running during a soft-reboot operation requires disconnecting the service comprehensively from the rest of the OS, i.e. minimizing IPC and reducing sharing of resources with the rest of the OS. A possible mechanism to achieve this is the concept of <b>Portable Services</b>[1], but make sure no resource from the host's OS filesystems is pinned via <i>BindPaths=</i> or similar unit settings, otherwise the old, originating filesystem will remain mounted as long as the unit is running.</p> <h2>NOTES</h2>
<p>Note that because <b><a href="/docs/linux/man/8-systemd-shutdown/">systemd-shutdown</a></b>(8) is not executed, the executables in /usr/lib/systemd/system-shutdown/ are not executed either.</p>
<p>Note that systemd-soft-reboot.service (and related units) should never be executed directly. Instead, trigger system shutdown with a command such as <b>systemctl soft-reboot</b>.</p>
<p>Note that if a new root file system has been set up on &quot;/run/nextroot/&quot;, a <b>soft-reboot</b> will be performed when the <b>reboot</b> command is invoked.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b>systemd.special</b>(7), <b>systemd-poweroff.service</b>(8), <b>systemd-suspend.service</b>(8), <b><a href="/docs/linux/man/7-bootup/">bootup</a></b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Portable Services</dd>
</dl>
<p>https://systemd.io/PORTABLE_SERVICES</p>
