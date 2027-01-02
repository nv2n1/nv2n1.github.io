---
title: "lamhalt(1)"
name: "lamhalt"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lamhalt/"
description: "lamhalt – Shutdown the LAM/MPI run-time environment."
---

<p>lamhalt – Shutdown the LAM/MPI run-time environment.</p> <h2>SYNOPSIS</h2>
<pre><code>lamhalt [-dhHv]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Turn on debugging mode. This implies -v.</dd> 
<dt><b>-h</b></dt> 
<dd>Print the command help menu.</dd> 
<dt><b>-i</b></dt> 
<dd>Return immediately (even before the LAM universe is fully halted); deprecated</dd> 
<dt><b>-H</b></dt> 
<dd>Suppress printing the header message.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>lamhalt</i> tool terminates the LAM software on each of the nodes that were initially booted with <i>lamboot</i> and/or <i>lamgrow</i>. No additional command line arguments are necessary - <i>lamhalt</i> simply sends a message to each remote node telling it to shut down. Each remote node invokes tkill(1) locally to shut down. See tkill(1) for a description of how LAM is terminated on each node.</p>
<p><i>lamhalt</i> may fail if one of the remote nodes has failed, and does not respond to <i>lamhalt</i>'s queries. In this case, the lamwipe(1) command should be used to shut down LAM/MPI. If lamwipe(1) fails, the user can manually invoke tkill(1) on the troubled node. In extreme cases, the user may have to terminate individual LAM processes with <a href="/docs/linux/man/1-kill/">kill</a>(1).</p>
<p>Older versions of <i>lamhalt</i> would return 1-3 seconds before the entire LAM universe was shut down. This caused problems for some LAM users, particularly those who had scripts that invoked <i>lamboot</i> immediately after <i>lamhalt</i>. <i>lamhalt</i> has therefore been changed to wait until the entire LAM universe is down before exiting. This makes the execution of <i>lamhalt</i> take a few seconds (typically less than 5).</p>
<p>For users who want the old <i>lamhalt</i> behavior, use the <i>-i</i> (or &quot;immediate&quot;) switch, which will cause <i>lamhalt to return immediately, likely before the entire LAM</i> universe has been taken down.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>lamhalt -d</dt> 
<dd>Shutdown LAM on the machines and be verbose about its actions.</dd>
</dl> <h2>SEE ALSO</h2>
<p>recon(1), lamboot(1), tkill(1), bhost(5), lam-helpfile(5), lamwipe(1)</p>
