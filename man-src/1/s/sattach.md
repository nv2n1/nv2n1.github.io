---
title: "sattach(1)"
name: "sattach"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sattach/"
description: "sattach – Attach to a Slurm job step."
---

<p>sattach – Attach to a Slurm job step.</p> <h2>SYNOPSIS</h2>
<pre><code>sattach [options] &lt;jobid|sluid)&gt;.&lt;stepid&gt;</code></pre><h2>DESCRIPTION</h2>
<p>sattach attaches to a running Slurm job step. By attaching, it makes available the IO streams of all of the tasks of a running Slurm job step. It is also suitable for use with a parallel debugger like TotalView. It cannot be used to attach directly to extern or batch steps since the IO channels of these steps are not set or directly forwarded to a file.</p>
<p>A SLUID may be used in place of a numeric job ID to identify the job.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--error-filter</b>[=]&lt;<i>task number</i>&gt;</dt> 
<dd>Only transmit standard input to a single task, or print the standard output or standard error from a single task. The filtering is performed locally in sattach.</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help information and exit.</dd>
</dl>
<dl> 
<dt><b>--input-filter</b>[=]&lt;<i>task number</i>&gt;</dt> 
<dd>Only transmit standard input to a single task, or print the standard output or standard error from a single task. The filtering is performed locally in sattach.</dd>
</dl>
<dl> 
<dt><b>-l</b>, <b>--label</b></dt> 
<dd>Prepend each line of task standard output or standard error with the task number of its origin.</dd>
</dl>
<dl> 
<dt><b>--layout</b></dt> 
<dd>Contacts the slurmctld to obtain the task layout information for the job step, prints the task layout information, and then exits without attaching to the job step.</dd>
</dl>
<dl> 
<dt><b>--output-filter</b>[=]&lt;<i>task number</i>&gt;</dt> 
<dd>Only transmit standard input to a single task, or print the standard output or standard error from a single task. The filtering is performed locally in sattach.</dd>
</dl>
<dl> 
<dt><b>--pty</b></dt> 
<dd>Execute task zero in pseudo terminal. Not compatible with the <b>--input-filter</b>, <b>--output-filter</b>, or <b>--error-filter</b> options. Notes: The terminal size and resize events are ignored by sattach. Proper operation requires that the job step be initiated by srun using the --pty option.</dd>
</dl>
<dl> 
<dt><b>-Q</b>, <b>--quiet</b></dt> 
<dd>Suppress informational messages from sattach. Errors will still be displayed.</dd>
</dl>
<dl> 
<dt><b>-u</b>, <b>--usage</b></dt> 
<dd>Display brief usage message and exit.</dd>
</dl>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display Slurm version number and exit.</dd>
</dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase the verbosity of sattach's informational messages. Multiple <b>-v</b>'s will further increase sattach's verbosity.</dd>
</dl> <h2>PERFORMANCE</h2>
<p>Executing <b>sattach</b> sends a remote procedure call to <b>slurmctld</b>. If enough calls from <b>sattach</b> or other Slurm client commands that send remote procedure calls to the <b>slurmctld</b> daemon come in at once, it can result in a degradation of performance of the <b>slurmctld</b> daemon, possibly resulting in a denial of service.</p>
<p>Do not run <b>sattach</b> or other Slurm client commands that send remote procedure calls to <b>slurmctld</b> from loops in shell scripts or other programs. Ensure that programs limit calls to <b>sattach</b> to the minimum necessary for the information you are trying to gather.</p>
 <h2>INPUT ENVIRONMENT VARIABLES</h2>
<p>Upon startup, salloc will read and handle the options set in the following environment variables. Note: Command line options always override environment variables settings.</p>

<dl> 
<dt><b>SLURM_CONF</b></dt> 
<dd>The location of the Slurm configuration file.</dd>
</dl>
<dl> 
<dt><b>SLURM_DEBUG_FLAGS</b></dt> 
<dd>Specify debug flags for sattach to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
</dl>
<dl> 
<dt><b>SLURM_EXIT_ERROR</b></dt> 
<dd>Specifies the exit code generated when a Slurm error occurs (e.g. invalid options). This can be used by a script to distinguish application exit codes from various Slurm error conditions.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Attach to job 15, step 0:</dt> 

<dd> <pre>$ sattach 15.0</pre>  </dd></dl>
<dl> 
<dt>Attach to job with SLUID s4SNKN57XZTE00, step 1:</dt> 

<dd> <pre>$ sattach s4SNKN57XZTE00.1</pre>  </dd></dl>
<dl> 
<dt>Limit the output to the 5th task of job 65386, step 15:</dt> 

<dd> <pre>$ sattach --output-filter 5 65386.15</pre>  </dd></dl> <h2>COPYING</h2>
<p>Copyright (C) 2006-2007 The Regents of the University of California. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2008-2009 Lawrence Livermore National Security. <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>sinfo</b>(1), <b>salloc</b>(1), <b>sbatch</b>(1), <b>squeue</b>(1), <b>scancel</b>(1), <b>scontrol</b>(1), <b>slurm.conf</b>(5), <b>sched_setaffinity</b> (2), <b>numa</b> (3)</p>
