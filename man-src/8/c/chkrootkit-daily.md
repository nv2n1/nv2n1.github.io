---
title: "chkrootkit-daily(8)"
name: "chkrootkit-daily"
section: "8"
letter: "c"
url: "/docs/linux/man/8-chkrootkit-daily/"
description: "chkrootkit-daily – Run chkrootkit and report results"
---

<p>chkrootkit-daily – Run chkrootkit and report results</p>
 <h2>SYNOPSIS</h2>
<pre><code>chkrootkit-daily</code></pre><h2>DESCRIPTION</h2>
<p><b>chkrootkit-daily</b> runs <b>chkrootkit</b>(8) and emails the results. It is intended to be run by the <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) timer or as a <b>cron</b>(1) job every day.</p>
 <h2>CONFIGURATION</h2>
<p>All options are set and documented in <b>/etc/chkrootkit/chkrootkit.conf</b>.</p>
 <h2>AUTHOR</h2>
<p><b>chkrootkit-daily</b> and this manual page were written by Richard Lewis for the Debian project. They may be used by others.</p>
 <h2>SEE ALSO</h2>
<p><b>chkrootkit</b>(8)</p>
