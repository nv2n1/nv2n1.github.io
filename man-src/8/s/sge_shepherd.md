---
title: "sge_shepherd(8)"
name: "sge_shepherd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sge_shepherd/"
description: "sge_shepherd – Grid Engine single job-controlling agent"
---

<p>sge_shepherd – Grid Engine single job-controlling agent</p> <h2>SYNOPSIS</h2>
<pre><code>sge_shepherd</code></pre><h2>DESCRIPTION</h2>
<p><i>sge_shepherd</i> provides the parent process functionality for a single Grid Engine job. The parent functionality is necessary on UNIX systems to retrieve resource usage information (see <i><a href="/docs/linux/man/2-getrusage/">getrusage</a></i>(2)) after a job has finished. In addition, the <i>sge_shepherd</i> forwards signals to the job, such for suspension, enabling, termination, and the Grid Engine checkpointing signal (see <i><a href="/docs/linux/man/1-sge_ckpt/">sge_ckpt</a></i>(1) and <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5) for details).</p>
<p>The <i>sge_shepherd</i> receives information about the job to be started from the <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8). During the execution of the job it actually starts up to 5 child processes. First a prolog script is run if this feature is enabled by the <b>prolog</b> parameter in the cluster configuration. (See <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5).) Next a parallel environment startup procedure is run if the job is a parallel job. (See <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5) for more information.) After that, the job itself is run, followed by a parallel environment shutdown procedure for parallel jobs, and finally an epilog script if requested by the <b>epilog</b> parameter in the cluster configuration. The prolog and epilog scripts, as well as the parallel environment startup and shutdown procedures, are to be provided by the Grid Engine administrator and are intended for site-specific actions to be taken before and after execution of the actual user job.</p>
<p>After the job has finished and the epilog script is processed, <i>sge_shepherd</i> retrieves resource usage statistics about the job, places them in a job-specific subdirectory of the <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) spool directory for reporting through <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8), and finishes.</p>
<p><i>sge_shepherd</i> also places an exit status file in the spool directory. This exit status can be viewed with qacct -j JobId (see <i><a href="/docs/linux/man/1-qacct/">qacct</a></i>(1)); it is not the exit status of <i>sge_shepherd</i> itself but of one of the methods executed by <i>sge_shepherd.</i> This exit status can have several meanings, depending on the method in which an error occurred (if any). The possible methods are: prolog, parallel start, job, parallel stop, epilog, suspend, restart, terminate, clean, migrate, and checkpoint.</p>
<p>The following exit values are returned:</p>
<dl> 
<dt>0</dt> 
<dd>All methods: Operation was executed successfully.</dd> 
<dt>99</dt> 
<dd>Job script, prolog and epilog: When <i>FORBID_RESCHEDULE</i> is not set in the configuration (see <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5)), the job gets re-queued. Otherwise see &quot;Other&quot;.</dd> 
<dt>100</dt> 
<dd>Job script, prolog and epilog: When <i>FORBID_APPERROR</i> is not set in the configuration (see <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5)), the job gets re-queued. Otherwise see &quot;Other&quot;.</dd> 
<dt>Other</dt> 
<dd>Job script: This is the exit status of the job itself. No action is taken upon this exit status because the meaning of this exit status is not known. <br/> Prolog, epilog and parallel start: The queue is set to error state and the job is re-queued. <br/> Parallel stop: The queue is set to error state, but the job is not re-queued. It is assumed that the job itself ran successfully and only the clean up script failed. <br/> Suspend, restart, terminate, clean, and migrate: Always successful. <br/> Checkpoint: Success, except for kernel checkpointing: checkpoint was not successful, did not happen (but migration will happen).</dd>
</dl>
<p>For the meaning of the return codes of the shepherd itself (which are interpreted by <i><a href="/docs/linux/man/1-qacct/">qacct</a></i>(1)) see <i><a href="/docs/linux/man/5-sge_status/">sge_status</a></i>(5).</p> <h2>RESTRICTIONS</h2>
<p><i>sge_shepherd</i> should not be invoked manually, but only by <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8).</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell. To address a Grid Engine cell <i>sge_execd</i> uses (in the order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p>
 <dl> 
<dt><b>SGE_ENABLE_COREDUMP</b></dt> 
<dd>If set, enable core dumps on Linux when the admin_user is not root. Linux normally disables core dumps when the daemon has changed uid or gid. Setting SGE_ENABLE_COREDUMP in sge_execd's environment defeats that to enable core dumps for debugging if they are otherwise allowed. This is typically not a big hazard with SGE, since most information is exposed in the spool area anyhow. Dumps will appear in the qmaster spool directory, which need not be world-readable. <br/> On Solaris, <i>coreadm</i>(1) may be used to enable such dumps.</dd> 
<dt><b>SGE_CGROUP_DIR</b></dt> 
<dd>If Linux cgroups handling is enabled, this variable names a directory under the cgroup mount point in which to create job-specific directories. The default is <b>sge.</b><i>SGE_CELL</i> so, for instance, the cpuset cgroup for a job might be <b>/sys/fs/cgroup/cpuset/sge.default/123</b>.</dd>
</dl> <h2>FILES</h2>
<p><b>sgepasswd</b> contains a list of user names and their corresponding encrypted passwords. If available, the password file will be used by <b>sge_shepherd</b><b>. To change the contents of this file please use the</b> <b></b><b>sgepasswd</b><b> command. It is not advised to change that file</b> <b>manually.</b></p>
<pre><i>&lt;execd_spool&gt;/job_dir/&lt;job_id&gt;</i>	job specific directory
<i>&lt;sge_root&gt;/&lt;cell&gt;/common/sgepasswd</i>
	Password information used on Microsoft Windows hosts.  See
<i>sgepasswd</i>(5).</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5), <i><a href="/docs/linux/man/5-sge_status/">sge_status</a></i>(5), <i><a href="/docs/linux/man/5-remote_startup/">remote_startup</a></i>(5), <i><a href="/docs/linux/man/5-sgepasswd/">sgepasswd</a></i>(5), <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
