---
title: "slurm-wlm(7)"
name: "slurm-wlm"
section: "7"
letter: "s"
url: "/docs/linux/man/7-slurm-wlm/"
description: "Slurm – Slurm Workload Manager overview."
---

<p>Slurm – Slurm Workload Manager overview.</p>
 <h2>DESCRIPTION</h2>
<p>The Slurm Workload Manager is an open source, fault-tolerant, and highly scalable cluster management and job scheduling system for large and small Linux clusters. Slurm requires no kernel modifications for its operation and is relatively self-contained. As a cluster resource manager, Slurm has three key functions. First, it allocates exclusive and/or non-exclusive access to resources (compute nodes) to users for some duration of time so they can perform work. Second, it provides a framework for starting, executing, and monitoring work (normally a parallel job) on the set of allocated nodes. Finally, it arbitrates contention for resources by managing a queue of pending work. Optional plugins can be used for accounting, advanced reservation, gang scheduling (time sharing for parallel jobs), backfill scheduling, resource limits by user or account, and sophisticated multifactor job prioritization algorithms.</p>
<p>Slurm has a centralized manager, <b>slurmctld</b>, to monitor resources and work. There may also be a backup manager to assume those responsibilities in the event of failure. Each compute server (node) has a <b>slurmd</b> daemon, which can be compared to a remote shell: it waits for work, executes that work, returns status, and waits for more work. An optional <b>slurmdbd</b> (Slurm DataBase Daemon) can be used for accounting purposes and to maintain resource limit information.</p>
<p>Basic user tools include <b>srun</b> to initiate jobs, <b>scancel</b> to terminate queued or running jobs, <b>sinfo</b> to report system status, and <b>squeue</b> to report the status of jobs. There is also an administrative tool <b>scontrol</b> available to monitor and/or modify configuration and state information. APIs are available for all functions.</p>
<p>Slurm configuration is maintained in the <b>slurm.conf</b> file.</p>
<p>Man pages are available for all Slurm commands, daemons, APIs, plus the <b>slurm.conf</b> file. Extensive documentation is also available on the internet at <b>&lt;https://slurm.schedmd.com/&gt;</b>.</p>
 <h2>COPYING</h2>
<p>Copyright (C) 2005-2007 The Regents of the University of California. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2008-2009 Lawrence Livermore National Security. <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>sacct</b>(1), <b>sacctmgr</b>(1), <b>salloc</b>(1), <b>sattach</b>(1), <b>sbatch</b>(1), <b>sbcast</b>(1), <b>scancel</b>(1), <b>scontrol</b>(1), <b>sinfo</b>(1), <b>squeue</b>(1), <b>sreport</b>(1), <b>srun</b>(1), <b>sshare</b>(1), <b>sstat</b>(1), <b>strigger</b>(1), <b>sview</b>(1), <b>slurm.conf</b>(5), <b>slurmdbd.conf</b>(5), <b>slurmctld</b>(8), <b>slurmd</b>(8), <b>slurmdbd</b>(8), <b>slurmstepd</b>(8), <b>spank</b>(7)</p>
