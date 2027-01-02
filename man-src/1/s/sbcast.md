---
title: "sbcast(1)"
name: "sbcast"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbcast/"
description: "sbcast – transmit a file to the nodes allocated to a Slurm job."
---

<p>sbcast – transmit a file to the nodes allocated to a Slurm job.</p>
 <h2>SYNOPSIS</h2>
<pre><code>sbcast [-CfFjpstvV] SOURCE DEST</code></pre><h2>DESCRIPTION</h2>
<p><b>sbcast</b> is used to transmit a file to all nodes allocated to the currently active Slurm job. This command should only be executed from within a Slurm batch job or within the shell spawned after a Slurm job's resource allocation. <b>SOURCE</b> is the name of a file on the current node. <b>DEST</b> should be the fully qualified pathname for the file copy to be created on each node. If a fully qualified pathname is not provided, the file will be created in the directory specified in the <b>BcastParameters</b> parameter in the slurm.conf file (if available) otherwise it will be created in the current working directory from which the sbcast command is invoked. <b>DEST</b> should be on a file system local to that node. Note that parallel file systems <i>may</i> provide better performance than <b>sbcast</b> can provide, although performance will vary by file size, degree of parallelism, and network type.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b>, <b>--compress</b>[=<i>library</i>]</dt> 
<dd>Compress the file being transmitted. The optional argument specifies the data compression library to be used. Supported values are &quot;lz4&quot; (default) and &quot;none&quot;. Some compression libraries may be unavailable on some systems. The default compression library (and enabling compression itself) may be set in the slurm.conf file using the BcastParameters option.</dd>
</dl>
<dl> 
<dt><b>--exclude</b>=&lt;<i>NONE</i>|<i>path1</i>,<i>...</i>,<i>pathN</i>&gt;</dt> 
<dd>Comma-separated list of absolute directory paths to be excluded when autodetecting and broadcasting executable shared object dependencies. If the keyword &quot;<i>NONE</i>&quot; is configured, no directory paths will be excluded. The default value is that of slurm.conf <b>BcastExclude</b> and this option overrides it. See also <b>--send-libs</b>.</dd>
</dl>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>If the destination file (and the destination library directory when using <b>--send-libs</b>) already exists, replace it.</dd>
</dl>
<dl> 
<dt><b>-j</b>, <b>--jobid</b>=&lt;<i>jobID</i>[+<i>hetjobOffset</i>].[<i>stepID</i>]&gt;</dt> 
<dd>Specify the job ID to use with optional hetjob offset and/or step ID. A SLUID may also be used in place of a numeric job ID. If run inside an allocation this is unneeded as the job ID will be read from the environment.</dd>
</dl>
<dl> 
<dt><b>-Z</b>, <b>--no-allocation</b></dt> 
<dd>Transmit files to a list of nodes regardless of what jobs they may be running. This can only be done by SlurmUser/root. <p><b>--nodelist</b> must be used with this option.</p> </dd>
</dl>
<dl> 
<dt><b>-w</b>, <b>--nodelist</b>=&lt;<i>node_name_list</i>&gt;</dt> 
<dd>List of hosts to transmit files to. These nodes must be a subset of the targeted job, or the <b>--no-allocation</b> option must be used.</dd>
</dl>
<dl> 
<dt><b>-p</b>, <b>--preserve</b></dt> 
<dd>Preserves modification times, access times, and modes from the original file.</dd>
</dl>
<dl> 
<dt><b>--send-libs</b>[=<i>yes</i>|<i>no</i>]</dt> 
<dd>If set to <i>yes</i> (or no argument), autodetect and broadcast the executable's shared object dependencies to allocated compute nodes. The files are placed in a directory alongside the executable. This overrides the default behavior configured in slurm.conf <b>SbcastParameters send_libs</b>. See also <b>--exclude</b>.</dd>
</dl>
<dl> 
<dt><b>-s</b>, <b>--size</b>=&lt;<i>size</i>&gt;</dt> 
<dd>Specify the block size used for file broadcast. The size can have a suffix of <i>k</i> or <i>m</i> for kilobytes or megabytes respectively (defaults to bytes). This size subject to rounding and range limits to maintain good performance. The default value is the file size or 8MB, whichever is smaller. This value may need to be set on systems with very limited memory.</dd>
</dl>
<dl> 
<dt><b>-t</b>, <b>--timeout</b>=&lt;<i>seconds</i>&gt;</dt> 
<dd>Specify the message timeout in seconds. The default value is <i>MessageTimeout</i> as reported by &quot;scontrol show config&quot;. Setting a higher value may be necessitated by relatively slow I/O performance on the compute node disks.</dd>
</dl>
<dl> 
<dt><b>-F</b>, <b>--treewidth</b>=&lt;<i>number</i>&gt;</dt> 
<dd>Specify the treewidth of messages used for file transfer. Maximum value is currently 64. A value of &quot;off&quot; disables the fanout.</dd>
</dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Provide detailed event logging through program execution.</dd>
</dl>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>PERFORMANCE</h2>
<p>Executing <b>sbcast</b> sends a remote procedure call to <b>slurmctld</b>. If enough calls from <b>sbcast</b> or other Slurm client commands that send remote procedure calls to the <b>slurmctld</b> daemon come in at once, it can result in a degradation of performance of the <b>slurmctld</b> daemon, possibly resulting in a denial of service.</p>
<p>Do not run <b>sbcast</b> or other Slurm client commands that send remote procedure calls to <b>slurmctld</b> from loops in shell scripts or other programs. Ensure that programs limit calls to <b>sbcast</b> to the minimum necessary for the information you are trying to gather.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>Some <b>sbcast</b> options may be set via environment variables. These environment variables, along with their corresponding options, are listed below. (Note: Command line options will always override these settings.)</p>

<dl> 
<dt><b>SBCAST_COMPRESS</b></dt> 
<dd><b>-C, --compress</b></dd>
</dl>
<dl> 
<dt><b>SBCAST_EXCLUDE</b></dt> 
<dd><b>--exclude</b>=&lt;<i>NONE</i>|<i>path1</i>,<i>...</i>,<i>pathN</i>&gt;</dd>
</dl>
<dl> 
<dt><b>SBCAST_FANOUT</b></dt> 
<dd><b>-F</b><b> </b><i>number</i>, <b>--fanout</b>=<i>number</i></dd>
</dl>
<dl> 
<dt><b>SBCAST_FORCE</b></dt> 
<dd><b>-f, --force</b></dd>
</dl>
<dl> 
<dt><b>SBCAST_SEND_LIBS</b></dt> 
<dd><b>--send-libs</b>[=<i>yes|no</i>]</dd>
</dl>
<dl> 
<dt><b>SBCAST_PRESERVE</b></dt> 
<dd><b>-p, --preserve</b></dd>
</dl>
<dl> 
<dt><b>SBCAST_SIZE</b></dt> 
<dd><b>-s</b> <i>size</i>, <b>--size</b>=<i>size</i></dd>
</dl>
<dl> 
<dt><b>SBCAST_TIMEOUT</b></dt> 
<dd><b>-t</b><b> </b><i>seconds</i>, <b>--timeout</b>=<i>seconds</i></dd>
</dl>
<dl> 
<dt><b>SLURM_CONF</b></dt> 
<dd>The location of the Slurm configuration file.</dd>
</dl>
<dl> 
<dt><b>SLURM_DEBUG_FLAGS</b></dt> 
<dd>Specify debug flags for sbcast to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
</dl> <h2>AUTHORIZATION</h2>
<p>When using SlurmDBD, users who have an AdminLevel defined (Operator or Admin) are given the authority to invoke sbcast on other users jobs.</p>
 <h2>EXAMPLES</h2>
<p>Using a batch script, transmit local file <b>my.prog</b> to <b>/tmp/my.proc</b> on the local nodes and then execute it.</p>

<pre>$ cat my.job
#!/bin/bash
sbcast my.prog /tmp/my.prog
srun /tmp/my.prog
$ sbatch --nodes=8 my.job
srun: jobid 12345 submitted</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2006-2010 The Regents of the University of California. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>srun</b>(1)</p>
