---
title: "sd-device(3)"
name: "sd-device"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd-device/"
description: "sd-device – API for enumerating and introspecting local devices"
---

<p>sd-device – API for enumerating and introspecting local devices</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-device.h&gt;</code></pre><p>pkg-config --cflags --libs libsystemd</p><h2>DESCRIPTION</h2>
<p>sd-device.h is part of <b>libsystemd</b>(3) and provides an API to introspect and enumerate devices on the local system. It provides a programmatic interface to the database of devices and their properties managed by <b><a href="/docs/linux/man/8-systemd-udevd-service/">systemd-udevd.service</a></b>(8). This API is a replacement for <b>libudev</b>(3) and libudev.h.</p>
<p>See</p>
<p><b>sd_device_get_syspath</b>(3),</p>
<p><b>sd_device_ref</b>(3)</p><p>for more information about the functions available.</p><h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-event</b>(3), <b><a href="/docs/linux/man/8-udevadm/">udevadm</a></b>(8)</p>
