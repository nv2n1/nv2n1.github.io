---
title: "libsystemd(3)"
name: "libsystemd"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libsystemd/"
description: "libsystemd – Functions for implementing services and interacting with systemd"
---

<p>libsystemd – Functions for implementing services and interacting with systemd</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
#include &lt;systemd/sd-daemon.h&gt;
#include &lt;systemd/sd-device.h&gt;
#include &lt;systemd/sd-event.h&gt;
#include &lt;systemd/sd-gpt.h&gt;
#include &lt;systemd/sd-hwdb.h&gt;
#include &lt;systemd/sd-id128.h&gt;
#include &lt;systemd/sd-journal.h&gt;
#include &lt;systemd/sd-json.h&gt;
#include &lt;systemd/sd-login.h&gt;
#include &lt;systemd/sd-messages.h&gt;
#include &lt;systemd/sd-path.h&gt;
#include &lt;systemd/sd-varlink.h&gt;</code></pre><p>pkg-config --cflags --libs libsystemd</p><h2>DESCRIPTION</h2>
<p>The libsystemd library provides functions that allow interacting with various interfaces provided by the <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) service manager, as well as various other functions and constants useful for implementing services in general.</p>
<p>See <b>sd-bus</b>(3), <b>sd-bus-errors</b>(3), <b><a href="/docs/linux/man/3-sd-daemon/">sd-daemon</a></b>(3), <b>sd-device</b>(3), <b>sd-event</b>(3), <b>sd-hwdb</b>(3), <b><a href="/docs/linux/man/3-sd-id128/">sd-id128</a></b>(3), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3), <b>sd-json</b>(3), <b><a href="/docs/linux/man/3-sd-login/">sd-login</a></b>(3), <b>sd-path</b>(3), and <b>sd-varlink</b>(3) for information about different parts of the library interface.</p> <h2>INTERFACE STABILITY</h2>
<p>Strict backwards-compatibility is maintained for the API (application programming interface) and ABI (application binary interface). Symbol versioning is used, with symbols only added and never removed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>libudev</b>(3), <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1), <b>Interface Portability and Stability Promise</b>[1]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Interface Portability and Stability Promise</dd>
</dl>
<p>https://systemd.io/PORTABILITY_AND_STABILITY/</p>
