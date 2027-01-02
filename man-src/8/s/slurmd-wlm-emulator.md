---
title: "slurmd-wlm-emulator(8)"
name: "slurmd-wlm-emulator"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slurmd-wlm-emulator/"
description: "slurmd – The compute node daemon for Slurm."
---

<p>slurmd – The compute node daemon for Slurm.</p>
 <h2>SYNOPSIS</h2>
<pre><code>slurmd [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>slurmd</b> is the compute node daemon of Slurm. It monitors all tasks running on the compute node , accepts work (tasks), launches tasks, and kills running tasks upon request.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--authinfo</b></dt> 
<dd>Used with configless to set an alternate AuthInfo parameter to be used to establish communication with slurmctld before the configuration file has been retrieved. (E.g., to specify an alternate MUNGE socket location.)</dd>
</dl>
<dl> 
<dt><b>-b</b></dt> 
<dd>Report node rebooted when daemon restarted. Used for testing purposes.</dd>
</dl>
<dl> 
<dt><b>-c</b></dt> 
<dd>Clear system locks as needed. This may be required if <b>slurmd</b> terminated abnormally.</dd>
</dl>
<dl> 
<dt><b>-C</b></dt> 
<dd>Print the actual hardware configuration (not the configuration from the slurm.conf file) and exit. The format of output is the same as used in <b>slurm.conf</b> to describe a node's configuration plus its uptime. You may use <b>--parameters</b> to specify options such as 'l3cache_as_socket' which may alter the reported node topology.</dd>
</dl>
<dl> 
<dt><b>--ca-cert-file &lt;file&gt;</b></dt> 
<dd>Absolute path to CA certificate used for fetching configuration when running configless in a TLS enabled cluster.</dd>
</dl>
<dl> 
<dt><b>--conf &lt;node parameters&gt;</b></dt> 
<dd>Used in conjunction with the <b>-Z</b> option. Used to override or define additional parameters of a dynamic node using the same syntax and parameters used to define nodes in the slurm.conf. Specifying any of <b>CPUs</b>, <b>Boards</b>, <b>SocketsPerBoard</b>, <b>CoresPerSocket</b> or <b>ThreadsPerCore</b> will override the defaults defined by the <b>-C</b> option. <b>NodeName</b> and <b>Port</b> are not supported. This can also be used to specify a cloud node's topology, in which case the <b>-Z</b> flag should not be used (e.g., --conf=&quot;topology=topo-switch:s1&quot;) <p>For example if <i>slurmd -C</i> reports</p> <pre>NodeName=node1 CPUs=16 Boards=1 SocketsPerBoard=1 CoresPerSocket=8 ThreadsPerCore=2 RealMemory=31848</pre> <p>the following --conf specifications will generate the corresponding node definitions:</p> <pre>--conf &quot;Gres=gpu:2&quot;
NodeName=node1 CPUs=16 Boards=1 SocketsPerBoard=1 CoresPerSocket=8 ThreadsPerCore=2 RealMemory=31848 Gres=gpu:2</pre>  <pre>--conf &quot;RealMemory=30000&quot;
NodeName=node1 CPUs=16 Boards=1 SocketsPerBoard=1 CoresPerSocket=8 ThreadsPerCore=2 RealMemory=30000</pre>  <pre>--conf &quot;CPUs=16&quot;
NodeName=node1 CPUs=16 RealMemory=331848</pre>  <pre>--conf &quot;CPUs=16 RealMemory=30000 Gres=gpu:2&quot;
NodeName=node1 CPUs=16 RealMemory=30000 Gres=gpu:2&quot;</pre> <p>GPU detection occurs automatically when:</p> </dd>
</dl> <dl> 
<dt>• <b>--conf</b> does not specify any GPU GRES</dt> 
 
<dt>• <b>gres.conf</b> does not contain any explicit GPU GRES records for the node</dt> 
 
<dt>• <b>gres.conf</b> does not contain <b>AutoDetect=off</b></dt> 

</dl> <p>If <b>AutoDetect</b> in <b>gres.conf</b> specifies a particular detection mechanism (e.g., <b>NVML</b>, <b>NVIDIA</b>, <b>RSMI</b>, <b>oneAPI</b>, <b>NRT</b>), it will use that mechanism to try to detect a GPU. If no <b>AutoDetect</b> is specified, the slurmd defaults to the <b>full</b> GPU detection method.</p>
<p>The following shows GPU autodetection behavior for a node with 2 local A100 GPUs:</p>
<p>no --conf, no AutoDetect in gres.conf:</p>
<pre>NodeName=node1 CPUs=16 Boards=1 SocketsPerBoard=1 CoresPerSocket=8 ThreadsPerCore=2 RealMemory=31848 Gres=gpu:a100:2</pre>
<p>--conf &quot;Gres=tmpfs:1000&quot;, no AutoDetect in gres.conf:</p>
<pre>NodeName=node1 CPUs=16 Boards=1 SocketsPerBoard=1 CoresPerSocket=8 ThreadsPerCore=2 RealMemory=31848 Gres=tmpfs:1000,gpu:a100:2</pre>
<p>--conf &quot;Gres=tmpfs:1000&quot;, AutoDetect=nvml in gres.conf:</p>
<pre>NodeName=node1 CPUs=16 Boards=1 SocketsPerBoard=1 CoresPerSocket=8 ThreadsPerCore=2 RealMemory=31848 Gres=tmpfs:1000,gpu:a100:2</pre>
<p>--conf &quot;Gres=tmpfs:1000&quot;, AutoDetect=off in gres.conf:</p>
<pre>NodeName=node1 CPUs=16 Boards=1 SocketsPerBoard=1 CoresPerSocket=8 ThreadsPerCore=2 RealMemory=31848 Gres=tmpfs:1000</pre>
<dl> 
 

</dl>
<dl> 
<dt><b>--conf-server &lt;host|ip address&gt;[:&lt;port&gt;]</b></dt> 
<dd>Comma-separated list of controllers, the first being the primary slurmctld. A port can (optionally) be specified for each controller. These hosts are where the slurmd will fetch the configuration from when running in &quot;configless&quot; mode. <b>NOTE</b>: If specifying an IPv6 address, wrap the &lt;ip address&gt; in [] to distinguish the address from the port. This is required even if no port is specified.</dd>
</dl>
<dl> 
<dt><b>-d &lt;file&gt;</b></dt> 
<dd>Specify the fully qualified pathname to the <b>slurmstepd</b> program to be used for shepherding user job steps. This can be useful for testing purposes.</dd>
</dl>
<dl> 
<dt><b>-D</b></dt> 
<dd>Run <b>slurmd</b> in the foreground with logging copied to stderr.</dd>
</dl>
<dl> 
<dt><b>--extra &lt;arbitrary string&gt;</b></dt> 
<dd>Set &quot;extra&quot; data on node startup. If this is a json string and <b>SchedulerParameters=extra_constraints</b> is set in slurm.conf, then jobs may use the --extra option to filter based on this &quot;extra&quot; data.</dd>
</dl>
<dl> 
<dt><b>-f &lt;file&gt;</b></dt> 
<dd>Read configuration from the specified file. See <b>NOTES</b> below.</dd>
</dl>
<dl> 
<dt><b>-F[feature]</b></dt> 
<dd>Start this node as a Dynamic Future node. It will try to match a node definition with a state of <b>FUTURE</b>, optionally using the specified feature to match the node definition.</dd>
</dl>
<dl> 
<dt><b>-G</b></dt> 
<dd>Print Generic RESource (GRES) configuration (based upon slurm.conf GRES merged with gres.conf contents for this node) and exit.</dd>
</dl>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief summary of command options.</dd>
</dl>
<dl> 
<dt><b>--instance-id &lt;cloud instance id&gt;</b></dt> 
<dd>Set cloud instance ID on node startup.</dd>
</dl>
<dl> 
<dt><b>--instance-type &lt;cloud instance type&gt;</b></dt> 
<dd>Set cloud instance type on node startup.</dd>
</dl>
<dl> 
<dt><b>-L &lt;file&gt;</b></dt> 
<dd>Write log messages to the specified file.</dd>
</dl>
<dl> 
<dt><b>-M</b></dt> 
<dd>Lock slurmd pages into system memory using mlockall (2) to disable paging of the slurmd process. This may help in cases where nodes are marked DOWN during periods of heavy swap activity. If the mlockall (2) system call is not available, an error will be printed to the log and slurmd will continue as normal. <p>It is suggested to set <b>LaunchParameters=slurmstepd_memlock</b> in <b>slurm.conf</b>(5) when setting <b>-M</b>.</p> </dd>
</dl>
<dl> 
<dt><b>-n &lt;value&gt;</b></dt> 
<dd>Set the daemon's nice value to the specified value, typically a negative number. Also note the <b>PropagatePrioProcess</b> configuration parameter.</dd>
</dl>
<dl> 
<dt><b>-N &lt;nodename&gt;</b></dt> 
<dd>Run the daemon with the given nodename. Used to emulate a larger system with more than one slurmd daemon per node. Requires that Slurm be built using the --enable-multiple-slurmd configure option.</dd>
</dl>
<dl> 
<dt><b>--parameters &lt;slurmd parameters&gt;</b></dt> 
<dd>Allows for temporary node-specific changes to SlurmdParameters. Can be used alongside <b>-C</b> to specify options such as 'l3cache_as_socket' which may alter the reported node topology. These parameters are appended to any node-specific Parameters defined in slurm.conf.</dd>
</dl>
<dl> 
<dt><b>-s</b></dt> 
<dd>Change working directory of slurmd to SlurmdLogFile path if possible, or to SlurmdSpoolDir otherwise. If both of them fail it will fallback to /var/tmp.</dd>
</dl>
<dl> 
<dt><b>--systemd</b></dt> 
<dd>Use when starting the daemon with systemd. This will allow slurmd to notify systemd of the new PID when using 'scontrol reconfigure'.</dd>
</dl>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose operation. Multiple -v's increase verbosity.</dd>
</dl>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl>
<dl> 
<dt><b>-Z</b></dt> 
<dd>Start this node as a Dynamic Normal node. If no <b>--conf</b> is specified, then the slurmd will register with the same hardware configuration (except GRES) as defined by the <b>-C</b> option.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables can be used to override settings compiled into slurmd.</p>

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
<dd>Specify debug flags for slurmd to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
</dl> <h2>HTTP server</h2>
<p>Unless disabled via <i>CommunicationParameters=disable_http</i> in <b>slurm.conf</b>, <b>slurmd</b> will accept incoming HTTP/1.1 compliant requests to any socket listening as configured by <b>SlurmdPort</b> in <b>slurm.conf</b>. Authentication of HTTP requests is not supported. TLS wrapping optionally supported without requiring <b>TLSType</b> in <b>slurm.conf</b>. The following endpoints are currently supported:</p>

<dl> 
<dt><b>GET /</b></dt> 
<dd>Get list of endpoints.</dd>
</dl>
<dl> 
<dt><b>GET /healthz</b></dt> 
<dd>Test if <b>slurmd</b> loaded successfully.</dd>
</dl>
<dl> 
<dt><b>GET /livez</b></dt> 
<dd>Test if <b>slurmd</b> loaded successfully.</dd>
</dl>
<dl> 
<dt><b>GET /readyz</b>[<b>?verbose</b>]</dt> 
<dd>Test if <b>slurmd</b> is ready to accept incoming RPCs. Adding the <b>verbose</b> query parameter will result in a verbose output of each probe in the response.</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGTERM SIGINT SIGQUIT</b></dt> 
<dd><b>slurmd</b> will shutdown cleanly.</dd>
</dl>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Reloads the slurm configuration files, similar to 'scontrol reconfigure'.</dd>
</dl>
<dl> 
<dt><b>SIGUSR2</b></dt> 
<dd>Reread the log level from the configs, and then reopen the log file. This should be used when setting up <b><a href="/docs/linux/man/8-logrotate/">logrotate</a></b>(8).</dd>
</dl>
<dl> 
<dt><b>SIGPIPE</b></dt> 
<dd>This signal is explicitly ignored.</dd>
</dl> <h2>CORE FILE LOCATION</h2>
<p>If slurmd is started with the <b>-D</b> option then the core file will be written to the current working directory. Otherwise if <b>SlurmdLogFile</b> is a fully qualified path name (starting with a slash), the core file will be written to the same directory as the log file. Otherwise the core file will be written to the <b>SlurmdSpoolDir</b> directory, or &quot;/var/tmp/&quot; as a last resort. If none of the above directories can be written, no core file will be produced.</p>
 <h2>NOTES</h2>
<p>It may be useful to experiment with different <b>slurmd</b> specific configuration parameters using a distinct configuration file (e.g. timeouts). However, this special configuration file will not be used by the <b>slurmctld</b> daemon or the Slurm programs, unless you specifically tell each of them to use it. If you desire changing communication ports, the location of the temporary file system, or other parameters used by other Slurm components, change the common configuration file, <b>slurm.conf</b>.</p>
<p>If you are using configless mode with a login node that runs a lot of client commands, you may consider running <b>slurmd</b> on that machine so it can manage a cached version of the configuration files. Otherwise, each client command will use the DNS record to contact the controller and get the configuration information, which could place additional load on the controller.</p>
 <h2>COPYING</h2>
<p>Copyright (C) 2002-2007 The Regents of the University of California. Copyright (C) 2008-2010 Lawrence Livermore National Security. Copyright (C) 2010-2022 SchedMD LLC. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER).</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>FILES</h2>
<p>/etc/slurm.conf</p>
 <h2>SEE ALSO</h2>
<p><b>slurm.conf</b>(5), <b>slurmctld</b>(8)</p>
