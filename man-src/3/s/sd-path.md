---
title: "sd-path(3)"
name: "sd-path"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd-path/"
description: "sd-path – APIs to query file system paths"
---

<p>sd-path – APIs to query file system paths</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-path.h&gt;</code></pre><p>pkg-config --cflags --libs libsystemd</p><h2>DESCRIPTION</h2>
<p>sd-path.h is part of <b>libsystemd</b>(3) and provides APIs to query file system paths. This functionality is similar to the command-line functionality provided by <b><a href="/docs/linux/man/1-systemd-path/">systemd-path</a></b>(1).</p>
<p>See <b>sd_path_lookup</b>(3) for information about the functions available.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemd-path/">systemd-path</a></b>(1), <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1)</p>
