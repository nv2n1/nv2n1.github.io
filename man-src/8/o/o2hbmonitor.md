---
title: "o2hbmonitor(8)"
name: "o2hbmonitor"
section: "8"
letter: "o"
url: "/docs/linux/man/8-o2hbmonitor/"
description: "o2hbmonitor – Monitors disk heartbeat in the O2CB cluster stack"
---

<p>o2hbmonitor – Monitors disk heartbeat in the O2CB cluster stack</p> <h2>SYNOPSIS</h2>
<pre><code>o2hbmonitor [-w percent] [-ivV]</code></pre><h2>DESCRIPTION</h2>
<p><b>o2hbmonitor</b> is a utility to monitor the disk heartbeat in the <b>o2cb</b> cluster stack. It tracks the time elapsed since the last heartbeat and logs messages once it exceeds the warn threshold.</p>
<p>By default, it runs as a daemon and logs messages to the system logger. It can be started at any time and stopped using <b><a href="/docs/linux/man/1-kill/">kill</a>(1)</b>. It does not affect the functioning of the heartbeat thread. It is typically automatically started during cluster online and stopped during cluster offline by the <i>o2cb</i> init script.</p>
<p>This utility expects the <b>debugfs</b> file system to be mounted at <b>/sys/kernel/debug</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b> percent</dt> 
<dd>Warn threshold percent. It is the percentage of the idle threshold. It defaults to 50%.  </dd> 
<dt><b>-i</b></dt> 
<dd>Interactive mode. It works as a daemon by default. This mode is typically only used for debugging.  </dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. It logs messages only to the system logger by default. In this mode it also logs the messages to stdout.  </dd> 
<dt><b>-V</b></dt> 
<dd>Displays version.  </dd>
</dl> <h2>NOTES</h2>
<p>This utility works with Linux kernel <b>2.6.37</b> and later.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-o2cb/">o2cb</a>(7)</b></p>
 <h2>AUTHORS</h2>
<p>Oracle Corporation</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2010, 2012 Oracle. All rights reserved.</p>
