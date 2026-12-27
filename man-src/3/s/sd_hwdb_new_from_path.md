---
title: "sd_hwdb_new_from_path(3)"
name: "sd_hwdb_new_from_path"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_hwdb_new_from_path/"
description: "sd_hwdb_new, sd_hwdb_new_from_path, sd_hwdb_ref, sd_hwdb_unref – Create a new hwdb object and create or destroy references to it"
---

<p>sd_hwdb_new, sd_hwdb_new_from_path, sd_hwdb_ref, sd_hwdb_unref – Create a new hwdb object and create or destroy references to it</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-hwdb.h&gt;
int sd_hwdb_new(sd_hwdb **hwdb);
int sd_hwdb_new_from_path(const char *path, sd_hwdb **hwdb);
sd_hwdb* sd_hwdb_ref(sd_hwdb *hwdb);
sd_hwdb* sd_hwdb_unref(sd_hwdb *hwdb);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_hwdb_new()</b> creates a new hwdb object to access the binary hwdb database. Upon initialization, the file containing the binary representation of the hardware database is located and opened. The new object is returned in <i>hwdb</i>.</p>
<p><b>sd_hwdb_new_from_path()</b> may be used to specify the path from which the binary hardware database should be opened.</p>
<p>The <i>hwdb</i> object is reference counted. <b>sd_hwdb_ref()</b> and <b>sd_hwdb_unref()</b> may be used to get a new reference or destroy an existing reference to an object. The caller must dispose of the reference acquired with <b>sd_hwdb_new()</b> by calling <b>sd_hwdb_unref()</b> when done with the object.</p>
<p>Use <b>sd_hwdb_seek</b>(3), <b>sd_hwdb_get</b>(3), and <b>sd_hwdb_enumerate</b>(3) to access entries.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_hwdb_new()</b> and <b>sd_hwdb_new_from_path()</b> return a non-negative integer. On failure, a negative errno-style error code is returned.</p>
<p><b>sd_hwdb_ref()</b> always returns the argument.</p>
<p><b>sd_hwdb_unref()</b> always returns <b>NULL</b>.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ENOENT</b></p>
<p>The binary hardware database file could not be located. See <b><a href="/docs/linux/man/8-systemd-hwdb/">systemd-hwdb</a></b>(8) for more information.</p><p>Added in version 246.</p> <p><b>-EINVAL</b></p>
<p>The located binary hardware database file is in an incompatible format.</p><p>Added in version 246.</p> <p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p><p>Added in version 246.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_hwdb_new()</b>, <b>sd_hwdb_ref()</b>, and <b>sd_hwdb_unref()</b> were added in version 246.</p>
<p><b>sd_hwdb_new_from_path()</b> was added in version 252.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-systemd-udevd-service/">systemd-udevd.service</a></b>(8), <b>sd-hwdb</b>(3), <b><a href="/docs/linux/man/8-systemd-hwdb/">systemd-hwdb</a></b>(8)</p>
