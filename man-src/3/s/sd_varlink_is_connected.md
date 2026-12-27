---
title: "sd_varlink_is_connected(3)"
name: "sd_varlink_is_connected"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_varlink_is_connected/"
description: "sd_varlink_is_connected, sd_varlink_is_idle – Query if a Varlink connection object is currently connected or idle"
---

<p>sd_varlink_is_connected, sd_varlink_is_idle – Query if a Varlink connection object is currently connected or idle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-varlink.h&gt;
int sd_varlink_is_connected(sd_varlink *link);
int sd_varlink_is_idle(sd_varlink *link);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_varlink_is_connected()</b> checks whether the specified Varlink connection object is currently connected or whether it has been fully disconnected already.</p>
<p><b>sd_varlink_is_idle()</b> checks whether the specified Varlink connection object is currently connected but idle, i.e. may accept a method call for enqueuing (if client side of a Varlink connection) or is waiting for more incoming method calls to arrive (if server side of a Varlink connection).</p> <h2>RETURN VALUE</h2>
<p>If the connection is currently connected <b>sd_varlink_is_connected()</b> returns a positive non-zero value. If disconnected it returns 0. If the connection currently is idle <b>sd_varlink_is_idle()</b> returns a positive non-zero integer. If not, returns 0. On failure, both functions return a negative <i>errno</i> error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The specified Varlink connection is invalid.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_varlink_is_connected()</b> was added in version 259.</p>
<p><b>sd_varlink_is_idle()</b> was added in version 257.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-varlink</b>(3)</p>
