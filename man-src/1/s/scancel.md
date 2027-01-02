---
title: "scancel(1)"
name: "scancel"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scancel/"
description: "scancel – Used to signal jobs or job steps that are under the control of Slurm."
---

<p>scancel – Used to signal jobs or job steps that are under the control of Slurm.</p>
 <h2>SYNOPSIS</h2>
<pre><code>scancel [OPTIONS...] [job_id[_array_id][.step_id]] [job_id[_array_id][.step_id]...]</code></pre><h2>DESCRIPTION</h2>
<p><b>scancel</b> is used to signal or cancel jobs, job arrays or job steps. An arbitrary number of jobs or job steps may be signaled using job specification filters or a space separated list of specific job and/or job step IDs. If the job ID of a job array is specified with an array ID value and the job associated with the array ID value has been split from the array, then only that job array element will be cancelled. If the job ID of a job array is specified without an array ID value or the array ID value corresponds to a job that has not been split from the array, then all job array elements will be cancelled. While a heterogeneous job is in a PENDING state, only the entire job can be cancelled rather than its individual components. A request to cancel an individual component of a heterogeneous job while in a PENDING state will return an error. After the job has begun execution, an individual component can be cancelled except for component zero. If component zero is cancelled, the whole het job is cancelled. Step IDs are unique across the whole heterogeneous job. Cancelling a step through the job leader kills that step in every component that has it, and leaves the component allocations running. Cancelling a step through an individual component signals only that component's step. It is not an error for a component not to have that step; only a step ID that no component has is reported as an invalid job ID. Signals other than the default SIGKILL are sent only to the step of the Step IDs are unique across the whole heterogeneous job. Cancelling a step through component zero (the heterogeneous job leader) kills that step in every component that has it, and leaves the component allocations running. It is not an error if some components do not have that step; only a step ID that no component has is reported as an invalid job ID. Cancelling a step through an individual component signals only that component's step. If that component does not have the step, the request is reported as an invalid job ID. Signals other than the default SIGKILL are sent only to the step of the component whose job ID was given. A job or job step can only be signaled by the owner of that job or user root. If an attempt is made by an unauthorized user to signal a job or job step, an error message will be printed and the job will not be signaled.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--account</b>=<i>account</i></dt> 
<dd>Restrict the scancel operation to jobs under this charge account.</dd>
</dl>
<dl> 
<dt><b>--admin-comment</b>=<i>comment</i></dt> 
<dd>Set the AdminComment on the job while canceling jobs. User must have Administrator privileges on the system.</dd>
</dl>
<dl> 
<dt><b>-b</b>, <b>--batch</b></dt> 
<dd>By default, signals other than SIGKILL are not sent to the batch step (the shell script). With this option <b>scancel</b> signals only the batch step, but not any other steps. This is useful when the shell script has to trap the signal and take some application defined action. Most shells cannot handle signals while a command is running (i.e. is a child process of the batch step), so the shell needs to wait until the command ends to then handle the signal. Children of the batch step are not signaled with this option. If this is desired, use <b>-f</b>, <b>--full</b> instead. <b>NOTE</b>: If used with <b>-f</b>, <b>--full</b>, this option is ignored. <b>NOTE</b>: This option is not applicable if <i>step_id</i> is specified. <b>NOTE</b>: The shell itself may exit upon receipt of many signals. You may avoid this by explicitly trap signals within the shell script (e.g. &quot;trap &lt;arg&gt; &lt;signals&gt;&quot;). See the shell documentation for details.</dd>
</dl>
<dl> 
<dt><b>-M</b>, <b>--clusters</b>=&lt;<i>string</i>&gt;</dt> 
<dd>Cluster to issue commands to. Implies <b>--ctld</b>. Note that the <b>slurmdbd</b> must be up for this option to work properly, unless running in a federation with <b>FederationParameters=fed_display</b> configured.</dd>
</dl>
<dl> 
<dt><b>--ctld</b></dt> 
<dd>If this option is not used with <b>--interactive</b>, <b>--sibling</b>, federated job ids, or specific step ids, then this issues a single request to the slurmctld to signal all jobs matching the specified filters. This greatly improves the performance of slurmctld and scancel. Otherwise, this option causes scancel to send each job signal request to the slurmctld daemon rather than directly to the slurmd daemons, which increases overhead, but offers better fault tolerance. <b>--ctld</b> is the default behavior on when the <b>--clusters</b> option is used.</dd>
</dl>
<dl> 
<dt><b>-c</b>, <b>--cron</b></dt> 
<dd>Confirm request to cancel a job submitted by scrontab. This option only has effect with the &quot;explicit_scancel&quot; option is set in <b>ScronParameters</b>.</dd>
</dl>
<dl> 
<dt><b>-f</b>, <b>--full</b></dt> 
<dd>By default, signals other than SIGKILL are not sent to the batch step (the shell script). With this option <b>scancel</b> also signals the batch script and its children processes. Most shells cannot handle signals while a command is running (i.e. is a child process of the batch step), so the shell needs to wait until the command ends to then handle the signal. Unlike <b>-b</b>, <b>--batch</b>, children of the batch step are also signaled with this option. <b>NOTE</b>: srun steps are also children of the batch step, so steps are also signaled with this option.</dd>
</dl>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a help message describing all <b>scancel</b> options.</dd>
</dl>
<dl> 
<dt><b>-H</b>, <b>--hurry</b></dt> 
<dd>Do not stage out any burst buffer data.</dd>
</dl>
<dl> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Interactive mode. Confirm each job_id.step_id before performing the cancel operation.</dd>
</dl>
<dl> 
<dt><b>-n</b>, <b>--jobname</b>=<i>job_name</i>, <b>--name</b>=<i>job_name</i></dt> 
<dd>Restrict the scancel operation to jobs with this job name.</dd>
</dl>
<dl> 
<dt><b>--me</b></dt> 
<dd>Restrict the scancel operation to jobs owned by the current user.  </dd> 
<dt><b>-w</b>, <b>--nodelist=</b><i>host1,host2,...</i></dt> 
<dd>Cancel any jobs using any of the given hosts. The list may be specified as a comma-separated list of hosts, a range of hosts (host[1-5,7,...] for example), or a filename. The host list will be assumed to be a filename only if it contains a &quot;/&quot; character.</dd>
</dl>
<dl> 
<dt><b>-p</b>, <b>--partition</b>=<i>partition_name</i></dt> 
<dd>Restrict the scancel operation to jobs in this partition.</dd>
</dl>
<dl> 
<dt><b>-q</b>, <b>--qos</b>=<i>qos</i></dt> 
<dd>Restrict the scancel operation to jobs with this quality of service.</dd>
</dl>
<dl> 
<dt><b>-Q</b>, <b>--quiet</b></dt> 
<dd>Do not report an error if the specified job is already completed. This option is incompatible with the <b>--verbose</b> option.</dd>
</dl>
<dl> 
<dt><b>-R</b>, <b>--reservation</b>=<i>reservation_name</i></dt> 
<dd>Restrict the scancel operation to jobs with this reservation name.</dd>
</dl>
<dl> 
<dt><b>--sibling</b>=<i>cluster_name</i></dt> 
<dd>Remove an active sibling job from a federated job.</dd>
</dl>
<dl> 
<dt><b>-s</b>, <b>--signal</b>=<i>signal_name</i></dt> 
<dd>The name or number of the signal to send. If this option is not used the specified job or step will be terminated.</dd>
</dl>
<dl> 
<dt><b>-t</b>, <b>--state</b>=<i>job_state_name</i></dt> 
<dd>Restrict the scancel operation to jobs in this state. <i>job_state_name</i> may have a value of either &quot;PENDING&quot;, &quot;RUNNING&quot; or &quot;SUSPENDED&quot;.</dd>
</dl>
<dl> 
<dt><b>--usage</b></dt> 
<dd>Print a brief help message listing the <b>scancel</b> options.</dd>
</dl>
<dl> 
<dt><b>-u</b>, <b>--user</b>=<i>user_name</i></dt> 
<dd>Restrict the scancel operation to jobs owned by the given user.</dd>
</dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print additional logging. Multiple v's increase logging detail. This option is incompatible with the <b>--quiet</b> option.</dd>
</dl>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version number of the scancel command.</dd>
</dl>
<dl> 
<dt><b>--wckey</b>=<i>wckey</i></dt> 
<dd>Restrict the scancel operation to jobs using this workload characterization key.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>job_id</i></dt> 
<dd>The Slurm job ID to be signaled. A SLUID may also be used in place of a numeric job ID.</dd>
</dl>
<dl> 
<dt><i>step_id</i></dt> 
<dd>The step ID of the job step to be signaled. If not specified, the operation is performed at the level of a job. <p>If neither <b>--batch</b> nor <b>--signal</b> are used, the entire job will be terminated.</p> <p>When <b>--batch</b> is used, the batch shell processes will be signaled. The child processes of the shell will not be signaled by Slurm, but the shell may forward the signal.</p> <p>When <b>--batch</b> is not used but <b>--signal</b> is used, then all job steps will be signaled, but the batch script itself will not be signaled.</p> </dd>
</dl> <h2>PERFORMANCE</h2>
<p>When executing <b>scancel</b> without the <b>--ctld</b> option; or with the <b>--ctld</b> option and <b>--interactive</b>, <b>--sibling</b>, or specific step ids; a remote procedure call is sent to <b>slurmctld</b> to get all the jobs. <b>scancel</b> then sends a signal job remote procedure call for each job that matches the requested filters.</p>
<p>When executing <b>scancel</b> with the <b>--ctld</b> option and without <b>--interactive</b>, <b>--sibling</b>, or specific step ids, a single remote procedure call is sent to <b>slurmctld</b> to signal all jobs matching the requested filters. It is therefore recommended to use the <b>--ctld</b> option in order to reduce the number of remote procedure calls sent to the <b>slurmctld</b>.</p>

<p>If enough calls from <b>scancel</b> or other Slurm client commands that send remote procedure calls to the <b>slurmctld</b> daemon come in at once, it can result in a degradation of performance of the <b>slurmctld</b> daemon, possibly resulting in a denial of service.</p>

<p>Do not run <b>scancel</b> or other Slurm client commands that send remote procedure calls to <b>slurmctld</b> from loops in shell scripts or other programs. Ensure that programs limit calls to <b>scancel</b> to the minimum necessary for the information you are trying to gather.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>Some <b>scancel</b> options may be set via environment variables. These environment variables, along with their corresponding options, are listed below. (Note: Command line options will always override these settings.)</p>

<dl> 
<dt><b>SCANCEL_ACCOUNT</b></dt> 
<dd><b>-A</b>, <b>--account</b>=<i>account</i></dd>
</dl>
<dl> 
<dt><b>SCANCEL_BATCH</b></dt> 
<dd><b>-b, --batch</b></dd>
</dl>
<dl> 
<dt><b>SCANCEL_CTLD</b></dt> 
<dd><b>--ctld</b></dd>
</dl>
<dl> 
<dt><b>SCANCEL_CRON</b></dt> 
<dd><b>-c, --cron</b></dd>
</dl>
<dl> 
<dt><b>SCANCEL_FULL</b></dt> 
<dd><b>-f, --full</b></dd>
</dl>
<dl> 
<dt><b>SCANCEL_HURRY</b></dt> 
<dd><b>-H</b>, <b>--hurry</b></dd>
</dl>
<dl> 
<dt><b>SCANCEL_INTERACTIVE</b></dt> 
<dd><b>-i</b>, <b>--interactive</b></dd>
</dl>
<dl> 
<dt><b>SCANCEL_NAME</b></dt> 
<dd><b>-n</b>, <b>--name</b>=<i>job_name</i></dd>
</dl>
<dl> 
<dt><b>SCANCEL_PARTITION</b></dt> 
<dd><b>-p</b>, <b>--partition</b>=<i>partition_name</i></dd>
</dl>
<dl> 
<dt><b>SCANCEL_QOS</b></dt> 
<dd><b>-q</b>, <b>--qos</b>=<i>qos</i></dd>
</dl>
<dl> 
<dt><b>SCANCEL_STATE</b></dt> 
<dd><b>-t</b>, <b>--state</b>=<i>job_state_name</i></dd>
</dl>
<dl> 
<dt><b>SCANCEL_USER</b></dt> 
<dd><b>-u</b>, <b>--user</b>=<i>user_name</i></dd>
</dl>
<dl> 
<dt><b>SCANCEL_VERBOSE</b></dt> 
<dd><b>-v</b>, <b>--verbose</b></dd>
</dl>
<dl> 
<dt><b>SCANCEL_WCKEY</b></dt> 
<dd><b>--wckey</b>=<i>wckey</i></dd>
</dl>
<dl> 
<dt><b>SLURM_CONF</b></dt> 
<dd>The location of the Slurm configuration file.</dd>
</dl>
<dl> 
<dt><b>SLURM_CLUSTERS</b></dt> 
<dd><b>-M</b>, <b>--clusters</b></dd>
</dl>
<dl> 
<dt><b>SLURM_DEBUG_FLAGS</b></dt> 
<dd>Specify debug flags for scancel to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
</dl> <h2>NOTES</h2>
<p>If multiple filters are supplied (e.g. <b>--partition</b> and <b>--name</b>) only the jobs satisfying all of the filtering options will be signaled.</p>
<p>Cancelling a job step will not result in the job being terminated. The job must be cancelled to release a resource allocation.</p>
<p>To cancel a job, invoke <b>scancel</b> without --signal option. This will send first a SIGCONT to all steps to eventually wake them up followed by a SIGTERM, then wait the KillWait duration defined in the slurm.conf file and finally if they have not terminated send a SIGKILL. This gives time for the running job/step(s) to clean up.</p>
<p>If a signal value of &quot;KILL&quot; is sent to an entire job, this will cancel the active job steps but not cancel the job itself.</p>
 <h2>AUTHORIZATION</h2>
<p>When using SlurmDBD, users who have an AdminLevel defined (Operator or Admin) and users who are account coordinators are given the authority to invoke scancel on other users jobs.</p>
 <h2>EXAMPLES</h2>
<dl> 
 

</dl>
<dl> 
<dt>Send SIGTERM to steps 1 and 3 of job 1234:</dt> 

<dd> <pre>$ scancel --signal=TERM 1234.1 1234.3</pre>  </dd></dl>
<dl> 
<dt>Cancel job 1234 along with all of its steps:</dt> 

<dd> <pre>$ scancel 1234</pre>  </dd></dl>
<dl> 
<dt>Send SIGKILL to all steps of job 1235, but do not cancel the job itself:</dt> 

<dd> <pre>$ scancel --signal=KILL 1235</pre>  </dd></dl>
<dl> 
<dt>Send SIGUSR1 to the batch shell processes of job 1236:</dt> 

<dd> <pre>$ scancel --signal=USR1 --batch 1236</pre>  </dd></dl>
<dl> 
<dt>Cancel all pending jobs belonging to user &quot;bob&quot; in partition &quot;debug&quot;:</dt> 

<dd> <pre>$ scancel --state=PENDING --user=bob --partition=debug</pre>  </dd></dl>
<dl> 
<dt>Cancel only array ID 4 of job array 1237</dt> 

<dd> <pre>$ scancel 1237_4</pre>  </dd></dl> <h2>COPYING</h2>
<p>Copyright (C) 2002-2007 The Regents of the University of California. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2008-2011 Lawrence Livermore National Security. <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>slurm_kill_job</b> (3), <b>slurm_kill_job_step</b> (3)</p>
