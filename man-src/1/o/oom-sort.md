---
title: "oom-sort(1)"
name: "oom-sort"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oom-sort/"
description: "oom-sort – sort processes by oom_score"
---

<p>oom-sort – sort processes by oom_score</p> <h2>SYNOPSIS</h2>
<pre><code>oom-sort [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>oom-sort is script that sorts tasks by oom_score by default. oom-sort is part of nohang package.</p> <h2>OPTIONS</h2> <h3>-h, --help</h3>
<p>show this help message and exit</p> <h3>--num NUM, -n NUM</h3>
<p>max number of lines; default: 99999</p> <h3>--len LEN, -l LEN</h3>
<p>max cmdline length; default: 99999</p> <h3>--sort SORT, -s SORT</h3>
<p>sort by unit; available units: oom_score, oom_score_adj, UID, PID, Name, VmRSS, VmSwap, cmdline (optional); default unit: oom_score</p> <h2>REPORTING BUGS</h2>
<p>Please ask any questions and report bugs at &lt;https://github.com/hakavlad/nohang/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Written by Alexey Avramov &lt;hakavlad@gmail.com&gt;.</p> <h2>HOMEPAGE</h2>
<p>Homepage is &lt;https://github.com/hakavlad/nohang&gt;.</p> <h2>SEE ALSO</h2>
<p>psi-top(1), psi2log(1), nohang(8)</p>
