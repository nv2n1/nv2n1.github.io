---
title: "sd_machine_get_ifindices(3)"
name: "sd_machine_get_ifindices"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_machine_get_ifindices/"
description: "sd_machine_get_class, sd_machine_get_ifindices – Determine the class and network interface indices of a locally running virtual machine or container"
---

<p>sd_machine_get_class, sd_machine_get_ifindices – Determine the class and network interface indices of a locally running virtual machine or container</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-login.h&gt;
int
    sd_machine_get_class(const char* machine,
    char **class);
int
    sd_machine_get_ifindices(const char* machine,
    int **ret_ifindices);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_machine_get_class()</b> may be used to determine the class of a locally running virtual machine or container that is registered with <b><a href="/docs/linux/man/8-systemd-machined-service/">systemd-machined.service</a></b>(8). The string returned is either &quot;vm&quot; or &quot;container&quot;. The returned string needs to be freed with the libc <b><a href="/docs/linux/man/3-free/">free</a></b>(3) call after use.</p>
<p><b>sd_machine_get_ifindices()</b> may be used to determine the numeric indices of the network interfaces on the host that are pointing towards the specified locally running virtual machine or container. The vm or container must be registered with <b><a href="/docs/linux/man/8-systemd-machined-service/">systemd-machined.service</a></b>(8). The output parameter <i>ret_ifindices</i> may be passed as <b>NULL</b> when the output value is not needed. The returned array needs to be freed with the libc <b><a href="/docs/linux/man/3-free/">free</a></b>(3) call after use.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. <b>sd_machine_get_ifindices()</b> returns the number of the relevant network interfaces. On failure, these calls return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ENXIO</b></p>
<p>The specified machine does not exist or is currently not running.</p>
<p><b>-EINVAL</b></p>
<p>An input parameter was invalid (out of range, or <b>NULL</b>, where that is not accepted).</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_machine_get_class()</b> and <b>sd_machine_get_ifindices()</b> were added in version 217.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-login/">sd-login</a></b>(3), <b><a href="/docs/linux/man/8-systemd-machined-service/">systemd-machined.service</a></b>(8), <b><a href="/docs/linux/man/3-sd_pid_get_machine_name/">sd_pid_get_machine_name</a></b>(3)</p>
