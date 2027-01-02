---
title: "slurmctld-wlm-emulator(8)"
name: "slurmctld-wlm-emulator"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slurmctld-wlm-emulator/"
description: "slurmctld – The central management daemon of Slurm."
---

<p>slurmctld – The central management daemon of Slurm.</p> <h2>SYNOPSIS</h2>
<pre><code>slurmctld [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>slurmctld</b> is the central management daemon of Slurm. It monitors all other Slurm daemons and resources, accepts work (jobs), and allocates resources to those jobs. Given the critical functionality of <b>slurmctld</b>, there may be a backup server to assume these functions in the event that the primary server fails.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Clear all previous <b>slurmctld</b> state from its last checkpoint. With this option, all jobs, including both running and queued, and all node states, will be deleted. Without this option, previously running jobs will be preserved along with node <i>State</i> of DOWN, DRAINED and DRAINING nodes and the associated <i>Reason</i> field for those nodes. <b>NOTE</b>: It is rare you would ever want to use this in production as all jobs will be killed.</dd>
</dl>
<dl> 
<dt><b>-D</b></dt> 
<dd>Run <b>slurmctld</b> in the foreground with logging copied to stderr. This limits the resilience of 'scontrol reconfigure' and should be avoided in production.</dd>
</dl>
<dl> 
<dt><b>-f &lt;file&gt;</b></dt> 
<dd>Read configuration from the specified file. See <b>NOTES</b> below.</dd>
</dl>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief summary of command options.</dd>
</dl>
<dl> 
<dt><b>-i</b></dt> 
<dd>Ignore errors found while reading in state files on startup. Warning: Use of this option will mean losing the data that wasn't recovered from the state files.</dd>
</dl>
<dl> 
<dt><b>-L &lt;file&gt;</b></dt> 
<dd>Write log messages to the specified file.</dd>
</dl>
<dl> 
<dt><b>-n &lt;value&gt;</b></dt> 
<dd>Set the daemon's nice value to the specified value, typically a negative number.</dd>
</dl>
<dl> 
<dt><b>-r</b></dt> 
<dd>Recover partial state from last checkpoint: jobs and node DOWN/DRAIN state and reason information state. No partition state is recovered. This is the default action.</dd>
</dl>
<dl> 
<dt><b>-R</b></dt> 
<dd>Recover full state from last checkpoint: jobs, node, partition state, and power save settings. Without this option, previously running jobs will be preserved along with node <i>State</i> of DOWN, DRAINED and DRAINING nodes and the associated <i>Reason</i> field for those nodes. No other node or partition state will be preserved.</dd>
</dl>
<dl> 
<dt><b>-s</b></dt> 
<dd>Change working directory of slurmctld to SlurmctldLogFile path if possible, or to Slurm's StateSaveLocation otherwise. If both of them fail it will fallback to /var/tmp.</dd>
</dl>
<dl> 
<dt><b>--systemd</b></dt> 
<dd>Use when starting the daemon with systemd. This will allow slurmctld to notify systemd of the new PID when using 'scontrol reconfigure'. <p><b>NOTE</b>: The User and Group options in the slurmctld's systemd unit file need to both specify the SlurmUser.</p> </dd>
</dl>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose operation. Multiple <b>v</b>'s can be specified, with each '<b>v</b>' beyond the first increasing verbosity, up to 6 times (i.e. -vvvvvv).</dd>
</dl>
<dl> 
<dt><b>-V</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables can be used to override settings compiled into slurmctld.</p>

<dl> 
<dt><b>ABORT_ON_FATAL</b></dt> 
<dd>When a fatal error is detected, use abort() instead of exit() to terminate the process. This allows backtraces to be captured without recompiling Slurm.</dd>
</dl>
<dl> 
<dt><b>SLURM_CONF</b></dt> 
<dd>The location of the Slurm configuration file. This is overridden by explicitly naming a configuration file on the command line.</dd>
</dl>
<dl> 
<dt><b>SLURM_DEBUG_FLAGS</b></dt> 
<dd>Specify debug flags for the scheduler to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
</dl> <h2>HTTP server</h2>
<p>Unless disabled via <i>CommunicationParameters=disable_http</i> in <b>slurm.conf</b>, <b>slurmctld</b> will accept incoming HTTP/1.1 compliant requests to any socket listening as configured by <b>SlurmctldPort</b> in <b>slurm.conf</b>. Authentication of HTTP requests is not supported. TLS wrapping optionally supported without requiring <b>TLSType</b> in <b>slurm.conf</b>. The following endpoints are currently supported:</p>

<dl> 
<dt><b>GET /</b></dt> 
<dd>Get list of endpoints.</dd>
</dl>
<dl> 
<dt><b>GET /healthz</b></dt> 
<dd>Test if <b>slurmctld</b> loaded successfully.</dd>
</dl>
<dl> 
<dt><b>GET /livez</b></dt> 
<dd>Test if <b>slurmctld</b> loaded successfully.</dd>
</dl>
<dl> 
<dt><b>GET /readyz</b>[<b>?verbose</b>]</dt> 
<dd>Test if <b>slurmctld</b> is ready to accept incoming RPCs. Adding the <b>verbose</b> query parameter will result in a verbose output of each probe in the response.</dd>
</dl>
<dl> 
<dt><b>GET /metrics/jobs</b></dt> 
<dd>Get job metrics.</dd>
</dl>
<dl> 
<dt><b>GET /metrics/nodes</b></dt> 
<dd>Get node metrics.</dd>
</dl>
<dl> 
<dt><b>GET /metrics/partitions</b></dt> 
<dd>Get partition metrics.</dd>
</dl>
<dl> 
<dt><b>GET /metrics/scheduler</b></dt> 
<dd>Return scheduler metrics.</dd>
</dl>
<dl> 
<dt><b>GET /metrics/jobs-users-accts</b></dt> 
<dd>Return user and account job metrics.</dd>
</dl>
<p>When multiple <b>SlurmctldHost</b> entries are configured, a daemon in standby mode will answer <b>GET /metrics*</b> with HTTP 303 &quot;See Other&quot; with the <b>Location</b> header pointing to the same path and query on the first listed controller. If no such address is available, the response will be HTTP 503 &quot;Service Unavailable&quot; instead of a redirect. See <b>SlurmctldHost</b> in <b>slurm.conf</b>(5).</p>
 <h2>CORE FILE LOCATION</h2>
<p>If slurmctld is started with the <b>-D</b> option then the core file will be written to the current working directory. Otherwise if <b>SlurmctldLogFile</b> is a fully qualified path name (starting with a slash), the core file will be written to the same directory as the log file, provided SlurmUser has write permission on the directory. Otherwise the core file will be written to the <b>StateSaveLocation</b>, or &quot;/var/tmp/&quot; as a last resort. If none of the above directories have write permission for SlurmUser, no core file will be produced.</p>
 <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGTERM SIGINT SIGQUIT</b></dt> 
<dd><b>slurmctld</b> will shutdown cleanly, saving its current state to the state save directory.</dd>
</dl>
<dl> 
<dt><b>SIGABRT</b></dt> 
<dd><b>slurmctld</b> will shutdown cleanly, saving its current state, and perform a core dump.</dd>
</dl>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Reloads the slurm configuration files, similar to 'scontrol reconfigure'.</dd>
</dl>
<dl> 
<dt><b>SIGTSTP</b></dt> 
<dd>Stop the process from a terminal. This also stops slurmscriptd.</dd>
</dl>
<dl> 
<dt><b>SIGUSR2</b></dt> 
<dd>Reread the log level from the configs, and then reopen the log file. This should be used when setting up <b><a href="/docs/linux/man/8-logrotate/">logrotate</a></b>(8).</dd>
</dl>
<dl> 
<dt><b>SIGPROF</b></dt> 
<dd>Logs connection manager state when debug level is at least info.</dd>
</dl>
<dl> 
<dt><b>SIGCHLD SIGUSR1 SIGXCPU SIGPIPE SIGALRM</b></dt> 
<dd>These signals are explicitly ignored.</dd>
</dl> <h2>NOTES</h2>
<p>It may be useful to experiment with different <b>slurmctld</b> specific configuration parameters using a distinct configuration file (e.g. timeouts). However, this special configuration file will not be used by the <b>slurmd</b> daemon or the Slurm programs, unless you specifically tell each of them to use it. If you desire changing communication ports, the location of the temporary file system, or other parameters used by other Slurm components, change the common configuration file, <b>slurm.conf</b>.</p>
 <h2>COPYING</h2>
<p>Copyright (C) 2002-2007 The Regents of the University of California. Copyright (C) 2008-2010 Lawrence Livermore National Security. Copyright (C) 2010-2022 SchedMD LLC. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). CODE-OCEC-09-009. All rights reserved.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>slurm.conf</b>(5), <b>slurmd</b>(8)</p>
