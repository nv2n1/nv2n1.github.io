---
title: "sd_id128_randomize(3)"
name: "sd_id128_randomize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_id128_randomize/"
description: "sd_id128_randomize – Generate 128-bit IDs"
---

<p>sd_id128_randomize – Generate 128-bit IDs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-id128.h&gt;
int
    sd_id128_randomize(sd_id128_t *ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_id128_randomize()</b> generates a new randomized 128-bit ID and returns it in <i>ret</i>. Every invocation returns a new randomly generated ID. This uses the <b><a href="/docs/linux/man/2-getrandom/">getrandom</a></b>(2) kernel random number generator.</p>
<p>Note that <b>sd_id128_randomize()</b> always returns a UUID Variant 1 Version 4 compatible ID. It is hence guaranteed that this function will never return the ID consisting of all zero or all one bits (<b>SD_ID128_NULL</b>, <b>SD_ID128_ALLF</b>).</p>
<p>For more information about the &quot;sd_id128_t&quot; type, see <b><a href="/docs/linux/man/3-sd-id128/">sd-id128</a></b>(3).</p>
<p><b><a href="/docs/linux/man/1-systemd-id128/">systemd-id128</a></b>(1)'s <b>new</b> command may be used as a command line front-end for <b>sd_id128_randomize()</b>.</p> <h2>RETURN VALUE</h2>
<p>The call returns 0 on success (in which case <i>ret</i> is filled in), or a negative errno-style error code.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_id128_randomize()</b> was added in version 187.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-id128/">sd-id128</a></b>(3), <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5), <b><a href="/docs/linux/man/2-getrandom/">getrandom</a></b>(2), <b><a href="/docs/linux/man/4-random/">random</a></b>(4), <b><a href="/docs/linux/man/3-sd_id128_get_machine/">sd_id128_get_machine</a></b>(3)</p>
