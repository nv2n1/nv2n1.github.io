---
title: "sge_pe(5)"
name: "sge_pe"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_pe/"
description: "sge_pe – Grid Engine parallel environment configuration file format"
---

<p>sge_pe – Grid Engine parallel environment configuration file format</p> <h2>DESCRIPTION</h2>
<p>Parallel environments are parallel programming and runtime environments supporting the execution of shared memory or distributed memory parallelized applications. Parallel environments usually require some kind of setup to be operational before starting parallel applications. Examples of common parallel environments are OpenMP on shared memory multiprocessor systems, and Message Passing Interface (MPI) on shared memory or distributed systems.</p>
<p><i>sge_pe</i> allows for the definition of interfaces to arbitrary parallel environments. Once a parallel environment is defined or modified with the <b>-ap</b> or <b>-mp</b> options to <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1) and linked with one or more queues via <i>pe_list</i> in <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5) the environment can be requested for a job via the <b>-pe</b> switch to <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) together with a request for a numeric range of parallel processes to be allocated by the job. Additional <b>-l</b> options may be used to specify more detailed job requirements.</p>
<p>Note, Grid Engine allows backslashes (\) be used to escape newline characters. The backslash and the newline are replaced with a space character before any interpretation.</p> <h2>FORMAT</h2>
<p>The format of a <i>sge_pe</i> file is defined as follows:</p> <h3><b>pe_name</b></h3>
<p>The name of the parallel environment in the format for <i>pe_name</i> in <i><a href="/docs/linux/man/1-sge_types/">sge_types</a></i>(1). To be used in the <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) <b>-pe</b> switch.</p> <h3><b>slots</b></h3>
<p>The total number of slots (normally one per parallel process or thread) allowed to be filled concurrently under the parallel environment. Type is integer, valid values are 0 to 9999999.</p> <h3><b>user_lists</b></h3> <h3><b>xuser_lists</b></h3>
<p>A comma-separated list of user access list names (see <i><a href="/docs/linux/man/5-access_list/">access_list</a></i>(5)).</p>
<p>Each user contained in at least one of the <b>user_lists</b> access lists has access to the parallel environment. If the <b>user_lists</b> parameter is set to NONE (the default) any user has access if not explicitly excluded via the <b>xuser_lists</b> parameter.</p>
<p>Each user contained in at least one of the <b>xuser_lists</b> access lists is not allowed to access the parallel environment. If the <b>xuser_lists</b> parameter is set to NONE (the default) any user has access.</p>
<p>If a user is contained both in an access list in <b>xuser_lists</b> and <b>user_lists</b> the user is denied access to the parallel environment.</p> <h3><b>start_proc_args</b></h3> <h3><b>stop_proc_args</b></h3>
<p>The command line respectively of a startup or shutdown procedure (an executable command, plus possible arguments) for the parallel environment, or &quot;none&quot; for no procedure (typically for tightly integrated PEs). The command line is started directly, not in a shell. An optional prefix &quot;<i>user</i><b>@</b>&quot; specifies the username under which the procedure is to be started. In that case see the SECURITY section below concerning security issues running as a privileged user.</p>
<p>The startup procedure is invoked by <i><a href="/docs/linux/man/8-sge_shepherd/">sge_shepherd</a></i>(8) on the master node of the job prior to executing the job script. Its purpose is to setup the parallel environment according to its needs. The shutdown procedure is invoked by <i><a href="/docs/linux/man/8-sge_shepherd/">sge_shepherd</a></i>(8) after the job script has finished. Its purpose is to stop the parallel environment and to remove it from all participating systems. The standard output of the procedure is redirected to the file <i>REQUEST</i>.po<i>JID</i> in the job's working directory (see <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1)), with <i>REQUEST</i> being the name of the job as displayed by <i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1), and <i>JID</i> being the job's identification number. Likewise, the standard error output is redirected to <i>REQUEST</i>.pe<i>JID</i>. If the <b>-e</b> or <b>-o</b> options are given on job submission, the PE error and standard output is merged into the paths specified.</p>
<p>The following special variables, expanded at runtime, can be used (besides any other strings which have to be interpreted by the start and stop procedures) to constitute a command line:</p>
<dl> 
<dt><i>$pe_hostfile</i></dt> 
<dd>The pathname of a file containing a detailed description of the layout of the parallel environment to be setup by the start-up procedure. Each line of the file refers to a host on which parallel processes are to be run. The first entry of each line denotes the hostname, the second entry the number of parallel processes to be run on the host, the third entry the name of the queue. The entries are separated by spaces. If <b>-binding pe</b> is specified on job submission, the fourth column is the core binding specification as colon-separated socket-core pairs, like &quot;0,0:0,1&quot;, meaning the first core on the first socket and the second core on the first socket can be used for binding. Otherwise it will be &quot;UNDEFINED&quot;. With the obsolete queue <b>processors</b> specification the fourth entry could be a multi-processor configuration (or &quot;&lt;NULL&gt;&quot;).</dd> 
<dt><i>$host</i></dt> 
<dd>The name of the host on which the startup or stop procedures are run.</dd> 
<dt><i>$ja_task_id</i></dt> 
<dd>The array job task index (0 if not an array job).</dd> 
<dt><i>$job_owner</i></dt> 
<dd>The user name of the job owner.</dd> 
<dt><i>$job_id</i></dt> 
<dd>Grid Engine's unique job identification number.</dd> 
<dt><i>$job_name</i></dt> 
<dd>The name of the job.</dd> 
<dt><i>$pe</i></dt> 
<dd>The name of the parallel environment in use.</dd> 
<dt><i>$pe_slots</i></dt> 
<dd>Number of slots granted for the job.</dd> 
<dt><i>$processors</i></dt> 
<dd>The <b>processors</b> string as contained in the queue configuration (see <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5)) of the master queue (the queue in which the startup and stop procedures are run).</dd> 
<dt><i>$queue</i></dt> 
<dd>The cluster queue of the master queue instance.</dd> 
<dt><i>$sge_cell</i></dt> 
<dd>The SGE_CELL environment variable (useful for locating files).</dd> 
<dt><i>$sge_root</i></dt> 
<dd>The SGE_ROOT environment variable (useful for locating files).</dd> 
<dt><i>$stdin_path</i></dt> 
<dd>The standard input path.</dd> 
<dt><i>$stderr_path</i></dt> 
<dd>The standard error path.</dd> 
<dt><i>$stdout_path</i></dt> 
<dd>The standard output path.</dd> 
<dt><i>$merge_stderr</i></dt> 
 
<dt><i>$fs_stdin_host</i></dt> 
 
<dt><i>$fs_stdin_path</i></dt> 
 
<dt><i>$fs_stdin_tmp_path</i></dt> 
 
<dt><i>$fs_stdin_file_staging</i></dt> 
 
<dt><i>$fs_stdout_host</i></dt> 
 
<dt><i>$fs_stdout_path</i></dt> 
 
<dt><i>$fs_stdout_tmp_path</i></dt> 
 
<dt><i>$fs_stdout_file_staging</i></dt> 
 
<dt><i>$fs_stderr_host</i></dt> 
 
<dt><i>$fs_stderr_path</i></dt> 
 
<dt><i>$fs_stderr_tmp_path</i></dt> 
 
<dt><i>$fs_stderr_file_staging</i></dt> 

</dl>
<p>The start and stop commands are run with the same environment setting as that of the job to be started afterwards (see <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1)).</p> <h3><b>allocation_rule</b></h3>
<p>The allocation rule is interpreted by the scheduler thread and helps the scheduler to decide how to distribute parallel processes among the available machines. If, for instance, a parallel environment is built for shared memory applications only, all parallel processes have to be assigned to a single machine, no matter how many suitable machines are available. If, however, the parallel environment follows the distributed memory paradigm, an even distribution of processes among machines may be favorable, as may packing processes onto the minimum number of machines.</p>
<p>The current version of the scheduler only understands the following allocation rules:</p>
<dl> 
<dt><i>int</i></dt> 
<dd>An integer, fixing the number of processes per host. If it is 1, all processes have to reside on different hosts. If the special name <b>$pe_slots</b> is used, the full range of processes as specified with the <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) <b>-pe</b> switch has to be allocated on a single host (no matter what value belonging to the range is finally chosen for the job to be allocated).</dd> 
<dt><b>$fill_up</b></dt> 
<dd>Starting from the best suitable host/queue, all available slots are allocated. Further hosts and queues are &quot;filled up&quot; as long as a job still requires slots for parallel tasks.</dd> 
<dt><b>$round_robin</b></dt> 
<dd>From all suitable hosts, a single slot is allocated until all tasks requested by the parallel job are dispatched. If more tasks are requested than suitable hosts are found, allocation starts again from the first host. The allocation scheme walks through suitable hosts in a most-suitable-first order.</dd>
</dl> <h3><b>control_slaves</b></h3>
<p>This parameter can be set to TRUE or FALSE (the default). It indicates whether Grid Engine is the creator of the slave tasks of a parallel application via <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) and <i><a href="/docs/linux/man/8-sge_shepherd/">sge_shepherd</a></i>(8) and thus has full control over all processes in a parallel application (&quot;tight integration&quot;). This enables:</p>
<ul> <li>resource limits are enforced for all tasks, even on slave hosts;</li> <li>resource consumption is properly accounted on all hosts;</li> <li>proper control of tasks, with no need to write a customized terminate method to ensure that whole job is finished on <i>qdel</i> and that tasks are properly reaped in the case of abnormal job termination;</li> <li>all tasks are started with the appropriate nice value which was configured as <b>priority</b> in the queue configuration;</li> <li>propagation of the job environment to slave hosts, e.g. so that they write into the appropriate per-job temporary directory specified by TMPDIR, which is created on each host and properly cleaned up.</li>
</ul>
<p>To gain control over the slave tasks of a parallel application, a sophisticated PE interface is required, which works closely together with Grid Engine facilities, typically interpreting the Grid Engine hostfile and starting remote tasks with <i>qrsh</i>(1) and its <b>-inherit</b> option. See, for instance, the <b>$SGE_ROOT/mpi</b> directory and the howto pages ⟨URL: http://arc.liv.ac.uk/SGE/howto/#Tight%20Integration%20of%20Parallel%20Libraries ⟩.</p>
<p>Please set the <b>control_slaves</b> parameter to false for all other PE interfaces.</p> <h3><b>job_is_first_task</b></h3>
<p>The <b>job_is_first_task</b> parameter can be set to TRUE or FALSE. A value of TRUE indicates that the Grid Engine job script already contains one of the tasks of the parallel application (and the number of slots reserved for the job is the number of slots requested with the -pe switch). FALSE indicates that the job script (and its child processes) is not part of the parallel program, just being used to kick off the tasks that do the work; then the number of slots reserved for the job in the master queue is increased by 1, as indicated by <i>qstat</i>/<i>qhost</i>.</p>
<p>This should be TRUE for the common modern MPI implementations with tight integration. Consider if the allocation rule is <b>$fill_up</b>, and a job is allocated only a single slot on the master host; then one of the MPI processes actually runs in that slot, and should be accounted as such, so the job is the first task.</p>
<p>If wallclock accounting is used (<b>execd_params</b> <b>ACCT_RESERVED_USAGE</b> <br/> and/or <b>SHARETREE_RESERVED_USAGE</b> Is <b>TRUE</b>) and <b>control_slaves</b> is set to FALSE, the <b>job_is_first_task</b> parameter influences the accounting for the job: A value of TRUE means that accounting for CPU and requested memory gets multiplied by the number of slots requested with the -pe switch. FALSE means the accounting information gets multiplied by number of slots + 1. Otherwise, the only significant effect of the parameter is on the display of the job.</p> <h3><b>urgency_slots</b></h3>
<p>For pending jobs with a slot range PE request with different minimum and maximum, the number of slots they will actually use is not determined. This setting specifies the method to be used by Grid Engine to assess the number of slots such jobs might finally get.</p>
<p>The assumed slot allocation has a meaning when determining the resource-request-based priority contribution for numeric resources as described in <i><a href="/docs/linux/man/5-sge_priority/">sge_priority</a></i>(5) and is displayed when <i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1) is run without <b>-g t</b> option.</p>
<p>The following methods are supported:</p>
<dl> 
<dt><i>int</i></dt> 
<dd>The specified integer number is directly used as prospective slot amount.</dd> 
<dt><b>min</b></dt> 
<dd>The slot range minimum is used as prospective slot amount. If no lower bound is specified with the range, 1 is assumed.</dd> 
<dt><b>max</b></dt> 
<dd>The slot range maximum is used as prospective slot amount. If no upper bound is specified with the range, the absolute maximum possible due to the PE's <b>slots</b> setting is assumed.</dd> 
<dt><b>avg</b></dt> 
<dd>The average of all numbers occurring within the job's PE range request is assumed.</dd>
</dl> <h3><b>accounting_summary</b></h3>
<p>This parameter is only checked if <b>control_slaves</b> (see above) is set to TRUE and thus Grid Engine is the creator of the slave tasks of a parallel application via <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) and <i><a href="/docs/linux/man/8-sge_shepherd/">sge_shepherd</a></i>(8). In this case, accounting information is available for every single slave task started by Grid Engine.</p>
<p>The <b>accounting_summary</b> parameter can be set to TRUE or FALSE. A value of TRUE indicates that only a single accounting record is written to the <i><a href="/docs/linux/man/5-accounting/">accounting</a></i>(5) file, containing the accounting summary of the whole job, including all slave tasks, while a value of FALSE indicates an individual <i><a href="/docs/linux/man/5-accounting/">accounting</a></i>(5) record is written for every slave task, as well as for the master task.</p>
<p><b>Note:</b> When running tightly integrated jobs with <i>SHARETREE_RESERVED_USAGE</i> set, and <i>accounting_summary</i> enabled in the parallel environment, reserved usage will only be reported by the master task of the parallel job. No per-parallel task usage records will be sent from execd to qmaster, which can significantly reduce load on the qmaster when running large, tightly integrated parallel jobs. However, this removes the only post-hoc information about which hosts a job used.</p> <h3><b>qsort_args </b><i>library qsort-function </i>[<i>arg1 </i>...]<i></i></h3>
<p>Specifies a method for specifying the queues/hosts and order that should be used to schedule a parallel job. For details, and the API, consult the header file <i>$SGE_ROOT/include/sge_pqs_api.h</i>. <i>library</i> is the path to the qsort dynamic library, <i>qsort-function</i> is the name of the qsort function implemented by the library, and the <i>arg</i>s are arguments passed to <i>qsort</i>. Substitutions from the hard requested resource list for the job are made for any strings of the form $<i>resource</i>, where <i>resource</i> is the full name of the resource as defined in the <i><a href="/docs/linux/man/5-complex/">complex</a></i>(5) list. If <i>resource</i> is not requested in the job, a null string is substituted.</p> <h2>RESTRICTIONS</h2>
<p><b>Note</b> that the functionality of the start and stop procedures remains the full responsibility of the administrator configuring the parallel environment. Grid Engine will invoke these procedures and evaluate their exit status. A non-zero exit status will put the queue into an error state. If the start procedure has a non-zero exit status, the job will be re-queued.</p> <h2>SECURITY</h2>
<p>If <b>start_proc_args</b>, or <b>stop_proc_args</b> is specified with a <i>user</i><b>@</b> prefix, the same considerations apply as for the prolog and epilog, as described in the SECURITY section of <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5).</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i>sge__types</i>(1), <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1), <i><a href="/docs/linux/man/1-qdel/">qdel</a></i>(1), <i><a href="/docs/linux/man/1-qmod/">qmod</a></i>(1), <i>qrsh</i>(1), <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1), <i><a href="/docs/linux/man/5-access_list/">access_list</a></i>(5), <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5), <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8), <i><a href="/docs/linux/man/8-sge_shepherd/">sge_shepherd</a></i>(8).</p> <h2>FILES</h2>
<p><i>$SGE_ROOT/include/sge_pqs_api.h</i></p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
