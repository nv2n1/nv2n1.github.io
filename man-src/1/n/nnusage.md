---
title: "nnusage(1)"
name: "nnusage"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nnusage/"
description: "nnusage – display nn usage statistics"
---

<p>nnusage – display <i>nn</i> usage statistics</p> <h2>SYNOPSIS</h2>
<pre><code>nnusage [ -at ]</code></pre><h2>DESCRIPTION</h2>
<p><b>nnusage</b> will extract the usage entries from the log file and calculate the total usage time for the current user, or for all <i>nn</i> users if -<b>a</b> is specified.</p>
<p>When -<b>t</b> is used with the -<b>a</b> option, <i>nnusage</i> will list the users ordered after the total usage time. Otherwise, the output will be sorted according to user names.</p>
<p>Since it is possible to suspend <i>nn</i>, or leave the terminal while <i>nn</i> is active, <i>nn</i> tries to be intelligent when it calculates the usage time so it will truly report the actual time spent on news reading.</p> <h2>FILES</h2>
<p>.../Log	The log file</p> <h2>SEE ALSO</h2>
<p>nn(1), nncheck(1), nngoback(1), nngrep(1), nntidy(1) <br/> nnacct(1m), nnadmin(1M), nnquery(1M), nnmaster(8)</p> <h2>NOTES</h2>
<p>If <i>nn</i> is compiled with ACCOUNTING turned on, then calls to <i>nnusage</i> are converted into equivalent calls to <i>nnacct</i>.</p>
<p>The <i>nn</i> package must have been compiled with the STATISTICS option turned on to produce the usage entries in the log file.</p>
<p>Only <i>nn</i> sessions longer than 5 minutes are registered in the log file.</p> <h2>AUTHOR</h2>
<p>Kim F. Storm, Texas Instruments A/S, Denmark <br/> E-mail: storm@texas.dk</p>
