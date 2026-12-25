---
title: "sd_journal_get_usage(3)"
name: "sd_journal_get_usage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_journal_get_usage/"
description: "sd_journal_get_usage – Journal disk usage"
---

<p>sd_journal_get_usage – Journal disk usage</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-journal.h&gt;
int sd_journal_get_usage(sd_journal *j,
    uint64_t *bytes);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_journal_get_usage()</b> determines the total disk space currently used by journal files (in bytes). If <b>SD_JOURNAL_LOCAL_ONLY</b> was passed when opening the journal, this value will only reflect the size of journal files of the local host, otherwise of all hosts.</p> <h2>RETURN VALUE</h2>
<p><b>sd_journal_get_usage()</b> returns 0 on success or a negative errno-style error code.</p> <h2>NOTES</h2>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p> <h2>HISTORY</h2>
<p><b>sd_journal_get_usage()</b> was added in version 190.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_open/">sd_journal_open</a></b>(3)</p>
