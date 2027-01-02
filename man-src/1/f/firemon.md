---
title: "firemon(1)"
name: "firemon"
section: "1"
letter: "f"
url: "/docs/linux/man/1-firemon/"
description: "Firemon – Monitoring program for processes started in a Firejail sandbox."
---

<p>Firemon – Monitoring program for processes started in a Firejail sandbox.</p> <h2>SYNOPSIS</h2>
<pre><code>firemon [OPTIONS] [PID]</code></pre><h2>DESCRIPTION</h2>
<p>Firemon monitors programs started in a Firejail sandbox. Without a PID specified, all processes started by Firejail are monitored. Descendants of these processes are also being monitored. On Grsecurity systems only root user can run this program.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--apparmor</b></dt> 
<dd>Print AppArmor confinement status for each sandbox.</dd> 
<dt><b>--arp</b></dt> 
<dd>Print ARP table for each sandbox.</dd> 
<dt><b>--caps</b></dt> 
<dd>Print capabilities configuration for each sandbox.</dd> 
<dt><b>--cpu</b></dt> 
<dd>Print CPU affinity for each sandbox.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print debug messages</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Print options end exit.</dd> 
<dt><b>--list</b></dt> 
<dd>List all sandboxes.</dd> 
<dt><b>--name=name</b></dt> 
<dd>Print information only about named sandbox.</dd> 
<dt><b>--netstats</b></dt> 
<dd>Monitor network statistics for sandboxes creating a new network namespace.</dd> 
<dt><b>--route</b></dt> 
<dd>Print route table for each sandbox.</dd> 
<dt><b>--seccomp</b></dt> 
<dd>Print seccomp configuration for each sandbox. Several other firejail features such as memory-deny-write-execute, protocol and restrict-namespaces are implemented as seccomp filters. This option will show the global seccomp setting inside the kernel.</dd> 
<dt><b>--top</b></dt> 
<dd>Monitor the most CPU-intensive sandboxes. This command is similar to the regular UNIX top command, however it applies only to sandboxes.</dd> 
<dt><b>--tree</b></dt> 
<dd>Print a tree of all sandboxed processes.</dd> 
<dt><b>--version</b></dt> 
<dd>Print program version and exit.</dd> 
<dt><b>--wrap</b></dt> 
<dd>Enable line wrapping in terminals. By default the lines are trimmed.</dd> 
<dt><b>--x11</b></dt> 
<dd>Print X11 display number.  </dd>
</dl>
<p>The format for each listed sandbox entry is as follows:</p>
<p>	PID:USER:Sandbox Name:Command</p>
<p>Listed below are the available fields (columns) in various firemon commands in alphabetical order:</p>

<dl> 
<dt>Command</dt> 
<dd>Command used to start the sandbox.</dd> 
<dt>CPU%</dt> 
<dd>CPU usage, the sandbox share of the elapsed CPU time since the last screen update</dd> 
<dt>PID</dt> 
<dd>Unique process ID for the task controlling the sandbox.</dd> 
<dt>Prcs</dt> 
<dd>Number of processes running in sandbox, including the controlling process.</dd> 
<dt>RES</dt> 
<dd>Resident Memory Size (KiB), sandbox non-swapped physical memory. It is a sum of the RES values for all processes running in the sandbox.</dd> 
<dt>Sandbox Name</dt> 
<dd>The name of the sandbox, if any.</dd> 
<dt>SHR</dt> 
<dd>Shared Memory Size (KiB), it reflects memory shared with other processes. It is a sum of the SHR values for all processes running in the sandbox, including the controlling process.</dd> 
<dt>Uptime</dt> 
<dd>Sandbox running time in hours:minutes:seconds format.</dd> 
<dt>USER</dt> 
<dd>The owner of the sandbox.  </dd>
</dl> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Homepage: <a href="https://firejail.wordpress.com">https://firejail.wordpress.com</a></p> <h2>SEE ALSO</h2>
<p><b>firejail</b>(1), <b>firecfg</b>(1), <b>firejail-profile</b>(5), <b>firejail-login</b>(5), <b>firejail-users</b>(5), <b>jailcheck</b>(1)</p>
