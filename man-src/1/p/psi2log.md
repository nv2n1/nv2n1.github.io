---
title: "psi2log(1)"
name: "psi2log"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psi2log/"
description: "psi2log – PSI metrics monitor and logger"
---

<p>psi2log – PSI metrics monitor and logger</p> <h2>SYNOPSIS</h2>
<pre><code>psi2log [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>psi2log is a CLI tool that can check and log PSI metrics from specified target. psi2log is part of nohang package.</p> <h2>OPTIONS</h2> <h3>-h, --help</h3>
<p>show this help message and exit</p> <h3>-t TARGET, --target TARGET</h3>
<p>target (cgroup_v2 or SYTSTEM_WIDE)</p> <h3>-i INTERVAL, --interval INTERVAL</h3>
<p>interval in sec</p> <h3>-l LOG, --log LOG</h3>
<p>path to log file</p> <h3>-m MODE, --mode MODE</h3>
<p>mode (0, 1 or 2)</p> <h3>-s SUPPRESS_OUTPUT, --suppress-output SUPPRESS_OUTPUT</h3>
<p>suppress output</p> <h2>EXAMPLES</h2>
<p>$ psi2log</p>
<p>$ psi2log --mode 2</p>
<p>$ psi2log --target /user.slice --interval 1.5 --log psi.log</p> <h2>SIGNALS</h2>
<p>Sending SIGTERM, SIGINT, SIGQUIT or SIGHUP signals to the psi2log process causes it displays peak values and exits..</p> <h2>REPORTING BUGS</h2>
<p>Please ask any questions and report bugs at &lt;https://github.com/hakavlad/nohang/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Written by Alexey Avramov &lt;hakavlad@gmail.com&gt;.</p> <h2>HOMEPAGE</h2>
<p>Homepage is &lt;https://github.com/hakavlad/nohang&gt;.</p> <h2>SEE ALSO</h2>
<p>oom-sort(1), psi-top(1), nohang(8)</p>
