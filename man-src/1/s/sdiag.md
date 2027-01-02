---
title: "sdiag(1)"
name: "sdiag"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdiag/"
description: "sdiag – Scheduling diagnostic tool for Slurm"
---

<p>sdiag – Scheduling diagnostic tool for Slurm</p>
 <h2>SYNOPSIS</h2>
<pre><code>sdiag</code></pre><h2>DESCRIPTION</h2>
<p>sdiag shows information related to slurmctld execution about: threads, agents, jobs, and scheduling algorithms. The goal is to obtain data from slurmctld behavior helping to adjust configuration parameters or queues policies. The main reason behind is to know Slurm behavior under systems with a high throughput.</p>
<p>It has two execution modes. The default mode <b>--all</b> shows several counters and statistics explained later, and there is another execution option <b>--reset</b> for resetting those values.</p>
<p>Values are reset at midnight UTC time by default.</p>
<p>The first block of information is related to global slurmctld execution:</p>

<dl> 
<dt><b>Server thread count</b></dt> 
<dd>The number of current active slurmctld threads. A high number would mean a high load processing events like job submissions, jobs dispatching, jobs completing, etc. If this is often close to MAX_SERVER_THREADS it could point to a potential bottleneck.</dd>
</dl>
<dl> 
<dt><b>Agent queue size</b></dt> 
<dd>Slurm design has scalability in mind and sending messages to thousands of nodes is not a trivial task. The agent mechanism helps to control communication between slurmctld and the slurmd daemons for a best effort. This value denotes the count of enqueued outgoing RPC requests in an internal retry list.</dd>
</dl>
<dl> 
<dt><b>Agent count</b></dt> 
<dd>Number of agent threads. Each of these agent threads can create in turn a group of up to 2 + AGENT_THREAD_COUNT active threads at a time.</dd>
</dl>
<dl> 
<dt><b>Agent thread count</b></dt> 
<dd>Total count of active threads created by all the agent threads.</dd>
</dl>
<dl> 
<dt><b>DBD Agent queue size</b></dt> 
<dd>Slurm queues up the messages intended for the SlurmDBD and processes them in a separate thread. If the SlurmDBD, or database, is down then this number will increase. <p>The max queue size is configured in the slurm.conf with MaxDBDMsgs. If this number begins to grow more than half of the max queue size, the slurmdbd and the database should be investigated immediately.</p> </dd>
</dl>
<dl> 
<dt><b>Jobs submitted</b></dt> 
<dd>Number of jobs submitted since last reset</dd>
</dl>
<dl> 
<dt><b>Jobs started</b></dt> 
<dd>Number of jobs started since last reset. This includes backfilled jobs.</dd>
</dl>
<dl> 
<dt><b>Jobs completed</b></dt> 
<dd>Number of jobs completed since last reset.</dd>
</dl>
<dl> 
<dt><b>Jobs canceled</b></dt> 
<dd>Number of jobs canceled since last reset.</dd>
</dl>
<dl> 
<dt><b>Jobs failed</b></dt> 
<dd>Number of jobs failed due to slurmd or other internal issues since last reset.</dd>
</dl>
<dl> 
<dt><b>Job states ts:</b></dt> 
<dd>Lists the timestamp of when the following job state counts were gathered.</dd>
</dl>
<dl> 
<dt><b>Jobs pending:</b></dt> 
<dd>Number of jobs pending at the given time of the time stamp above.</dd>
</dl>
<dl> 
<dt><b>Jobs running:</b></dt> 
<dd>Number of jobs running at the given time of the time stamp above.</dd>
</dl>
<p>The next block of information is related to main scheduling algorithm based on jobs priorities. A scheduling cycle implies to get the job_write_lock lock, then trying to get resources for jobs pending, starting from the most priority one and going in descending order. Once a job can not get the resources the loop keeps going but just for jobs requesting other partitions. Jobs with dependencies or affected by accounts limits are not processed.</p>

<dl> 
<dt><b>Last cycle</b></dt> 
<dd>Time in microseconds for last scheduling cycle.</dd>
</dl>
<dl> 
<dt><b>Max cycle</b></dt> 
<dd>Maximum time in microseconds for any scheduling cycle since last reset.</dd>
</dl>
<dl> 
<dt><b>Total cycles</b></dt> 
<dd>Total run time in microseconds for all scheduling cycles since last reset. Scheduling is performed periodically and (depending upon configuration) when a job is submitted or a job is completed.</dd>
</dl>
<dl> 
<dt><b>Mean cycle</b></dt> 
<dd>Mean time in microseconds for all scheduling cycles since last reset.</dd>
</dl>
<dl> 
<dt><b>Mean depth cycle</b></dt> 
<dd>Mean of cycle depth. Depth means number of jobs processed in a scheduling cycle.</dd>
</dl>
<dl> 
<dt><b>Cycles per minute</b></dt> 
<dd>Counter of scheduling executions per minute.</dd>
</dl>
<dl> 
<dt><b>Last queue length</b></dt> 
<dd>Length of jobs pending queue.</dd>
</dl>
<p>The next block of information is related to backfilling scheduling algorithm. A backfilling scheduling cycle implies to get locks for jobs, nodes and partitions objects then trying to get resources for jobs pending. Jobs are processed based on priorities. If a job can not get resources the algorithm calculates when it could get them obtaining a future start time for the job. Then next job is processed and the algorithm tries to get resources for that job but avoiding to affect the <i>previous ones</i>, and again it calculates the future start time if not current resources available. The backfilling algorithm takes more time for each new job to process since more priority jobs can not be affected. The algorithm itself takes measures for avoiding a long execution cycle and for taking all the locks for too long.</p>

<dl> 
<dt><b>Total backfilled jobs (since last slurm start)</b></dt> 
<dd>Number of jobs started thanks to backfilling since last slurm start.</dd>
</dl>
<dl> 
<dt><b>Total backfilled jobs (since last stats cycle start)</b></dt> 
<dd>Number of jobs started thanks to backfilling since last time stats where reset. By default these values are reset at midnight UTC time.</dd>
</dl>
<dl> 
<dt><b>Total backfilled heterogeneous job components</b></dt> 
<dd>Number of heterogeneous job components started thanks to backfilling since last Slurm start.</dd>
</dl>
<dl> 
<dt><b>Total cycles</b></dt> 
<dd>Number of backfill scheduling cycles since last reset</dd>
</dl>
<dl> 
<dt><b>Last cycle when</b></dt> 
<dd>Time when last backfill scheduling cycle happened in the format &quot;weekday Month MonthDay hour:minute.seconds year&quot;</dd>
</dl>
<dl> 
<dt><b>Last cycle</b></dt> 
<dd>Time in microseconds of last backfill scheduling cycle. It counts only execution time, removing sleep time inside a scheduling cycle when it executes for an extended period time. Note that locks are released during the sleep time so that other work can proceed.</dd>
</dl>
<dl> 
<dt><b>Max cycle</b></dt> 
<dd>Time in microseconds of maximum backfill scheduling cycle execution since last reset. It counts only execution time, removing sleep time inside a scheduling cycle when it executes for an extended period time. Note that locks are released during the sleep time so that other work can proceed.</dd>
</dl>
<dl> 
<dt><b>Mean cycle</b></dt> 
<dd>Mean time in microseconds of backfilling scheduling cycles since last reset.</dd>
</dl>
<dl> 
<dt><b>Last depth cycle</b></dt> 
<dd>Number of processed jobs during last backfilling scheduling cycle. It counts every job even if that job can not be started due to dependencies or limits.</dd>
</dl>
<dl> 
<dt><b>Last depth cycle (try sched)</b></dt> 
<dd>Number of processed jobs during last backfilling scheduling cycle. It counts only jobs with a chance to start using available resources. These jobs consume more scheduling time than jobs which are found can not be started due to dependencies or limits.</dd>
</dl>
<dl> 
<dt><b>Depth Mean</b></dt> 
<dd>Mean count of jobs processed during all backfilling scheduling cycles since last reset. Jobs which are found to be ineligible to run when examined by the backfill scheduler are not counted (e.g. jobs submitted to multiple partitions and already started, jobs which have reached a QOS or account limit such as maximum running jobs for an account, etc).</dd>
</dl>
<dl> 
<dt><b>Depth Mean (try sched)</b></dt> 
<dd>The subset of Depth Mean that the backfill scheduler attempted to schedule.</dd>
</dl>
<dl> 
<dt><b>Last queue length</b></dt> 
<dd>Number of jobs pending to be processed by backfilling algorithm. A job is counted once for each partition it is queued to use. A pending job array will normally be counted as one job (tasks of a job array which have already been started/requeued or individually modified will already have individual job records and are each counted as a separate job).</dd>
</dl>
<dl> 
<dt><b>Queue length Mean</b></dt> 
<dd>Mean count of jobs pending to be processed by backfilling algorithm. A job is counted once for each partition it requested. A pending job array will normally be counted as one job (tasks of a job array which have already been started/requeued or individually modified will already have individual job records and are each counted as a separate job).</dd>
</dl>
<dl> 
<dt><b>Last table size</b></dt> 
<dd>Count of different time slots tested by the backfill scheduler in its last iteration.</dd>
</dl>
<dl> 
<dt><b>Mean table size</b></dt> 
<dd>Mean count of different time slots tested by the backfill scheduler. Larger counts increase the time required for the backfill operation. The table size is influenced by many scheduling parameters, including: bf_min_age_reserve, bf_min_prio_reserve, bf_resolution, and bf_window.</dd>
</dl>
<dl> 
<dt><b>Latency for 1000 calls to gettimeofday()</b></dt> 
<dd>Latency of 1000 calls to the gettimeofday() syscall in microseconds, as measured at controller startup.</dd>
</dl>
<p>The next blocks of information report the most frequently issued remote procedure calls (RPCs), calls made for the Slurmctld daemon to perform some action. The fourth block reports the RPCs issued by message type. You will need to look up those RPC codes in the Slurm source code by looking them up in the file src/common/slurm_protocol_defs.h. The report includes the number of times each RPC is invoked, the total time consumed by all of those RPCs plus the average time consumed by each RPC in microseconds. The fifth block reports the RPCs issued by user ID, the total number of RPCs they have issued, the total time consumed by all of those RPCs plus the average time consumed by each RPC in microseconds. RPCs statistics are collected for the life of the slurmctld process unless explicitly <b>--reset</b>.</p>

<p>The sixth block of information, labeled Pending RPC Statistics, shows information about pending outgoing RPCs on the slurmctld agent queue. The first section of this block shows types of RPCs on the queue and the count of each. The second section shows up to the first 25 individual RPCs pending on the agent queue, including the type and the destination host list. This information is cached and only refreshed on 30 second intervals.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Get and report information. This is the default mode of operation.</dd>
</dl>
<dl> 
<dt><b>-M</b>, <b>--cluster</b>=&lt;<i>string</i>&gt;</dt> 
<dd>The cluster to issue commands to. Only one cluster name may be specified. Note that the <b>slurmdbd</b> must be up for this option to work properly, unless running in a federation with <b>FederationParameters=fed_display</b> configured.</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print description of options and exit.</dd>
</dl>
<dl> 
<dt><b>--json</b>, <b>--json</b>=<i>list</i>, <b>--json</b>=&lt;<i>data_parser</i>&gt;</dt> 
<dd>Dump information as JSON using the default data_parser plugin or explicit data_parser with parameters. Sorting and formatting arguments will be ignored.</dd>
</dl>
<dl> 
<dt><b>--no-trunc</b></dt> 
<dd>Do not truncate long lines to 80 char.</dd>
</dl>
<dl> 
<dt><b>-r</b>, <b>--reset</b></dt> 
<dd>Reset scheduler and RPC counters to 0. Only supported for Slurm operators and administrators.</dd>
</dl>
<dl> 
<dt><b>-i</b>, <b>--sort-by-id</b></dt> 
<dd>Sort Remote Procedure Call (RPC) data by message type ID and user ID.</dd>
</dl>
<dl> 
<dt><b>-t</b>, <b>--sort-by-time</b></dt> 
<dd>Sort Remote Procedure Call (RPC) data by total run time.</dd>
</dl>
<dl> 
<dt><b>-T</b>, <b>--sort-by-time2</b></dt> 
<dd>Sort Remote Procedure Call (RPC) data by average run time.</dd>
</dl>
<dl> 
<dt><b>--usage</b></dt> 
<dd>Print list of options and exit.</dd>
</dl>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print current version number and exit.</dd>
</dl>
<dl> 
<dt><b>--yaml</b>, <b>--yaml</b>=<i>list</i>, <b>--yaml</b>=&lt;<i>data_parser</i>&gt;</dt> 
<dd>Dump information as YAML using the default data_parser plugin or explicit data_parser with parameters. Sorting and formatting arguments will be ignored.</dd>
</dl> <h2>PERFORMANCE</h2>
<p>Executing <b>sdiag</b> sends a remote procedure call to <b>slurmctld</b>. If enough calls from <b>sdiag</b> or other Slurm client commands that send remote procedure calls to the <b>slurmctld</b> daemon come in at once, it can result in a degradation of performance of the <b>slurmctld</b> daemon, possibly resulting in a denial of service.</p>
<p>Do not run <b>sdiag</b> or other Slurm client commands that send remote procedure calls to <b>slurmctld</b> from loops in shell scripts or other programs. Ensure that programs limit calls to <b>sdiag</b> to the minimum necessary for the information you are trying to gather.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>Some <b>sdiag</b> options may be set via environment variables. These environment variables, along with their corresponding options, are listed below. (Note: Command line options will always override these settings.)</p>

<dl> 
<dt><b>SLURM_CLUSTERS</b></dt> 
<dd>Same as <b>--cluster</b></dd>
</dl>
<dl> 
<dt><b>SLURM_CONF</b></dt> 
<dd>The location of the Slurm configuration file.  </dd> 
<dt><b>SLURM_JSON</b></dt> 
<dd>Control JSON serialization:</dd>
</dl> <dl> 
<dt><b>compact</b></dt> 
<dd>Output JSON as compact as possible.</dd>
</dl>
<dl> 
<dt><b>pretty</b></dt> 
<dd>Output JSON in pretty format to make it more readable.</dd>
</dl> 
<dl> 
<dt><b>SLURM_YAML</b></dt> 
<dd>Control YAML serialization:</dd>
</dl> <dl> 
<dt><b>compact</b> Output YAML as compact as possible.</dt> 

</dl>
<dl> 
<dt><b>pretty</b> Output YAML in pretty format to make it more readable.</dt> 

</dl> <h2>COPYING</h2>
<p>Copyright (C) 2010-2011 Barcelona Supercomputing Center. <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p>sinfo(1), squeue(1), scontrol(1), slurm.conf(5),</p>
