---
title: "sge_schedule(5)"
name: "sge_schedule"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_schedule/"
description: "sge_schedule – format of the Grid Engine schedule file"
---

<p>sge_schedule – format of the Grid Engine schedule file</p> <h2>DESCRIPTION</h2>
<p>The <i>schedule</i> file is written by the qmaster when <b>MONITOR=1</b> is set in the <b>params</b> item of <i><a href="/docs/linux/man/5-sched_conf/">sched_conf</a></i>(5).</p>
<p>Note that the file tends to grow rapidly, and should be truncated/rotated, e.g. with <i>logrotate</i>(1). Also it should probably be placed on local disk, not an NFS-mounted filesystem, for instance, because of the large number of small writes it typically gets - e.g. make a symbolic link into the qmaster spool area (assuming that is local).</p>
<p>See <i><a href="/docs/linux/man/1-qsched/">qsched</a></i>(1) for a tool to process the data and produce information on reservations.</p> <h2>FORMAT</h2>
<p>A line containing <br/> <b>::::::::</b> <br/> indicates the start of a scheduling interval. It is followed by lines showing the resource usage considered for the interval. They contain the following fields, delimited by '<b>:</b>'.</p>
<dl> 
<dt><b>job id</b></dt> 
<dd>The numeric job id;</dd> 
<dt><b>task id</b></dt> 
<dd>The task id (1 for serial jobs);</dd> 
<dt><b>reason</b></dt> 
<dd>The for listing the utilization. One of the following, depending on the job's state:</dd>
</dl> <dl> 
<dt><b>RUNNING</b></dt> 
<dd>Running before the interval;</dd> 
<dt><b>SUSPENDED</b></dt> 
<dd>Suspended before the interval;</dd> 
<dt><b>MIGRATING</b></dt> 
<dd>To be preempted/migrated (currently unused);</dd> 
<dt><b>STARTING</b></dt> 
<dd>To be started;</dd> 
<dt><b>RESERVING</b></dt> 
<dd>Having resources reserved through advance or normal resource reservation.</dd>
</dl> <dl> 
<dt><b>start time</b></dt> 
<dd>Start of resource utilization, in seconds after the epoch;</dd> 
<dt><b>end time</b></dt> 
<dd>End of resource utilization, as above;</dd> 
<dt><b>level</b></dt> 
<dd>The level at which resources are considered. One of:</dd>
</dl> <dl> 
<dt><b>Q</b></dt> 
<dd>Queue;</dd> 
<dt><b>H</b></dt> 
<dd>Host;</dd> 
<dt><b>G</b></dt> 
<dd>Global;</dd> 
<dt><b>P</b></dt> 
<dd>Parallel environment.</dd>
</dl> <dl> 
<dt><b>object name</b></dt> 
<dd>Name of the relevant queue, host, parallel environment, or &quot;global&quot;;</dd> 
<dt><b>resource name</b></dt> 
<dd>Complex name in use or being reserved;</dd> 
<dt><b>utilization</b></dt> 
<dd>Amount of the named complex.</dd>
</dl> <h2>FILES</h2>
<p><i>$SGE_ROOT/$SGE_$CELL/common/schedule</i></p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-sched_conf/">sched_conf</a></i>(5), <i><a href="/docs/linux/man/1-qsched/">qsched</a></i>(1).</p>
