---
title: "swait(1)"
name: "swait"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swait/"
description: "swait – Block until a job's running steps and pending --async steps complete"
---

<p>swait – Block until a job's running steps and pending --async steps complete</p>
 <h2>SYNOPSIS</h2>
<pre><code>swait [OPTIONS] [jobid[_task] | s&lt;sluid&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>swait</b> blocks until there are no running steps and no pending <b>--async</b> steps. Use <b>swait</b> in a batch script to wait for all <b>--async</b> steps to complete.</p>
<p><b>swait</b> talks directly to the stepmgr; it does not poll <b>slurmctld</b>. The target job must have stepmgr enabled (see <b>REQUIREMENTS</b>).</p>
<p>The positional argument is a numeric job ID, a single array task (e.g. <i>1000_3</i>), or a SLUID (e.g. <i>s4SNKN57XZTE00</i>). Task ranges, task lists, and het-job component offsets (<i>jobid</i>+<i>offset</i>) are not supported. When the target is an array job with more than one task, a specific task must be selected with <i>jobid</i>_<i>task</i>.</p>
<p>With no positional argument, <b>swait</b> consults <b>SLURM_JOB_SLUID</b> first, and falls back to <b>SLURM_JOB_ID</b>. This lets <b>swait</b> run inside a batch script or interactive allocation with no arguments and automatically wait on the enclosing job's steps.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help information and exit.</dd>
</dl>
<dl> 
<dt><b>-Q</b>, <b>--quiet</b></dt> 
<dd>Suppress informational messages from appearing on stderr. Errors will still be displayed. Mutually exclusive with <b>--verbose</b>.</dd>
</dl>
<dl> 
<dt><b>--timeout</b>=<i>SECS</i></dt> 
<dd>Wait at most <i>SECS</i> seconds for the job's steps to drain, then exit 1. <i>SECS</i> must be a non-negative integer. With no <b>--timeout</b>, or with <b>--timeout</b>=0, <b>swait</b> blocks indefinitely until the steps drain.</dd>
</dl>
<dl> 
<dt><b>--usage</b></dt> 
<dd>Print a short usage line and exit.</dd>
</dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verbosity; may be specified multiple times for more detail. Mutually exclusive with <b>--quiet</b>.</dd>
</dl>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>REQUIREMENTS</h2>
<p>The target job must have stepmgr enabled, either site-wide via <b>SlurmctldParameters=enable_stepmgr</b> in <b>slurm.conf</b>(5), or per-job via <b>--stepmgr</b> to <b>salloc</b>(1)/<b>sbatch</b>(1). This can be verified with <b>scontrol show job &lt;jobid&gt;</b>; look for <b>StepMgrEnabled=Yes</b>.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>Some <b>swait</b> options may be set via environment variables. These environment variables, along with their corresponding options, are listed below. (Note: Command line options will always override these settings.)</p>

<dl> 
<dt><b>SLURM_JOB_SLUID</b></dt> 
<dd>Used to identify the job to monitor when no positional argument is given. Takes precedence over <b>SLURM_JOB_ID</b>.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_ID</b></dt> 
<dd>Used to identify the job to monitor when no positional argument is given and <b>SLURM_JOB_SLUID</b> is not set.</dd>
</dl>
<dl> 
<dt><b>SLURM_CONF</b></dt> 
<dd>Location of the Slurm configuration file.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 

</dl>
<p>There are no running steps, and no pending async steps.</p>
<dl> 
 

</dl>
<dl> 
<dt><b>1</b></dt> 

</dl>
<p><b>--timeout</b> elapsed before steps completed.</p>
<dl> 
 

</dl>
<dl> 
<dt><b>2</b></dt> 

</dl>
<p><b>swait</b> encountered an error.</p>
<dl> 
 

</dl> <h2>EXAMPLES</h2>
<p>Run multiple async steps from a batch script and block on them. The <b>--stepmgr</b> flag may be omitted if stepmgr is enabled site-wide.</p>

<pre>#!/bin/bash
#SBATCH -n 16
#SBATCH --stepmgr
srun --async -n 8 ./solve_a
srun --async -n 8 ./solve_b
swait</pre>
<p><b>swait</b> is only for <b>--async</b> steps; if a script merely backgrounds <b>srun</b> commands with the shell, the shell's <i>wait</i> builtin already covers that case and <b>swait</b> is not needed. The exception is when a script mixes both: run <b>swait</b> followed by <i>wait</i> so that the stepmgr's pending work and the shell's background processes have both finished:</p>

<pre>#!/bin/bash
#SBATCH -n 16
#SBATCH --stepmgr
srun -n 8 ./solve_a &amp;
srun --async -n 8 ./solve_b
swait
wait</pre>
 <h2>COPYING</h2>
<p>Copyright (c) 2026 NVIDIA CORPORATION &amp; AFFILIATES. All rights reserved</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>sacct</b>(1), <b>salloc</b>(1), <b>sbatch</b>(1), <b>scancel</b>(1), <b>scontrol</b>(1), <b>squeue</b>(1), <b>srun</b>(1), <b>slurm.conf</b>(5)</p>
