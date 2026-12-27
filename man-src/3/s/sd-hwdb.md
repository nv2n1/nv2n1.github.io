---
title: "sd-hwdb(3)"
name: "sd-hwdb"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd-hwdb/"
description: "sd-hwdb – Read-only access to the hardware description database"
---

<p>sd-hwdb – Read-only access to the hardware description database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-hwdb.h&gt;</code></pre><p>pkg-config --cflags --libs libsystemd</p><h2>DESCRIPTION</h2>
<p>sd-hwdb.h is part of <b>libsystemd</b>(3) and allows read-only access the systemd database of hardware properties. See <b><a href="/docs/linux/man/7-hwdb/">hwdb</a></b>(7) and <b><a href="/docs/linux/man/8-systemd-hwdb/">systemd-hwdb</a></b>(8) for more information about the database.</p>
<p>See <b>sd_hwdb_new</b>(3) and <b>sd_hwdb_get</b>(3) for information about the functions available.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-systemd-udevd-service/">systemd-udevd.service</a></b>(8)</p>
