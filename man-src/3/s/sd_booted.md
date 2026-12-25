---
title: "sd_booted(3)"
name: "sd_booted"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_booted/"
description: "sd_booted – Test whether the system is running the systemd init system"
---

<p>sd_booted – Test whether the system is running the systemd init system</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-daemon.h&gt;
int sd_booted(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_booted()</b> checks whether the system was booted up using the systemd init system.</p> <h2>RETURN VALUE</h2>
<p>On failure, this call returns a negative errno-style error code. If the system was booted up with systemd as init system, this call returns a positive return value, zero otherwise.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>Internally, this function checks whether the directory /run/systemd/system/ exists. A simple check like this can also be implemented trivially in shell or any other language.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-daemon/">sd-daemon</a></b>(3)</p>
