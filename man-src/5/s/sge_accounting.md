---
title: "sge_accounting(5)"
name: "sge_accounting"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_accounting/"
description: "accounting – Grid Engine accounting file format"
---

<p>accounting – Grid Engine accounting file format</p> <h2>DESCRIPTION</h2>
<p>An accounting record is written to the Grid Engine accounting file <i>$SGE_ROOT/$SGE_CELL/common/reporting</i> for each finished job if <b>accounting=true</b> is specified in the <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5) <b>reporting_params</b>. This occurs at intervals of the <b>accounting_flush_time</b> specified in the same place. The accounting file is processed by <i><a href="/docs/linux/man/1-qacct/">qacct</a></i>(1) to derive accounting statistics.</p>
<p>If output to the <i><a href="/docs/linux/man/5-reporting/">reporting</a></i>(5) file is enabled, accounting records containing similar data are written there. They include &quot;intermediate&quot; records written at midnight for long-running jobs, not just ones written at the end of the jobs, and so may be more appropriate to process for some purposes than the accounting file.</p> <h2>FORMAT</h2>
<p>Each job is represented by a line in the accounting file. Empty lines, and lines which contain one character or less are ignored by <i>qacct</i>. Accounting record entries are separated by colon (':') characters. The entries denote in their order of appearance:</p> <h3><b>1. qname</b></h3>
<p>Name of the cluster queue in which the job has run.</p> <h3><b>2. hostname</b></h3>
<p>Name of the execution host.</p> <h3><b>3. group</b></h3>
<p>The effective group id of the job owner when executing the job.</p> <h3><b>4. owner</b></h3>
<p>Owner of the Grid Engine job.</p> <h3><b>5. job_name</b></h3>
<p>Job name.</p> <h3><b>6. </b><b>job_number</b><b></b></h3>
<p>Job identifier (job number).</p> <h3><b>7. account</b></h3>
<p>An account string as specified by the <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) or <i><a href="/docs/linux/man/1-qalter/">qalter</a></i>(1) <b>-A</b> option.</p> <h3><b>8. priority</b></h3>
<p>Priority value assigned to the job, corresponding to the <b>priority</b> parameter in the queue configuration (see <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5)).</p> <h3><b>9. submission_time</b></h3>
<p>Submission time in seconds since the Unix epoch (1970-01-01 00:00:00 UTC).</p> <h3><b>10. start_time</b></h3>
<p>Start time in seconds since the epoch.</p> <h3><b>11. end_time</b></h3>
<p>End time in seconds since the epoch.</p> <h3><b>12. failed</b></h3>
<p>Indicates the problem which occurred in case a job failed (at the system level, as opposed to the job script or binary having non-zero exit status, see below). Possibly the job could not be started on the execution host (e.g. because the owner of the job did not have a valid account on that machine), or didn't finish successfully (e.g. because an execution host crashed). If Grid Engine tries to start a job multiple times, there may be multiple entries in the reporting file corresponding to the same job ID. See <i><a href="/docs/linux/man/5-sge_status/">sge_status</a></i>(5) for a list.</p> <h3><b>13. exit_status</b></h3>
<p>Exit status of the job script (or Grid Engine-specific status in case of certain error conditions). The exit status is determined by following the normal shell conventions. If the command terminates normally the value of the command is its exit status. However, in the case that the command exits abnormally, a value of 0200 (octal), 128 (decimal) is added to the value of the command to make up the exit status.</p>
<p>For example: If a job dies through signal 9 (SIGKILL) - probably issued by Grid Engine through <i><a href="/docs/linux/man/1-qdel/">qdel</a></i>(1), or because the job exceeded time or memory hard limits - then the exit status is 128 + 9 = 137. The reason Grid Engine killed a job is recorded in the execd <i>messages</i> file at &quot;W&quot; or &quot;I&quot; level, depending on why it was killed.</p> <h3><b>14. ru_wallclock</b></h3>
<p>Difference between <b>end_time</b> and <b>start_time</b> (see above), except that if the job fails, it is zero.</p> <h3><b>15.</b> <b>ru_utime</b></h3> <h3><b>16.</b> <b>ru_stime</b></h3> <h3><b>17.</b> <b>ru_maxrss</b></h3> <h3><b>18.</b> <b>ru_ixrss</b></h3> <h3><b>19.</b> <b>ru_ismrss</b></h3> <h3><b>20.</b> <b>ru_idrss</b></h3> <h3><b>21.</b> <b>ru_isrss</b></h3> <h3><b>22.</b> <b>ru_minflt</b></h3> <h3><b>23.</b> <b>ru_majflt</b></h3> <h3><b>24.</b> <b>ru_nswap</b></h3> <h3><b>25.</b> <b>ru_inblock</b></h3> <h3><b>26.</b> <b>ru_oublock</b></h3> <h3><b>27.</b> <b>ru_msgsnd</b></h3> <h3><b>28.</b> <b>ru_msgrcv</b></h3> <h3><b>29.</b> <b>ru_nsignals</b></h3> <h3><b>30.</b> <b>ru_nvcsw</b></h3> <h3><b>31.</b> <b>ru_nivcsw</b></h3>
<p>These entries follow the contents of the standard Unix rusage structure as described in <i><a href="/docs/linux/man/2-getrusage/">getrusage</a></i>(2). Depending on the operating system where the job was executed, some of the fields may be 0.</p> <h3><b>32. project</b></h3>
<p>The project which was assigned to the job.</p> <h3><b>33. department</b></h3>
<p>The department which was assigned to the job.</p> <h3><b>34. granted_pe</b></h3>
<p>The parallel environment which was selected for the job.</p> <h3><b>35. slots</b></h3>
<p>The number of slots which were dispatched to the job by the scheduler.</p> <h3><b>36. task_number</b></h3>
<p>Array job task index number.</p> <h3><b>37. cpu</b></h3>
<p>The CPU time usage in seconds. The value may be affected by the ACCT_RESERVED_USAGE execd parameter (see <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5)).</p> <h3><b>38. mem</b></h3>
<p>The integral memory usage in Gbytes seconds. The value may be affected by the ACCT_RESERVED_USAGE execd parameter (see <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5)).</p> <h3><b>39. io</b></h3>
<p>The amount of data transferred in input/output operations in GB (if available, otherwise 0). On Linux, this is summed over calls to <i><a href="/docs/linux/man/2-read/">read</a></i>(2), <i><a href="/docs/linux/man/2-pread/">pread</a></i>(2), <i><a href="/docs/linux/man/2-write/">write</a></i>(2), and <i><a href="/docs/linux/man/2-pwrite/">pwrite</a></i>(2); thus it includes i/o via cache, and may not reflect data actually written to filing system.</p> <h3><b>40. category</b></h3>
<p>A string specifying the job category. This contains a space-separated pseudo options list for the job, with components as follows:</p>
<dl> 
<dt><b>-U</b> <i>user_list</i></dt> 
<dd>An owner/group ACL list composed from <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5), <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5), And <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5) <b>user_lists</b>/<b>xuser_lists</b> entries. Entries from <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5) are not considered since they can only cause a job to be accepted/rejected at submit time. Omitted if there are no such configuration entries.</dd> 
<dt><b>-P</b> <i>project_list</i></dt> 
<dd>Like <b>-U</b>, but for <b>project</b>/<b>xproject</b> entries.</dd> 
<dt><b>-u</b> <i>owner</i></dt> 
<dd>The owner's user name, if it was referenced in any RQS (see <i><a href="/docs/linux/man/5-sge_resource_quota/">sge_resource_quota</a></i>(5)). Omitted if there was no such reference.</dd> 
<dt><b>-q</b> <i>queue_list</i></dt> 
<dd>The hard queue list (only if one was specified).</dd> 
<dt><b>-masterq</b> <i>queue_list</i></dt> 
<dd>The master queue list (only if one was specified).</dd> 
<dt><b>-l</b> <i>resource_list</i></dt> 
<dd>The hard resource list (only if hard resources were specified).</dd> 
<dt><b>-soft -l</b> <i>resource_list</i></dt> 
<dd>The soft resource list (only if soft resources were specified).</dd> 
<dt><b>-pe</b> <i>pe_name pe_range</i></dt> 
<dd>The parallel environment specified for the job (only for parallel jobs).</dd> 
<dt><b>-ckpt </b><i>ckpt_name</i><b></b></dt> 
<dd>The job's checkpointing environment (only if one was specified).</dd> 
<dt><b>-I </b><i>y</i><b></b></dt> 
<dd>Present only for interactive jobs.</dd> 
<dt><b>-ar </b><i>ar_id</i><b></b></dt> 
<dd>The advance reservation into which the job was submitted (only if one was specified).</dd>
</dl> <h3><b>41. iow</b></h3>
<p>The input/output wait time in seconds (if available, otherwise 0).</p> <h3><b>42. pe_taskid</b></h3>
<p>If this identifier is not equal to <b>NONE</b>, the task was part of a parallel job, and was passed to Grid Engine via the <b>qrsh</b> <b>-inherit</b> interface. Such records are not produced if the PE's <b>accounting_summary</b> parameter is false (see <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5)).</p> <h3><b>43. maxvmem</b></h3>
<p>The maximum vmem size in bytes. The value may be affected by the ACCT_RESERVED_USAGE execd parameter (see <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5)).</p> <h3><b>44. arid</b></h3>
<p>Advance reservation identifier. If the job used the resources of an advance reservation, then this field contains a positive integer identifier; otherwise the value is &quot;<b>0</b>&quot;.</p> <h3><b>45.</b> <b>ar_sub_time</b></h3>
<p>Advance reservation submission time if the job uses the resources of an advance reservation; otherwise &quot;<b>0</b>&quot;.</p> <h2>FILES</h2>
<p><i>$SGE_ROOT/$SGE_CELL/common/accounting</i></p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-qacct/">qacct</a></i>(1), <i><a href="/docs/linux/man/1-qalter/">qalter</a></i>(1), <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1), <i><a href="/docs/linux/man/2-getrusage/">getrusage</a></i>(2), <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5), <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5), <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5), <i><a href="/docs/linux/man/5-sge_status/">sge_status</a></i>(5), <i><a href="/docs/linux/man/5-reporting/">reporting</a></i>(5).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
