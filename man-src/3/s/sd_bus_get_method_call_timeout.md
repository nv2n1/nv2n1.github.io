---
title: "sd_bus_get_method_call_timeout(3)"
name: "sd_bus_get_method_call_timeout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_get_method_call_timeout/"
description: "sd_bus_set_method_call_timeout, sd_bus_get_method_call_timeout – Set or query the default D-Bus method call timeout of a bus object"
---

<p>sd_bus_set_method_call_timeout, sd_bus_get_method_call_timeout – Set or query the default D-Bus method call timeout of a bus object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_set_method_call_timeout(sd_bus *bus, uint64_t usec);
int sd_bus_get_method_call_timeout(sd_bus *bus, uint64_t *ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_set_method_call_timeout()</b> sets the default D-Bus method call timeout of <i>bus</i> to <i>usec</i> microseconds.</p>
<p><b>sd_bus_get_method_call_timeout()</b> queries the default D-Bus method call timeout of <i>bus</i>. If no method call timeout was set using <b>sd_bus_set_method_call_timeout()</b>, the timeout is read from the <i>$SYSTEMD_BUS_TIMEOUT</i> environment variable. If this environment variable is unset or does not contain a valid timeout, the implementation falls back to a predefined method call timeout of 25 seconds. Note that <i>$SYSTEMD_BUS_TIMEOUT</i> is read once and cached so callers should not rely on being able to change the default method call timeout at runtime by changing the value of <i>$SYSTEMD_BUS_TIMEOUT</i>. Instead, call <b>sd_bus_set_method_call_timeout()</b> to change the default method call timeout.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The parameters <i>bus</i> or <i>ret</i> are <b>NULL</b>.</p><p>Added in version 246.</p> <p><b>-ENOPKG</b></p>
<p>Bus object <i>bus</i> could not be resolved.</p><p>Added in version 246.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_set_method_call_timeout()</b> and <b>sd_bus_get_method_call_timeout()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_call</b>(3)</p>
