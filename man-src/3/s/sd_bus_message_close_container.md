---
title: "sd_bus_message_close_container(3)"
name: "sd_bus_message_close_container"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_close_container/"
description: "sd_bus_message_open_container, sd_bus_message_close_container, sd_bus_message_enter_container, sd_bus_message_exit_container – Create and move between containers in D-Bus messages"
---

<p>sd_bus_message_open_container, sd_bus_message_close_container, sd_bus_message_enter_container, sd_bus_message_exit_container – Create and move between containers in D-Bus messages</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_open_container(sd_bus_message *m, char type, const char *contents);
int sd_bus_message_close_container(sd_bus_message *m);
int sd_bus_message_enter_container(sd_bus_message *m, char type, const char *contents);
int sd_bus_message_exit_container(sd_bus_message *m);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_open_container()</b> appends a new container to the message <i>m</i>. After opening a new container, it can be filled with content using <b>sd_bus_message_append</b>(3) and similar functions. Containers behave like a stack. To nest containers inside each other, call <b>sd_bus_message_open_container()</b> multiple times without calling <b>sd_bus_message_close_container()</b> in between. Each container will be nested inside the previous container. <i>type</i> represents the container type and should be one of &quot;r&quot;, &quot;a&quot;, &quot;v&quot; or &quot;e&quot; as described in <b>sd_bus_message_append</b>(3). Instead of literals, the corresponding constants <b>SD_BUS_TYPE_STRUCT</b>, <b>SD_BUS_TYPE_ARRAY</b>, <b>SD_BUS_TYPE_VARIANT</b> or <b>SD_BUS_TYPE_DICT_ENTRY</b> can also be used. <i>contents</i> describes the type of the container's elements and should be a D-Bus type string following the rules described in <b>sd_bus_message_append</b>(3).</p>
<p><b>sd_bus_message_close_container()</b> closes the last container opened with <b>sd_bus_message_open_container()</b>. On success, the write pointer of the message <i>m</i> is positioned after the closed container in its parent container or in <i>m</i> itself if there is no parent container.</p>
<p><b>sd_bus_message_enter_container()</b> enters the next container of the message <i>m</i> for reading. It behaves mostly the same as <b>sd_bus_message_open_container()</b>. Entering a container allows reading its contents with <b>sd_bus_message_read</b>(3) and similar functions. <i>type</i> and <i>contents</i> are the same as in <b>sd_bus_message_open_container()</b>.</p>
<p><b>sd_bus_message_exit_container()</b> exits the scope of the last container entered with <b>sd_bus_message_enter_container()</b>. It behaves mostly the same as <b>sd_bus_message_close_container()</b>. Note that <b>sd_bus_message_exit_container()</b> may only be called after iterating through all members of the container, i.e. reading or skipping over them. Use <b>sd_bus_message_skip</b>(3) to skip over fields of a container in order to be able to exit the container with <b>sd_bus_message_exit_container()</b> without reading all members.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. <b>sd_bus_message_open_container()</b> and <b>sd_bus_message_close_container()</b> return 0. <b>sd_bus_message_enter_container()</b> returns 1 if it successfully opened a new container, and 0 if that was not possible because the end of the currently open container or message was reached. <b>sd_bus_message_exit_container()</b> returns 1 on success. On failure, all of these functions return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p><i>m</i> or <i>contents</i> are <b>NULL</b> or <i>type</i> is invalid.</p><p>Added in version 246.</p> <p><b>-EBADMSG</b></p>
<p>Message <i>m</i> has invalid structure.</p><p>Added in version 254.</p> <p><b>-ENXIO</b></p>
<p>Message <i>m</i> does not have a container of type <i>type</i> at the current position, or the contents do not match <i>contents</i>.</p><p>Added in version 254.</p> <p><b>-EPERM</b></p>
<p>The message <i>m</i> is already sealed.</p><p>Added in version 246.</p> <p><b>-ESTALE</b></p>
<p>The message <i>m</i> is in an invalid state.</p><p>Added in version 246.</p> <p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p><p>Added in version 246.</p> <p><b>-EBUSY</b></p>
<p><b>sd_bus_message_exit_container()</b> was called but there are unread members left in the container.</p><p>Added in version 247.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Append an array of strings to a message</b></p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
#include &lt;systemd/sd-bus.h&gt;
int append_strings_to_message(sd_bus_message *m, const char *const *arr) {
  const char *s;
  int r;
  r = sd_bus_message_open_container(m, 'a', &quot;s&quot;);
  if (r &lt; 0)
    return r;
  for (s = *arr; *s; s++) {
    r = sd_bus_message_append(m, &quot;s&quot;, s);
    if (r &lt; 0)
      return r;
  }
  return sd_bus_message_close_container(m);
}</pre> <p><b>Example 2. Read an array of strings from a message</b></p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
#include &lt;stdio.h&gt;
#include &lt;systemd/sd-bus.h&gt;
int read_strings_from_message(sd_bus_message *m) {
  int r;
  r = sd_bus_message_enter_container(m, 'a', &quot;s&quot;);
  if (r &lt; 0)
    return r;
  for (;;) {
    const char *s;
    r = sd_bus_message_read(m, &quot;s&quot;, &amp;s);
    if (r &lt; 0)
      return r;
    if (r == 0)
      break;
    printf(&quot;%s\n&quot;, s);
  }
  return sd_bus_message_exit_container(m);
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_append</b>(3), <b>sd_bus_message_read</b>(3), <b>sd_bus_message_skip</b>(3), <b>The D-Bus specification</b>[1]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>The D-Bus specification</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html</p>
