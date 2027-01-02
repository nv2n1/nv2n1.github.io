---
title: "psi-top(1)"
name: "psi-top"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psi-top/"
description: "psi-top – print the PSI metrics values for every cgroup."
---

<p>psi-top – print the PSI metrics values for every cgroup.</p> <h2>SYNOPSIS</h2>
<pre><code>psi-top [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>psi-top is script that prints the PSI metrics values for every cgroup. psi-top is part of nohang package.</p> <h2>OPTIONS</h2> <h3>-h, --help</h3>
<p>show this help message and exit</p> <h3>-m METRICS, --metrics METRICS</h3>
<p>metrics (memory, io or cpu)</p> <h2>EXAMPLES</h2>
<p>$ psi-top</p>
<p>$ psi-top --metrics io</p>
<p>$ psi-top -m cpu</p> <h2>REPORTING BUGS</h2>
<p>Please ask any questions and report bugs at &lt;https://github.com/hakavlad/nohang/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Written by Alexey Avramov &lt;hakavlad@gmail.com&gt;.</p> <h2>HOMEPAGE</h2>
<p>Homepage is &lt;https://github.com/hakavlad/nohang&gt;.</p> <h2>SEE ALSO</h2>
<p>oom-sort(1), psi2log(1), nohang(8)</p>
