---
title: "slurmdbd(8)"
name: "slurmdbd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slurmdbd/"
description: "slurmdbd – Slurm Database Daemon."
---

<p>slurmdbd – Slurm Database Daemon.</p>
 <h2>SYNOPSIS</h2>
<pre><code>slurmdbd [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>slurmdbd</b> provides a secure enterprise-wide interface to a database for Slurm. This is particularly useful for archiving accounting records.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b></dt> 
<dd>Run <b>slurmdbd</b> in the foreground with logging copied to stdout.</dd>
</dl>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief summary of command options.</dd>
</dl>
<dl> 
<dt><b>-n &lt;value&gt;</b></dt> 
<dd>Set the daemon's nice value to the specified value, typically a negative number.</dd>
</dl>
<dl> 
<dt><b>-s</b></dt> 
<dd>Change working directory of slurmdbd to LogFile path if possible, or to /var/tmp otherwise.</dd>
</dl>
<dl> 
<dt><b>-u</b></dt> 
<dd>Only display the Slurm Database version and if conversion is needed and exit without taking control. If no conversion is needed 0 is returned, if conversion is needed 1 is returned.</dd>
</dl>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose operation. Multiple <b>v</b>'s can be specified, with each '<b>v</b>' beyond the first increasing verbosity, up to 6 times (i.e. -vvvvvv).</dd>
</dl>
<dl> 
<dt><b>-V</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables can be used to override settings compiled into slurmdbd.</p>

<dl> 
<dt><b>ABORT_ON_FATAL</b></dt> 
<dd>When a fatal error is detected, use abort() instead of exit() to terminate the process. This allows backtraces to be captured without recompiling Slurm.</dd>
</dl> <h2>CORE FILE LOCATION</h2>
<p>If slurmdbd is started with the <b>-D</b> option then the core file will be written to the current working directory. Otherwise if <b>LogFile</b> in &quot;slurmdbd.conf&quot; is a fully qualified path name (starting with a slash), the core file will be written to the same directory as the log file, provided SlurmUser has write permission on the directory. Otherwise the core file will be written to &quot;/var/tmp/&quot; as a last resort. If neither of the above directories have write permission for SlurmUser, no core file will be produced.</p>
 <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGTERM SIGINT SIGQUIT</b></dt> 
<dd><b>slurmdbd</b> will shutdown cleanly, waiting for in-progress rollups to finish.</dd>
</dl>
<dl> 
<dt><b>SIGABRT</b></dt> 
<dd><b>slurmdbd</b> will perform a core dump, then exit. In-progress operations are killed.</dd>
</dl>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Reloads the slurm configuration files, similar to 'scontrol reconfigure'.</dd>
</dl>
<dl> 
<dt><b>SIGTSTP</b></dt> 
<dd>Stop the process from a terminal.</dd>
</dl>
<dl> 
<dt><b>SIGUSR2</b></dt> 
<dd>Reread the log level from the configs, and then reopen the log file. This should be used when setting up <b><a href="/docs/linux/man/8-logrotate/">logrotate</a></b>(8).</dd>
</dl>
<dl> 
<dt><b>SIGCHLD SIGUSR1 SIGXCPU SIGPIPE SIGALRM</b></dt> 
<dd>These signals are explicitly ignored.</dd>
</dl> <h2>NOTES</h2>
<p>It may be useful to experiment with different <b>slurmctld</b> specific configuration parameters using a distinct configuration file (e.g. timeouts). However, this special configuration file will not be used by the <b>slurmd</b> daemon or the Slurm programs, unless you specifically tell each of them to use it. If you desire changing communication ports, the location of the temporary file system, or other parameters used by other Slurm components, change the common configuration file, <b>slurm.conf</b>.</p>
 <h2>COPYING</h2>
<p>Copyright (C) 2008 Lawrence Livermore National Security. Copyright (C) 2010-2022 SchedMD LLC. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). CODE-OCEC-09-009. All rights reserved.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>slurm.conf</b>(5), <b>slurmdbd.conf</b>(5), <b>slurmctld</b>(8)</p>
