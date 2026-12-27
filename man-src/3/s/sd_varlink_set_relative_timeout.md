---
title: "sd_varlink_set_relative_timeout(3)"
name: "sd_varlink_set_relative_timeout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_varlink_set_relative_timeout/"
description: "sd_varlink_set_relative_timeout – Set method call time-out"
---

<p>sd_varlink_set_relative_timeout – Set method call time-out</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-varlink.h&gt;
int sd_varlink_set_relative_timeout(sd_varlink *link, uint64_t usec);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_varlink_set_relative_timeout()</b> sets the relative timeout in µs to enforce on Varlink method calls. A default time-out of 45s (currently) applies, which may be changed with this call. Set to <b>UINT64_MAX</b> to disable the time-out, and to 0 to revert to revert back to the default time-out. The time-out begins whenever a method call is started, and if no response is received by the time the time-out elapses a synthetic <b>io.systemd.TimedOut</b> error is raised as client-generated reply to the method call.</p>
<p>This call is particularly useful for method calls issued via <b>sd_varlink_observe()</b> that shall remain open continuously for a long time.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_varlink_set_relative_timeout()</b> returns a non-negative integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>An argument is invalid.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_varlink_set_relative_timeout()</b> was added in version 257.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-varlink</b>(3)</p>
