---
title: "sstat(1)"
name: "sstat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sstat/"
description: "sstat – Display the status information of a running job/step."
---

<p>sstat – Display the status information of a running job/step.</p>
 <h2>SYNOPSIS</h2>
<pre><code>sstat [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>Status information for running jobs invoked with Slurm.</p>
<p>The <b>sstat</b> command displays job status information for your analysis. The <b>sstat</b> command displays information pertaining to CPU, Task, Node, Resident Set Size (RSS) and Virtual Memory (VM). You can tailor the output with the use of the <b>--fields=</b> option to specify the fields to be shown.</p>
<p>For the root user, the <b>sstat</b> command displays job status data for any job running on the system.</p>
<p>For the non-root user, the <b>sstat</b> output is limited to the user's jobs.</p>

<p><b>NOTE</b>: The <b>sstat</b> command requires that the <b>jobacct_gather</b> plugin be installed and operational.</p>
<p><b>NOTE</b>: Availability of metrics rely on the <b>jobacct_gather</b> plugin used. For example the jobacct_gather/cgroup in combination with cgroup/v2 does not provide Virtual Memory metrics due to limitations in the kernel cgroups interfaces and will show a 0 for the related fields.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--allsteps</b></dt> 
<dd>Print all steps for the given job(s) when no step is specified.</dd>
</dl>
<dl> 
<dt><b>-o</b>, <b>--format</b>, <b>--fields</b></dt> 
<dd>Comma separated list of fields. (use '--helpformat' for a list of available fields). <p><b>NOTE</b>: When using the format option for listing various fields you can put a %NUMBER afterwards to specify how many characters should be printed.</p> <p>i.e. format=name%30 will print 30 characters of field name right justified. A -30 will print 30 characters left justified.</p> </dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays a general help message.</dd>
</dl>
<dl> 
<dt><b>-e</b>, <b>--helpformat</b></dt> 
<dd>Print a list of fields that can be specified with the '--format' option.</dd>
</dl>
<dl> 
<dt><b>-j</b>, <b>--jobs</b></dt> 
<dd>Format is &lt;job(.step)&gt;. Stat this job step or comma-separated list of job steps. Jobs may be specified by numeric job ID or by SLUID. This option is required. When no step is specified, only the lowest numbered normal step (excluding batch, extern, etc.) is displayed. Use the <b>--allsteps</b> flag to display all running steps for the given job(s). <b>NOTE</b>: A step id of 'batch' will display the information about the batch step. <b>NOTE</b>: A step id of 'extern' will display the information about the extern step. This step is only available when using PrologFlags=contain</dd>
</dl>
<dl> 
<dt><b>--noconvert</b></dt> 
<dd>Don't convert units from their original type (e.g. 2048M won't be converted to 2G).</dd>
</dl>
<dl> 
<dt><b>-n</b>, <b>--noheader</b></dt> 
<dd>No heading will be added to the output. The default action is to display a header.</dd>
</dl>
<dl> 
<dt><b>-p</b>, <b>--parsable</b></dt> 
<dd>output will be '|' delimited with a '|' at the end</dd>
</dl>
<dl> 
<dt><b>-P</b>, <b>--parsable2</b></dt> 
<dd>output will be '|' delimited without a '|' at the end</dd>
</dl>
<dl> 
<dt><b>-i</b>, <b>--pidformat</b></dt> 
<dd>Predefined format to list the pids running for each job step. (JobId,Nodes,Pids)</dd>
</dl>
<dl> 
<dt><b>--usage</b></dt> 
<dd>Display a command usage summary.</dd>
</dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Primarily for debugging purposes, report the state of various variables during processing.</dd>
</dl>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version.</dd>
</dl> <h3>Job Status Fields</h3>
<p>Descriptions of each field option can be found below. Note that the Ave*, Max* and Min* accounting fields look at the values for all the tasks of each step in a job and return the average, maximum or minimum values of the task for that job step. For example, for MaxRSS, the returned value is the maximum memory consumption seen by one of the tasks of the step, and MaxRSSTask shows which task it is.</p> 
<dl> 
<dt><b>AllocTRES</b></dt> 
<dd>Allocated TRES of all tasks in job.</dd>
</dl>
<dl> 
<dt><b>AveCPU</b></dt> 
<dd>Average (system + user) CPU time of all tasks in job.</dd>
</dl>
<dl> 
<dt><b>AveCPUFreq</b></dt> 
<dd>Average weighted CPU frequency of all tasks in job, in kHz.</dd>
</dl>
<dl> 
<dt><b>AveDiskRead</b></dt> 
<dd>Average number of bytes read by all tasks in job.</dd>
</dl>
<dl> 
<dt><b>AveDiskWrite</b></dt> 
<dd>Average number of bytes written by all tasks in job.</dd>
</dl>
<dl> 
<dt><b>AvePages</b></dt> 
<dd>Average number of page faults of all tasks in job.</dd>
</dl>
<dl> 
<dt><b>AveRSS</b></dt> 
<dd>Average resident set size of all tasks in job.</dd>
</dl>
<dl> 
<dt><b>AveVMSize</b></dt> 
<dd>Average Virtual Memory size of all tasks in job.</dd>
</dl>
<dl> 
<dt><b>ConsumedEnergy</b></dt> 
<dd>Total energy consumed by all tasks in job, in joules. Note: Only in case of exclusive job allocation this value reflects the jobs' real energy consumption.</dd>
</dl>
<dl> 
<dt><b>JobID</b></dt> 
<dd>The number of the job or job step. It is in the form: <i>job.jobstep</i></dd>
</dl>
<dl> 
<dt><b>MaxDiskRead</b></dt> 
<dd>Maximum number of bytes read by all tasks in job.</dd>
</dl>
<dl> 
<dt><b>MaxDiskReadNode</b></dt> 
<dd>The node on which the maxdiskread occurred.</dd>
</dl>
<dl> 
<dt><b>MaxDiskReadTask</b></dt> 
<dd>The task ID where the maxdiskread occurred.</dd>
</dl>
<dl> 
<dt><b>MaxDiskWrite</b></dt> 
<dd>Maximum number of bytes written by all tasks in job.</dd>
</dl>
<dl> 
<dt><b>MaxDiskWriteNode</b></dt> 
<dd>The node on which the maxdiskwrite occurred.</dd>
</dl>
<dl> 
<dt><b>MaxDiskWriteTask</b></dt> 
<dd>The task ID where the maxdiskwrite occurred.</dd>
</dl>
<dl> 
<dt><b>MaxPages</b></dt> 
<dd>Maximum number of page faults of all tasks in job.</dd>
</dl>
<dl> 
<dt><b>MaxPagesNode</b></dt> 
<dd>The node on which the maxpages occurred.</dd>
</dl>
<dl> 
<dt><b>MaxPagesTask</b></dt> 
<dd>The task ID where the maxpages occurred.</dd>
</dl>
<dl> 
<dt><b>MaxRSS</b></dt> 
<dd>Maximum resident set size of all tasks in job.</dd>
</dl>
<dl> 
<dt><b>MaxRSSNode</b></dt> 
<dd>The node on which the maxrss occurred.</dd>
</dl>
<dl> 
<dt><b>MaxRSSTask</b></dt> 
<dd>The task ID where the maxrss occurred.</dd>
</dl>
<dl> 
<dt><b>MaxVMSize</b></dt> 
<dd>Maximum Virtual Memory size of all tasks in job.</dd>
</dl>
<dl> 
<dt><b>MaxVMSizeNode</b></dt> 
<dd>The node on which the maxvsize occurred.</dd>
</dl>
<dl> 
<dt><b>MaxVMSizeTask</b></dt> 
<dd>The task ID where the maxvsize occurred.</dd>
</dl>
<dl> 
<dt><b>MinCPU</b></dt> 
<dd>Minimum (system + user) CPU time of all tasks in job.</dd>
</dl>
<dl> 
<dt><b>MinCPUNode</b></dt> 
<dd>The node on which the mincpu occurred.</dd>
</dl>
<dl> 
<dt><b>MinCPUTask</b></dt> 
<dd>The task ID where the mincpu occurred.</dd>
</dl>
<dl> 
<dt><b>NTasks</b></dt> 
<dd>Total number of tasks in a job or step.</dd>
</dl>
<dl> 
<dt><b>ReqCPUFreq</b></dt> 
<dd>Requested CPU frequency for the step, in kHz.</dd>
</dl>
<dl> 
<dt><b>SLUID</b></dt> 
<dd>The Slurm Lexicographically-sortable Unique Identifier assigned to the job. This value remains constant during the lifetime of the job, even after a resize. Be aware that the accounting database tracks a separate SLUID per accounting record that changes on resize or requeue.</dd>
</dl>
<dl> 
<dt><b>TresUsageInAve</b></dt> 
<dd>Tres average usage in by all tasks in job. <b>NOTE</b>: If corresponding TresUsageInMaxTask is -1 the metric is node centric instead of task.</dd>
</dl>
<dl> 
<dt><b>TresUsageInMax</b></dt> 
<dd>Tres maximum usage in by all tasks in job. <b>NOTE</b>: If corresponding TresUsageInMaxTask is -1 the metric is node centric instead of task.</dd>
</dl>
<dl> 
<dt><b>TresUsageInMaxNode</b></dt> 
<dd>Node for which each maximum TRES usage out occurred.</dd>
</dl>
<dl> 
<dt><b>TresUsageInMaxTask</b></dt> 
<dd>Task for which each maximum TRES usage out occurred.</dd>
</dl>
<dl> 
<dt><b>TresUsageOutAve</b></dt> 
<dd>Tres average usage out by all tasks in job. <b>NOTE</b>: If corresponding TresUsageOutMaxTask is -1 the metric is node centric instead of task.</dd>
</dl>
<dl> 
<dt><b>TresUsageOutMax</b></dt> 
<dd>Tres maximum usage out by all tasks in job. <b>NOTE</b>: If corresponding TresUsageOutMaxTask is -1 the metric is node centric instead of task.</dd>
</dl>
<dl> 
<dt><b>TresUsageOutMaxNode</b></dt> 
<dd>Node for which each maximum TRES usage out occurred.</dd>
</dl>
<dl> 
<dt><b>TresUsageOutMaxTask</b></dt> 
<dd>Task for which each maximum TRES usage out occurred.</dd>
</dl> <h2>PERFORMANCE</h2>
<p>Executing <b>sstat</b> sends a remote procedure call to <b>slurmctld</b>. If enough calls from <b>sstat</b> or other Slurm client commands that send remote procedure calls to the <b>slurmctld</b> daemon come in at once, it can result in a degradation of performance of the <b>slurmctld</b> daemon, possibly resulting in a denial of service.</p>
<p>Do not run <b>sstat</b> or other Slurm client commands that send remote procedure calls to <b>slurmctld</b> from loops in shell scripts or other programs. Ensure that programs limit calls to <b>sstat</b> to the minimum necessary for the information you are trying to gather.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>Some <b>sstat</b> options may be set via environment variables. These environment variables, along with their corresponding options, are listed below. (Note: Command line options will always override these settings.)</p>

<dl> 
<dt><b>SLURM_CONF</b></dt> 
<dd>The location of the Slurm configuration file.</dd>
</dl>
<dl> 
<dt><b>SLURM_DEBUG_FLAGS</b></dt> 
<dd>Specify debug flags for sstat to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Display job step information for job 11 with the specified fields:</dt> 

<dd> <pre>$ sstat --format=AveCPU,AvePages,AveRSS,AveVMSize,JobID -j 11
25:02.000  0K         1.37M      5.93M      9.0</pre>  </dd></dl>
<dl> 
<dt>Display job step information for job 11 with the specified fields in a parsable format:</dt> 

<dd> <pre>$ sstat -p --format=AveCPU,AvePages,AveRSS,AveVMSize,JobID -j 11
25:02.000|0K|1.37M|5.93M|9.0|</pre>  </dd></dl> <h2>COPYING</h2>
<p>Copyright (C) 2009 Lawrence Livermore National Security. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>sacct</b>(1)</p>
