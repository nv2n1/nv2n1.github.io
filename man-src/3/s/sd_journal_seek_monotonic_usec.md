---
title: "sd_journal_seek_monotonic_usec(3)"
name: "sd_journal_seek_monotonic_usec"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_journal_seek_monotonic_usec/"
description: "sd_journal_seek_head, sd_journal_seek_tail, sd_journal_seek_monotonic_usec, sd_journal_seek_realtime_usec, sd_journal_seek_cursor – Seek to a position in the journal"
---

<p>sd_journal_seek_head, sd_journal_seek_tail, sd_journal_seek_monotonic_usec, sd_journal_seek_realtime_usec, sd_journal_seek_cursor – Seek to a position in the journal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-journal.h&gt;
int
    sd_journal_seek_head(sd_journal *j);
int
    sd_journal_seek_tail(sd_journal *j);
int
    sd_journal_seek_monotonic_usec(sd_journal *j,
    sd_id128_t boot_id,
    uint64_t usec);
int
    sd_journal_seek_realtime_usec(sd_journal *j,
    uint64_t usec);
int
    sd_journal_seek_cursor(sd_journal *j,
    const char *cursor);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_journal_seek_head()</b> seeks to the beginning of the journal, i.e. to the position before the oldest available entry.</p>
<p>Similarly, <b>sd_journal_seek_tail()</b> may be used to seek to the end of the journal, i.e. the position after the most recent available entry.</p>
<p><b>sd_journal_seek_monotonic_usec()</b> seeks to a position with the specified monotonic timestamp, i.e. <b>CLOCK_MONOTONIC</b>. Since monotonic time restarts on every reboot a boot ID needs to be specified as well.</p>
<p><b>sd_journal_seek_realtime_usec()</b> seeks to a position with the specified realtime (wallclock) timestamp, i.e. <b>CLOCK_REALTIME</b>. Note that the realtime clock is not necessarily monotonic. If a realtime timestamp is ambiguous, it is not defined which position is sought to.</p>
<p><b>sd_journal_seek_cursor()</b> seeks to the position at the specified cursor string. For details on cursors, see <b><a href="/docs/linux/man/3-sd_journal_get_cursor/">sd_journal_get_cursor</a></b>(3). If no entry matching the specified cursor is found the call will seek to the next closest entry (in terms of time) instead.</p>
<p>Note that these calls do not actually make any entry the new current entry, this needs to be done in a separate step with a subsequent <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3) invocation (or a similar call). Only then, entry data may be retrieved via <b><a href="/docs/linux/man/3-sd_journal_get_data/">sd_journal_get_data</a></b>(3) or an entry cursor be retrieved via <b><a href="/docs/linux/man/3-sd_journal_get_cursor/">sd_journal_get_cursor</a></b>(3). If no entry exists that matches exactly the specified seek address, the next closest is sought to. If <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3) is used, the closest following entry will be sought to, if <b><a href="/docs/linux/man/3-sd_journal_previous/">sd_journal_previous</a></b>(3) is used the closest preceding entry is sought to.</p>
<p>After the seek is done, and <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3) or a similar call has been made, <b><a href="/docs/linux/man/3-sd_journal_test_cursor/">sd_journal_test_cursor</a></b>(3) may be used to verify whether the newly selected entry actually matches the cursor.</p> <h2>RETURN VALUE</h2>
<p>The functions return 0 on success or a negative errno-style error code.</p> <h2>NOTES</h2>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p> <h2>HISTORY</h2>
<p><b>sd_journal_seek_head()</b>, <b>sd_journal_seek_tail()</b>, <b>sd_journal_seek_monotonic_usec()</b>, <b>sd_journal_seek_realtime_usec()</b>, and <b>sd_journal_seek_cursor()</b> were added in version 187.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_open/">sd_journal_open</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_next/">sd_journal_next</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_get_data/">sd_journal_get_data</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_get_cursor/">sd_journal_get_cursor</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_get_realtime_usec/">sd_journal_get_realtime_usec</a></b>(3)</p>
