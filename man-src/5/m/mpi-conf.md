---
title: "mpi.conf(5)"
name: "mpi-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mpi-conf/"
description: "mpi.conf – Slurm configuration file to allow the configuration of MPI plugins."
---

<p>mpi.conf – Slurm configuration file to allow the configuration of MPI plugins.</p>
 <h2>DESCRIPTION</h2>
<p><b>mpi.conf</b> is an ASCII file which defines parameters that control the behavior of MPI plugins. Currently the configuration file can only be used to configure the PMIx plugin, but it can be extended to support other MPI plugins as well. The file will always be located in the same directory as the <b>slurm.conf</b>. This file is optional.</p>
<p>Parameter names are case insensitive. Any text following a &quot;#&quot; in the configuration file is treated as a comment through the end of that line. Changes to the configuration file take effect upon restart of Slurm daemons, daemon receipt of the SIGHUP signal, or execution of the command &quot;scontrol reconfigure&quot; unless otherwise noted.</p>
<p>Settings from this configuration file can be viewed in the output of &quot;scontrol show config&quot;. This configuration file can be included when using &quot;configless&quot; mode. Information from mpi.conf is read at startup or upon reconfigure by slurmctld and slurmd. Instances of slurmstepd for batch steps will receive information about the plugin requested from slurmd.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><b>PMIxCliTmpDirBase</b>=&lt;<i>path</i>&gt;</dt> 
<dd>Directory to have PMIx use for temporary files. Defaults to not being set.</dd>
</dl>
<dl> 
<dt><b>PMIxCollFence</b>={mixed|tree|ring}</dt> 
<dd>Define the type of fence to use for collecting inter-node data. Defaults to not being set. See also <b>PMIxFenceBarrier</b>.</dd>
</dl>
<dl> 
<dt><b>PMIxDebug</b>={0|1}</dt> 
<dd>Enable debug logging for the PMIx plugin. Defaults to 0.</dd>
</dl>
<dl> 
<dt><b>PMIxDirectConn</b>={true|false}</dt> 
<dd>Disable direct launching of tasks. Default is &quot;true&quot;.</dd>
</dl>
<dl> 
<dt><b>PMIxDirectConnEarly</b>={true|false}</dt> 
<dd>Allow early connections to a parent node. Defaults to &quot;false&quot;.</dd>
</dl>
<dl> 
<dt><b>PMIxDirectConnUCX</b>={true|false}</dt> 
<dd>Allow PMIx to use UCX for communication. Defaults to &quot;false&quot;.</dd>
</dl>
<dl> 
<dt><b>PMIxDirectSameArch</b>={true|false}</dt> 
<dd>Enable additional communication optimizations when <b>PMIxDirectConn</b> is set to true, assuming all the job's nodes have the same architecture. Defaults to &quot;false&quot;.</dd>
</dl>
<dl> 
<dt><b>PMIxEnv</b>=&lt;<i>environment variables</i>&gt;</dt> 
<dd>Semicolon separated list of environment variables to be set in job environments to be used by PMIx. Defaults to not being set.</dd>
</dl>
<dl> 
<dt><b>PMIxFenceBarrier</b>={true|false}</dt> 
<dd>Define whether to fence inter-node communication for data collection. Default is &quot;false&quot;. See also <b>PMIxCollFence</b>.</dd>
</dl>
<dl> 
<dt><b>PMIxNetDevicesUCX</b>=&lt;<i>device type</i>&gt;</dt> 
<dd>Type of network device to use for communication. This will set the UCX_NET_DEVICES environment variable in only the slurmstepd environment. Defaults to not being set.</dd>
</dl>
<dl> 
<dt><b>PMIxShareServerTopology</b>={true|false}</dt> 
<dd>Allow the PMIx server to share its copy of the local node topology of the job with clients. If set to true, the PMIx server will set any necessary key-value pairs in the job-level information provided to each client. The topology will not be shared via shared memory. Defaults to &quot;false&quot;. <p><b>NOTE</b>: This is only supported by PMIx v4.x+.</p> </dd>
</dl>
<dl> 
<dt><b>PMIxTimeout</b>=&lt;<i>time</i>&gt;</dt> 
<dd>The maximum time (in seconds) allowed for communication between hosts to take place. Defaults to 300 seconds.</dd>
</dl>
<dl> 
<dt><b>PMIxTlsUCX</b>=&lt;<i>tl1</i>&gt;[,&lt;<i>tl2</i>&gt;...]</dt> 
<dd>Sets the UCX_TLS variable, which restricts the transports to use, in the slurmstepd environment. The accepted values are defined in the UCX documentation and may vary between installations. Multiple values can be set and must be separated by commas. If not set, UCX tries to use all available transports and selects the best ones according to their performance capabilities and scale. Defaults to not being set.</dd>
</dl> <h2>COPYING</h2>
<p>Copyright (C) 2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>slurm.conf</b>(5)</p>
