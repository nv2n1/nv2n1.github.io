---
title: "slurmstepd-wlm-emulator(8)"
name: "slurmstepd-wlm-emulator"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slurmstepd-wlm-emulator/"
description: "slurmstepd – The job step manager for Slurm."
---

<p>slurmstepd – The job step manager for Slurm.</p> <h2>SYNOPSIS</h2>
<pre><code>slurmstepd</code></pre><h2>DESCRIPTION</h2>
<p><b>slurmstepd</b> is a job step manager for Slurm. It is spawned by the <b>slurmd</b> daemon when a job step is launched and terminates when the job step does. It is responsible for managing input and output (stdin, stdout and stderr) for the job step along with its accounting and signal processing. <b>slurmstepd</b> should not be initiated by users or system administrators.</p>
 <h2>ENVIRONMENT VARIABLES:</h2>
<p>The following environment variables can be used to override settings compiled into slurmstepd.</p>

<dl> 
<dt><b>SLURM_DEBUG_FLAGS</b></dt> 
<dd>Specify debug flags for slurmstepd to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGINT SIGTERM SIGQUIT</b></dt> 
<dd><b>slurmstepd</b> will shutdown cleanly.</dd>
</dl>
<dl> 
<dt><b>SIGPROF</b></dt> 
<dd>Logs connection manager state when debug level is at least info.</dd>
</dl>
<dl> 
<dt><b>SIGTSTP SIGPIPE SIGUSR1 SIGUSR2 SIGALRM SIGHUP</b></dt> 
<dd>These signals are explicitly ignored.</dd>
</dl> <h2>COPYING</h2>
<p>Copyright (C) 2006 The Regents of the University of California. Copyright (C) 2010-2022 SchedMD LLC. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). CODE-OCEC-09-009. All rights reserved.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>SEE ALSO</h2>
<p><b>slurmd</b>(8)</p>
