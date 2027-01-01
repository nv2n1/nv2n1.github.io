---
title: "witness(4)"
name: "witness"
section: "4"
letter: "w"
url: "/docs/linux/man/4-witness/"
description: "witness – lock validation facility"
---

<p><code>witness</code> – lock validation facility</p> <h2>SYNOPSIS</h2>
<pre><code>options WITNESS
options WITNESS_COUNT
options WITNESS_KDB
options WITNESS_NO_VNODE
options WITNESS_SKIPSPIN</code></pre><h2>DESCRIPTION</h2>
<p>The <code>witness</code> module keeps track of the locks acquired and released by each thread. It also keeps track of the order in which locks are acquired with respect to each other. Each time a lock is acquired, <code>witness</code> uses these two lists to verify that a lock is not being acquired in the wrong order. If a lock order violation is detected, then a message is output to the kernel console or log detailing the locks involved and the locations in question. Witness can also be configured to drop into the kernel debugger when an order violation occurs.</p>
<p>The <code>witness</code> code also checks various other conditions such as verifying that one does not recurse on a non-recursive lock, or attempt an upgrade on a shared lock held by another thread. If any of these checks fail, then the kernel will panic.</p>
<p>The <code>WITNESS_COUNT</code> kernel option controls the maximum number of <code>witness</code> entries that are tracked in the kernel. The maximum number of entries can be queried via the <var>debug.witness.count</var> sysctl. It can also be set from the loader(8) via the <var>debug.witness.count</var> environment variable.</p>
<p>The <code>WITNESS_NO_VNODE</code> kernel option tells <code>witness</code> to ignore locking issues between vnode(9) objects.</p>
<p>The flag that controls whether or not the kernel debugger is entered when a lock order violation is detected can be set in a variety of ways. By default, the flag is off, but if the <code>WITNESS_KDB</code> kernel option is specified, then the flag will default to on. It can also be set from the loader(8) via the <var>debug.witness.kdb</var> environment variable or after the kernel has booted via the <var>debug.witness.kdb</var> sysctl. If the flag is set to zero, then the debugger will not be entered. If the flag is non-zero, then the debugger will be entered.</p>
<p>The <code>witness</code> code can also be configured to skip all checks on spin mutexes. By default, this flag defaults to off, but it can be turned on by specifying the <code>WITNESS_SKIPSPIN</code> kernel option. The flag can also be set via the loader(8) environment variable <var>debug.witness.skipspin</var>. If the variable is set to a non-zero value, then spin mutexes are skipped. Once the kernel has booted, the status of this flag can be examined but not set via the read-only sysctl <var>debug.witness.skipspin</var>.</p>
<p>The sysctl <var>debug.witness.watch</var> specifies the level of witness involvement in the system. A value of 1 specifies that witness is enabled. A value of 0 specifies that witness is disabled, but that can be enabled again. This will maintain a small amount of overhead in the system. A value of -1 specifies that witness is disabled permanently and cannot be enabled again. The sysctl <var>debug.witness.watch</var> can be set via loader(8).</p>
<p>The sysctl <var>debug.witness.output_channel</var> specifies the output channel used to display warnings emitted by <code>witness</code>. The possible values are ‘<code>console</code>’, indicating that warnings are to be printed to the system console, ‘<code>log</code>’, indicating that warnings are to be logged via log(9), and ‘<code>none</code>’. This sysctl can be set via loader(8).</p>
<p>The <code>witness</code> code also provides three extra ddb(4) commands if both <code>witness</code> and ddb(4) are compiled into the kernel:</p>
<dl> 
<dt><code>show locks</code> [thread]</dt> 
<dd>Outputs the list of locks held by a thread to the kernel console along with the filename and line number at which each lock was last acquired by the thread. The optional <var>thread</var> argument may be either a TID, PID, or pointer to a thread structure. If <var>thread</var> is not specified, then the locks held by the current thread are displayed.</dd> 
<dt><code>show all locks</code></dt> 
<dd>Outputs the list of locks held by all threads in the system to the kernel console.</dd> 
<dt><code>show witness</code></dt> 
<dd>Dump the current order list to the kernel console. The code first displays the lock order tree for all of the sleep locks. Then it displays the lock order tree for all of the spin locks. Finally, it displays a list of locks that have not yet been acquired.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ddb(4), loader(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8), mutex(9)</p> <h2>HISTORY</h2>
<p>The <code>witness</code> code first appeared in BSD/OS 5.0 and was imported from there into FreeBSD 5.0.</p>
