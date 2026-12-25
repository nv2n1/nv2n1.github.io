---
title: "sd_journal_has_persistent_files(3)"
name: "sd_journal_has_persistent_files"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_journal_has_persistent_files/"
description: "sd_journal_has_runtime_files, sd_journal_has_persistent_files – Query availability of runtime or persistent journal files"
---

<p>sd_journal_has_runtime_files, sd_journal_has_persistent_files – Query availability of runtime or persistent journal files</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-journal.h&gt;
int
    sd_journal_has_runtime_files(sd_journal *j);
int
    sd_journal_has_persistent_files(sd_journal *j);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_journal_has_runtime_files()</b> returns a positive value if runtime journal files (present in /run/systemd/journal/) have been found. Otherwise, returns 0.</p>
<p><b>sd_journal_has_persistent_files()</b> returns a positive value if persistent journal files (present in /var/log/journal/) have been found. Otherwise, returns 0.</p> <h2>RETURN VALUE</h2>
<p>Both <b>sd_journal_has_runtime_files()</b> and <b>sd_journal_has_persistent_files()</b> return -EINVAL if their argument is <b>NULL</b>.</p> <h2>NOTES</h2>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p> <h2>HISTORY</h2>
<p><b>sd_journal_has_runtime_files()</b> and <b>sd_journal_has_persistent_files()</b> were added in version 229.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3)</p>
