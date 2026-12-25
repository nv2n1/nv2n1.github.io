---
title: "sd_journal_get_monotonic_usec(3)"
name: "sd_journal_get_monotonic_usec"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_journal_get_monotonic_usec/"
description: "sd_journal_get_realtime_usec, sd_journal_get_monotonic_usec – Read timestamps from the current journal entry"
---

<p>sd_journal_get_realtime_usec, sd_journal_get_monotonic_usec – Read timestamps from the current journal entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-journal.h&gt;
int
    sd_journal_get_realtime_usec(sd_journal *j,
    uint64_t *usec);
int
    sd_journal_get_monotonic_usec(sd_journal *j,
    uint64_t *usec,
    sd_id128_t *boot_id);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_journal_get_realtime_usec()</b> gets the realtime (wallclock) timestamp of the current journal entry. It takes two arguments: the journal context object and a pointer to a 64-bit unsigned integer to store the timestamp in. The timestamp is in microseconds since the epoch, i.e. <b>CLOCK_REALTIME</b>.</p>
<p><b>sd_journal_get_monotonic_usec()</b> gets the monotonic timestamp of the current journal entry. It takes three arguments: the journal context object, a pointer to a 64-bit unsigned integer to store the timestamp in, as well as a 128-bit ID buffer to store the boot ID of the monotonic timestamp. The timestamp is in microseconds since boot-up of the specific boot, i.e. <b>CLOCK_MONOTONIC</b>. Since the monotonic clock begins new with every reboot, it only defines a well-defined point in time when used together with an identifier identifying the boot. See <b><a href="/docs/linux/man/3-sd_id128_get_boot/">sd_id128_get_boot</a></b>(3) for more information. If the boot ID parameter is passed <b>NULL</b>, the function will fail if the monotonic timestamp of the current entry is not of the current system boot.</p>
<p>Note that these functions will not work before <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3) (or related call) has been called at least once, in order to position the read pointer at a valid entry.</p> <h2>RETURN VALUE</h2>
<p><b>sd_journal_get_realtime_usec()</b> and <b>sd_journal_get_monotonic_usec()</b> returns 0 on success or a negative errno-style error code. If the boot ID parameter was passed <b>NULL</b> and the monotonic timestamp of the current journal entry is not of the current system boot, <b>-ESTALE</b> is returned by <b>sd_journal_get_monotonic_usec()</b>.</p> <h2>NOTES</h2>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p> <h2>HISTORY</h2>
<p><b>sd_journal_get_realtime_usec()</b> and <b>sd_journal_get_monotonic_usec()</b> were added in version 187.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_open/">sd_journal_open</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_get_data/">sd_journal_get_data</a></b>(3), <b>sd_journal_get_seqnum</b>(3), <b><a href="/docs/linux/man/3-sd_id128_get_boot/">sd_id128_get_boot</a></b>(3), <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/3-sd_journal_get_cutoff_realtime_usec/">sd_journal_get_cutoff_realtime_usec</a></b>(3)</p>
