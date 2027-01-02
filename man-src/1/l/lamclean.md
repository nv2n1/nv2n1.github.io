---
title: "lamclean(1)"
name: "lamclean"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lamclean/"
description: "lamclean – Attempt to clean entire LAM system."
---

<p>lamclean – Attempt to clean entire LAM system.</p> <h2>SYNOPSIS</h2>
<pre><code>lamclean [-hv]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print the command help menu.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>lamclean</i> command attempts to remove all user processes and messages from all nodes. It also de-allocates all user allocated resources and cancels all user process registrations. This happens by invoking many different remote services which have previously been invoked individually by several other commands. These commands should still be used when partial selective removal of user presence is desired. Otherwise, <i>lamclean</i> is a quick and convenient way of starting over after a bad application run without rebooting the system.</p>
<p><i>lamclean</i> takes the following actions on the following system processes on all nodes:</p>
<dl> 
<dt>kenyad</dt> 
<dd>The LAM SIGUDIE signal (terminate) is sent to all user processes. See doom(1).</dd> 
<dt>bufferd</dt> 
<dd>The entire daemon is reset to its initial state after booting. See sweep(1).</dd> 
<dt>filed</dt> 
<dd>All user file descriptors are closed. See fctl(1).</dd> 
<dt>traced</dt> 
<dd>All traces are removed. See lamtrace(1).</dd>
</dl>
<p><i>lamclean</i> will not succeed if any of the nodes are unreachable due to catastrophic failure or maximum buffer overflow with link jamming. If <i>lamclean</i> does not return, use lamwipe(1) and lamboot(1) to restart the multicomputer.</p> <h2>SEE ALSO</h2>
<p>lamboot(1), lamwipe(1), sweep(1), doom(1), fctl(1), lamtrace(1)</p>
