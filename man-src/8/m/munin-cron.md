---
title: "munin-cron(8)"
name: "munin-cron"
section: "8"
letter: "m"
url: "/docs/linux/man/8-munin-cron/"
description: "munin-cron – A program to batch other Munin master programs"
---

<p>munin-cron – A program to batch other Munin master programs</p> <h2>SYNOPSIS</h2>
<pre><code>munin-cron [--options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--service &lt;service&gt;</b></dt> 
<dd>Limit services to &lt;service&gt;. Multiple --service options may be supplied. [unset]</dd> 
<dt><b>--host &lt;host&gt;</b></dt> 
<dd>Limit hosts to &lt;host&gt;. Multiple --host options may be supplied. [unset]</dd> 
<dt><b>--config &lt;file&gt;</b></dt> 
<dd>Use &lt;file&gt; as configuration file. [<i>/etc/munin/munin.conf</i>]</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Munin-cron is a part of the package Munin, which is used in combination with Munin's node. Munin is a group of programs to gather data from Munin's nodes, graph them, create html-pages, and optionally warn Nagios about any off-limit values.</p>
<p>Munin-cron batches all the above tasks by running their respective programs. All parameters are passed directly to the underlying programs, so only use parameters that are understood by all the other programs.</p> <h2>AUTHORS</h2>
<p>Audun Ytterdal and Jimmy Olsen.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002-2008 Audun Ytterdal and Jimmy Olsen / Linpro AS.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<p>This program is released under the GNU General Public License</p>
