---
title: "oomctl(1)"
name: "oomctl"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oomctl/"
description: "oomctl – Analyze the state stored in systemd-oomd"
---

<p>oomctl – Analyze the state stored in <b>systemd-oomd</b></p> <h2>SYNOPSIS</h2>
<pre><code>oomctl [OPTIONS...] {COMMAND}</code></pre><h2>DESCRIPTION</h2>
<p><b>oomctl</b> may be used to get information about the various contexts read in by the <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) userspace out-of-memory (OOM) killer, <b>systemd-oomd</b>(8).</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p>
<p><b>dump</b></p>
<p>Show the current state of the cgroups and system contexts stored by <b>systemd-oomd</b>.</p><p>Added in version 247.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-oomd.service</b>(8), <b>oomd.conf</b>(5)</p>
