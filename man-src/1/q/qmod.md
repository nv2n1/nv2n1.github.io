---

title: "qmod(1)"
name: "qmod"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qmod/"
description: "qmod – modify a Grid Engine queue and running job"
---

<p>qmod – modify a Grid Engine queue and running job</p> <h2>SYNTAX</h2>
<p><b>qmod</b> [<i>options</i>] [<i>wc_job_range_list</i>|<i>wc_queue_list</i>]</p> <h2>DESCRIPTION</h2>
<p><i>Qmod</i> enables users classified as <i>owners</i> (see <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5) for details) of a workstation to modify the state of Grid Engine queues for their machine as well as the state of their own jobs. A manager/operator, or root, can execute <i>qmod</i> for any queue and job in a cluster, but only from administrative hosts. Find additional information concerning <i>wc_queue_list</i> and <i>wc_job_list</i> in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
 
<dt><b>--clear</b></dt> 
<dd><b>Note:</b> Deprecated, may be removed in future release. Please use the <b>-cj</b> or <b>-cq</b> switch instead. <br/> Clears the error state of the specified jobs(s)/queue(s).</dd> 
<dt><b>-cj</b></dt> 
 
<dt><b>--clearjob</b></dt> 
<dd>Clears the error state of the specified jobs(s).</dd> 
<dt><b>-cq</b></dt> 
 
<dt><b>--clearqueue</b></dt> 
<dd>Clears the error state of the specified queue(s).</dd> 
<dt><b>-d</b></dt> 
 
<dt><b>--disable</b></dt> 
<dd>Disables the queue(s), i.e. no further jobs are dispatched to disabled queues while jobs already executing in these queues are allowed to finish.</dd> 
<dt><b>-e</b></dt> 
 
<dt><b>--enable</b></dt> 
<dd>Enables the queue(s).</dd> 
<dt><b>-f</b></dt> 
 
<dt><b>--force</b></dt> 
<dd>Force the modification action for the queue despite the apparent current state of the queue. For example if a queue appears to be suspended but the job execution seems to be continuing, the manager/operator can force a suspend operation on the jobs. In any case, the queue or job status will be set, even if the <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) controlling the queues/jobs cannot be reached. Requires manager/operator privileges.</dd> 
<dt><b>-help</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Prints a listing of all options.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--reschedule</b></dt> 
<dd><b>Note:</b> Deprecated, may be removed in future release. Please use the <b>-rj</b> or <b>-rq</b> switch instead. <br/> If applied to queues, reschedules all jobs currently running in this queue. If applied to running jobs, reschedules the jobs. Requires root or manager privileges. In order for a job to be rescheduled, it, or the queue in which it is executing must have the rerun flag activated. (See -r option in the <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) man page and the <i>rerun</i> option in the <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5) man page for more information.) Additional restrictions apply for parallel and checkpointing jobs. (See the <i>reschedule_unknown</i> description in the <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5) man page for details).</dd> 
<dt><b>-rj</b></dt> 
 
<dt><b>--reschedulejob</b></dt> 
<dd>If applied to running jobs, reschedules the jobs. Requires root or manager privileges.</dd> 
<dt><b>-rq</b></dt> 
 
<dt><b>--reschedulequeue</b></dt> 
<dd>Reschedules all jobs currently running in the specified queues. Requires root or manager privileges.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--suspend</b></dt> 
<dd><b>Note:</b> Deprecated, may be removed in future release. Please use the <b>-sj</b> or <b>-sq</b> switch instead. <br/> If applied to queues, suspends the queues and any jobs which might be active in them. If applied to running jobs, suspends the jobs.</dd> 
<dt><b>-sj</b></dt> 
 
<dt><b>--suspendjob</b></dt> 
<dd>If applied to running jobs, suspends the jobs. If a job is both suspended explicitly and via suspension of its queue, a subsequent unsuspend of the queue will not release the suspension state on the job.</dd> 
<dt><b>-sq</b></dt> 
 
<dt><b>--suspendqueue</b></dt> 
<dd>Suspends the specified queues and any jobs which might be active in them.</dd> 
<dt><b>-us</b></dt> 
 
<dt><b>--unsuspend</b></dt> 
<dd><b>Note:</b> Deprecated, may be removed in future release. Please use the <b>-usj</b> or <b>-usq</b> switch instead. <br/> If applied to queues, unsuspends the queues and any jobs which might be active in them. If applied to jobs, unsuspends the jobs.</dd> 
<dt><b>-usj</b></dt> 
 
<dt><b>--unsuspendjob</b></dt> 
<dd>Unsuspends the specified jobs. If a job is both suspended explicitly and via suspension of its queue, a subsequent unsuspend of the queue will not release the suspension state on the job.</dd> 
<dt><b>-usq</b></dt> 
 
<dt><b>--unsuspendqueue</b></dt> 
<dd>Unsuspends the specified queues and any jobs which might be active in them.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell. To address a Grid Engine cell <i>qmod</i> uses (in the order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p>
 <dl> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, specifies that debug information should be written to stderr. In addition the level of detail in which debug information is generated is defined.</dd> 
<dt><b>SGE_QMASTER_PORT</b></dt> 
<dd>If set, specifies the tcp port on which <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry for the service &quot;sge_qmaster&quot; instead to define that port.</dd>
</dl> <h2>FILES</h2>
<pre><i>&lt;sge_root&gt;/&lt;cell&gt;/common/act_qmaster</i>
	Grid Engine master host file</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-sge_ckpt/">sge_ckpt</a></i>(1), <i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1), <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5), <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8), <i><a href="/docs/linux/man/1-sge_types/">sge_types</a></i>(1).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
