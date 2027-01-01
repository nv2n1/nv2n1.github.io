---
title: "syncer(4)"
name: "syncer"
section: "4"
letter: "s"
url: "/docs/linux/man/4-syncer/"
description: "syncer – file system synchronizer kernel process"
---

<p><code>syncer</code> – file system synchronizer kernel process</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>syncer</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>syncer</code> kernel process helps protect the integrity of disk volumes by flushing volatile cached file system data to disk.</p>
<p>The kernel places all vnode(9)'s in a number of queues. The <code>syncer</code> process works through the queues in a round-robin fashion, usually processing one queue per second. For each vnode(9) on that queue, the <code>syncer</code> process forces a write out to disk of its dirty buffers.</p>
<p>The usual delay between the time buffers are dirtied and the time they are synced is controlled by the following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) tunable variables:</p>
<table> <tr> <td><i>Variable</i></td> <td><i>Default</i></td> <td><i>Description</i></td> </tr> <tr> <td><var>kern.filedelay</var></td> <td>30</td> <td>time to delay syncing files</td> </tr> <tr> <td><var>kern.dirdelay</var></td> <td>29</td> <td>time to delay syncing directories</td> </tr> <tr> <td><var>kern.metadelay</var></td> <td>28</td> <td>time to delay syncing metadata</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-sync/">sync</a>(2), <a href="/docs/linux/man/8-fsck/">fsck</a>(8), <a href="/docs/linux/man/8-sync/">sync</a>(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>syncer</code> process is a descendant of the ‘update’ command, which appeared in Version 6 AT&amp;T UNIX, and was usually started by /etc/rc when the system went multi-user. A kernel initiated ‘update’ process first appeared in FreeBSD 2.0.</p> <h2>BUGS</h2>
<p>It is possible on some systems that a <a href="/docs/linux/man/2-sync/">sync</a>(2) occurring simultaneously with a crash may cause file system damage. See <a href="/docs/linux/man/8-fsck/">fsck</a>(8).</p>
