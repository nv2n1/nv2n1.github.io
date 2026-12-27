---
title: "sd_bus_get_owner_creds(3)"
name: "sd_bus_get_owner_creds"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_get_owner_creds/"
description: "sd_bus_get_name_creds, sd_bus_get_owner_creds – Query bus client credentials"
---

<p>sd_bus_get_name_creds, sd_bus_get_owner_creds – Query bus client credentials</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_get_name_creds(sd_bus *bus, const char *name, uint64_t mask, sd_bus_creds **creds);
int sd_bus_get_owner_creds(sd_bus *bus, uint64_t mask, sd_bus_creds **creds);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_get_name_creds()</b> queries the credentials of the bus client identified by <i>name</i>. The <i>mask</i> parameter is a combo of <b>SD_BUS_CREDS_*</b> flags that indicate which credential info the caller is interested in. See <b>sd_bus_creds_new_from_pid</b>(3) for a list of possible flags. On success, <i>creds</i> contains a new sd_bus_creds instance with the requested information. Ownership of this instance belongs to the caller and it should be freed once no longer needed by calling <b>sd_bus_creds_unref</b>(3).</p>
<p><b>sd_bus_get_owner_creds()</b> queries the credentials of the creator of the given bus. The <i>mask</i> and <i>creds</i> parameters behave the same as in <b>sd_bus_get_name_creds()</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>An argument is invalid.</p>
<p><b>-ENOPKG</b></p>
<p>The bus cannot be resolved.</p>
<p><b>-EPERM</b></p>
<p>The bus has already been started.</p>
<p><b>-ECHILD</b></p>
<p>The bus was created in a different process, library or module instance.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_get_name_creds()</b> and <b>sd_bus_get_owner_creds()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_creds_unref</b>(3)</p>
