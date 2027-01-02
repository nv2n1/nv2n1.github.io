---
title: "squeue(1)"
name: "squeue"
section: "1"
letter: "s"
url: "/docs/linux/man/1-squeue/"
description: "squeue – view information about jobs located in the Slurm scheduling queue."
---

<p>squeue – view information about jobs located in the Slurm scheduling queue.</p>
 <h2>SYNOPSIS</h2>
<pre><code>squeue [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>squeue</b> is used to view job and job step information for jobs managed by Slurm.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--account</b>=&lt;<i>account_list</i>&gt;</dt> 
<dd>Specify the accounts of the jobs to view. Accepts a comma separated list of account names. This has no effect when listing job steps.</dd>
</dl>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Display information about jobs and job steps in all partitions. This causes information to be displayed about partitions that are configured as hidden, partitions that are unavailable to a user's group, and federated jobs that are in a &quot;revoked&quot; state.</dd>
</dl>
<dl> 
<dt><b>-r</b>, <b>--array</b></dt> 
<dd>Display one job array element per line. Without this option, the display will be optimized for use with job arrays (pending job array elements will be combined on one line of output with the array index values printed using a regular expression).</dd>
</dl>
<dl> 
<dt><b>-M</b>, <b>--clusters</b>=&lt;<i>cluster_name</i>&gt;</dt> 
<dd>Clusters to issue commands to. Multiple cluster names may be comma separated. A value of '<i>all</i>' will query to run on all clusters. Note that the <b>slurmdbd</b> must be up for this option to work properly, unless running in a federation with either <b>FederationParameters=fed_display</b> configured or the <b>--federation</b> option set. This option implicitly sets the <b>--local</b> option.</dd>
</dl>
<dl> 
<dt><b>--expand-patterns</b></dt> 
<dd>Expand any filename patterns from in <b>StdOut</b>, <b>StdErr</b> and <b>StdIn</b>. Fields that map to a range of values will use the first value of the range. For example &quot;%t&quot; for task id will be replaced by &quot;0&quot;.</dd>
</dl>
<dl> 
<dt><b>--federation</b></dt> 
<dd>Show jobs from the federation if a member of one.</dd>
</dl>
<dl> 
<dt><b>-o</b>, <b>--format</b>=&lt;<i>output_format</i>&gt;</dt> 
<dd>Specify the information to be displayed, its size and position (right or left justified). Also see the <b>-O</b>, <b>--Format</b>=&lt;<i>output_format</i>&gt; option described below (which supports less flexibility in formatting, but supports access to all fields). If the command is executed in a federated cluster environment and information about more than one cluster is to be displayed and the <b>-h, --noheader</b> option is used, then the cluster name will be displayed before the default output formats shown below. <p>The default formats with various options are:</p> </dd>
</dl> <dl> 
<dt><i>default</i></dt> 
<dd>&quot;%.18i %.9P %.8j %.8u %.2t %.10M %.6D %R&quot;</dd>
</dl>
<dl> 
<dt><i>-l, --long</i></dt> 
<dd>&quot;%.18i %.9P %.8j %.8u %.8T %.10M %.9l %.6D %R&quot;</dd>
</dl>
<dl> 
<dt><i>-s, --steps</i></dt> 
<dd>&quot;%.15i %.8j %.9P %.8u %.9M %N&quot;</dd>
</dl> <p>The format of each field is &quot;%[[.]size]type[suffix]&quot;</p> <dl> 
<dt><i>size</i></dt> 
<dd>Minimum field size. If no size is specified, whatever is needed to print the information will be used.</dd>
</dl>
<dl> 
<dt><i>.</i></dt> 
<dd>Indicates the output should be right justified and size must be specified. By default output is left justified.</dd>
</dl>
<dl> 
<dt><i>suffix</i></dt> 
<dd>Arbitrary string to append to the end of the field.</dd>
</dl> <p>Note that many of these <i>type</i> specifications are valid only for jobs while others are valid only for job steps. Valid <i>type</i> specifications include:</p> <dl> 
<dt><b>%all</b></dt> 
<dd>Print all fields available for this data type with a vertical bar separating each field.</dd>
</dl>
<dl> 
<dt><b>%a</b></dt> 
<dd>Account associated with the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%A</b></dt> 
<dd>Number of tasks created by a job step. This reports the value of the <b>srun --ntasks</b> option. (Valid for job steps only)</dd>
</dl>
<dl> 
<dt><b>%A</b></dt> 
<dd>Job id. This will have a unique value for each element of job arrays. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%B</b></dt> 
<dd>Executing (batch) host. For an allocated session, this is the host on which the session is executing (i.e. the node from which the <b>srun</b> or the <b>salloc</b> command was executed). For a batch job, this is the node executing the batch script. In the case of a typical Linux cluster, this would be the compute node zero of the allocation.</dd>
</dl>
<dl> 
<dt><b>%c</b></dt> 
<dd>Minimum number of CPUs (processors) per node requested by the job. This reports the value of the <b>srun --mincpus</b> option with a default value of zero. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%C</b></dt> 
<dd>Number of CPUs (processors) requested by the job or allocated to it if already running. As a job is completing this number will reflect the current number of CPUs allocated. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%d</b></dt> 
<dd>Minimum size of temporary disk space (in MiB) requested by the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%D</b></dt> 
<dd>Number of nodes allocated to the job or the minimum number of nodes required by a pending job. The actual number of nodes allocated to a pending job may exceed this number if the job specified a node range count (e.g. minimum and maximum node counts) or the job specifies a processor count instead of a node count. As a job is completing this number will reflect the current number of nodes allocated. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%e</b></dt> 
<dd>Time at which the job ended or is expected to end (based upon its time limit). (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%E</b></dt> 
<dd>Job dependencies remaining. This job will not begin execution until these dependent jobs complete. In the case of a job that can not run due to job dependencies never being satisfied, the full original job dependency specification will be reported. Once a dependency is satisfied, it is removed from the job. A value of NULL implies this job has no dependencies. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%f</b></dt> 
<dd>Features required by the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%F</b></dt> 
<dd>Job array's job ID. This is the base job ID. For non-array jobs, this is the job ID. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%g</b></dt> 
<dd>Group name of the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%G</b></dt> 
<dd>Group ID of the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%h</b></dt> 
<dd>Oversubscribe disposition for the job (<b>OVER_SUBSCRIBE</b> column): &quot;YES&quot; if the job requested <b>--oversubscribe</b>; &quot;NO&quot; otherwise; &quot;OK&quot; if the partition allows oversubscription (without the job disabling it) when the job did not request <b>--oversubscribe</b>. This does not encode exclusivity; see the <b>Exclusive</b> field below. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%H</b></dt> 
<dd>Number of sockets per node requested by the job. This reports the value of the <b>srun --sockets-per-node</b> option. When --sockets-per-node has not been set, &quot;*&quot; is displayed. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%i</b></dt> 
<dd>Job or job step id. In the case of job arrays, the job ID format will be of the form &quot;&lt;base_job_id&gt;_&lt;index&gt;&quot;. By default, the job array index field size will be limited to 64 bytes. Use the environment variable SLURM_BITSTR_LEN to specify larger field sizes. (Valid for jobs and job steps) In the case of heterogeneous job allocations, the job ID format will be of the form &quot;#+#&quot; where the first number is the &quot;heterogeneous job leader&quot; and the second number the zero origin offset for each component of the job.</dd>
</dl>
<dl> 
<dt><b>%I</b></dt> 
<dd>Number of cores per socket requested by the job. This reports the value of the <b>srun --cores-per-socket</b> option. When --cores-per-socket has not been set, &quot;*&quot; is displayed. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%j</b></dt> 
<dd>Job or job step name. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>%J</b></dt> 
<dd>Number of threads per core requested by the job. This reports the value of the <b>srun --threads-per-core</b> option. When --threads-per-core has not been set, &quot;*&quot; is displayed. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%k</b></dt> 
<dd>Comment associated with the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%K</b></dt> 
<dd>Job array index. By default, this field size will be limited to 64 bytes. Use the environment variable SLURM_BITSTR_LEN to specify larger field sizes. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%l</b></dt> 
<dd>Time limit of the job or job step in days-hours:minutes:seconds. The value may be &quot;NOT_SET&quot; if not yet established or &quot;UNLIMITED&quot; for no limit. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>%L</b></dt> 
<dd>Time left for the job to execute in days-hours:minutes:seconds. This value is calculated by subtracting the job's time used from its time limit. The value may be &quot;NOT_SET&quot; if not yet established or &quot;UNLIMITED&quot; for no limit. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%m</b></dt> 
<dd>Minimum size of memory (in MiB) requested by the job. (Valid for jobs only) If memory was request per CPU, or per GPU the value is shown with the assumption that at least one CPU, GPU will be allocated respectively.</dd>
</dl>
<dl> 
<dt><b>%M</b></dt> 
<dd>Time used by the job or job step in days-hours:minutes:seconds. The days and hours are printed only as needed. For job steps this field shows the elapsed time since execution began and thus will be inaccurate for job steps which have been suspended. Clock skew between nodes in the cluster will cause the time to be inaccurate. If the time is obviously wrong (e.g. negative), it displays as &quot;INVALID&quot;. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>%n</b></dt> 
<dd>List of node names explicitly requested by the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%N</b></dt> 
<dd>List of nodes allocated to the job or job step. In the case of a <i>COMPLETING</i> job, the list of nodes will comprise only those nodes that have not yet been returned to service. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>%o</b></dt> 
<dd>The command to be executed.</dd>
</dl>
<dl> 
<dt><b>%O</b></dt> 
<dd>Are contiguous nodes requested by the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%p</b></dt> 
<dd>Priority of the job (converted to a floating point number between 0.0 and 1.0). Also see <b>%Q</b>. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%P</b></dt> 
<dd>Partition of the job or job step. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>%q</b></dt> 
<dd>Quality of service associated with the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%Q</b></dt> 
<dd>Priority of the job (generally a very large unsigned integer). Also see <b>%p</b>. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%r</b></dt> 
<dd>The reason a job is in its current state. See the <b>JOB REASON CODES</b> section below for more information. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%R</b></dt> 
<dd>For pending jobs: the reason a job has not been started by the scheduler is printed within parenthesis. For terminated jobs with failure: an explanation as to why the job failed is printed within parenthesis. For all other job states: the list of allocate nodes. See the <b>JOB REASON CODES</b> section below for more information. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%s</b></dt> 
<dd>SLUID (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%S</b></dt> 
<dd>Actual or expected start time of the job or job step. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>%t</b></dt> 
<dd>Job state in compact form. See the <b>JOB STATE CODES</b> section below for a list of possible states. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%T</b></dt> 
<dd>Job state in extended form. See the <b>JOB STATE CODES</b> section below for a list of possible states. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%u</b></dt> 
<dd>User name for a job or job step. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>%U</b></dt> 
<dd>User ID for a job or job step. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>%v</b></dt> 
<dd>Reservation for the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%V</b></dt> 
<dd>The job's submission time.</dd>
</dl>
<dl> 
<dt><b>%w</b></dt> 
<dd>Workload Characterization Key (wckey). (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%W</b></dt> 
<dd>Licenses requested by the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%x</b></dt> 
<dd>List of node names explicitly excluded by the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%X</b></dt> 
<dd>Count of cores reserved on each node for system use (core specialization). (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%y</b></dt> 
<dd>Nice value (adjustment to a job's scheduling priority). (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%Y</b></dt> 
<dd>For pending jobs, a list of the nodes expected to be used when the job is started.</dd>
</dl>
<dl> 
<dt><b>%z</b></dt> 
<dd>Number of requested sockets, cores, and threads (S:C:T) per node for the job. When (S:C:T) has not been set, &quot;*&quot; is displayed. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>%Z</b></dt> 
<dd>The job's working directory.</dd>
</dl>
<dl> 
<dt><b>-O</b>, <b>--Format</b>=&lt;<i>output_format</i>&gt;</dt> 
<dd>Specify the information to be displayed. Also see the <b>-o</b>, <b>--format</b>=&lt;<i>output_format</i>&gt; option described above (which supports greater flexibility in formatting, but does not support access to all fields because we ran out of letters). Requests a comma separated list of job information to be displayed. <p>The format of each field is &quot;type[:[.][size][suffix]]&quot;</p> </dd>
</dl> <dl> 
<dt><i>size</i></dt> 
<dd>Minimum field size. If no size is specified, 20 characters will be allocated to print the information.</dd>
</dl>
<dl> 
<dt><i>.</i></dt> 
<dd>Indicates the output should be right justified and size must be specified. By default output is left justified.</dd>
</dl>
<dl> 
<dt><i>suffix</i></dt> 
<dd>Arbitrary string to append to the end of the field.</dd>
</dl> <p>Note that many of these <i>type</i> specifications are valid only for jobs while others are valid only for job steps. Valid <i>type</i> specifications include:</p> <dl> 
<dt><b>Account</b></dt> 
<dd>Print the account associated with the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>AccrueTime</b></dt> 
<dd>Print the accrue time associated with the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>admin_comment</b></dt> 
<dd>Administrator comment associated with the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>AllocNodes</b></dt> 
<dd>Print the nodes allocated to the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>AllocSID</b></dt> 
<dd>Print the session ID used to submit the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>ArrayJobID</b></dt> 
<dd>Prints the job ID of the job array. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>ArrayTaskID</b></dt> 
<dd>Prints the task ID of the job array. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>AssocID</b></dt> 
<dd>Prints the ID of the job association. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>BatchFlag</b></dt> 
<dd>Prints whether the batch flag has been set. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>BatchHost</b></dt> 
<dd>Executing (batch) host. For an allocated session, this is the host on which the session is executing (i.e. the node from which the <b>srun</b> or the <b>salloc</b> command was executed). For a batch job, this is the node executing the batch script. In the case of a typical Linux cluster, this would be the compute node zero of the allocation. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>BoardsPerNode</b></dt> 
<dd>Prints the number of boards per node allocated to the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>BurstBuffer</b></dt> 
<dd>Burst Buffer specification (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>BurstBufferState</b></dt> 
<dd>Burst Buffer state (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Cluster</b></dt> 
<dd>Name of the cluster that is running the job or job step.</dd>
</dl>
<dl> 
<dt><b>ClusterFeature</b></dt> 
<dd>Cluster features required by the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Command</b></dt> 
<dd>The command to be executed. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Comment</b></dt> 
<dd>Comment associated with the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Contiguous</b></dt> 
<dd>Are contiguous nodes requested by the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Container</b></dt> 
<dd>OCI container bundle path.</dd>
</dl>
<dl> 
<dt><b>ContainerID</b></dt> 
<dd>OCI container assigned ID.</dd>
</dl>
<dl> 
<dt><b>ContainerType</b></dt> 
<dd>Job container type for job.</dd>
</dl>
<dl> 
<dt><b>Cores</b></dt> 
<dd>Number of cores per socket requested by the job. This reports the value of the <b>srun --cores-per-socket</b> option. When <b>--cores-per-socket</b> has not been set, &quot;*&quot; is displayed. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>CoreSpec</b></dt> 
<dd>Count of cores reserved on each node for system use (core specialization). (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>CPUFreq</b></dt> 
<dd>Prints the frequency of the allocated CPUs. (Valid for job steps only)</dd>
</dl>
<dl> 
<dt><b>cpus-per-task</b></dt> 
<dd>Prints the number of CPUs per tasks allocated to the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>cpus-per-tres</b></dt> 
<dd>Print the memory required per trackable resources allocated to the job or job step.</dd>
</dl>
<dl> 
<dt><b>CronJob</b></dt> 
<dd>Print Yes/No depending on whether the job has been generated by scrontab or not. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Deadline</b></dt> 
<dd>Prints the deadline affected to the job (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>DelayBoot</b></dt> 
<dd>Delay boot time. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Dependency</b></dt> 
<dd>Job dependencies remaining. This job will not begin execution until these dependent jobs complete. In the case of a job that can not run due to job dependencies never being satisfied, the full original job dependency specification will be reported. Once a dependency is satisfied, it is removed from the job. A value of NULL implies this job has no dependencies. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>DerivedEC</b></dt> 
<dd>The highest exit code returned by the job's job steps (srun invocations). Following the colon is the signal that caused the process to terminate if it was terminated by a signal. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>EligibleTime</b></dt> 
<dd>Time the job is eligible for running. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>EndTime</b></dt> 
<dd>The time of job termination, actual or expected. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Exclusive</b></dt> 
<dd>Exclusive disposition for the job (<b>EXCLUSIVE</b> column). (Valid for jobs only). Possible values:</dd>
</dl> <dl> 
<dt><b>MCS</b>: only jobs with the same MCS label may share a node (job submitted</dt> 
<dd>with <b>--exclusive=mcs</b>).</dd> 
<dt><b>NO</b>: no exclusivity.</dt> 
 
<dt><b>NODE</b>: whole-node allocation (job submitted with <b>--exclusive</b>, or</dt> 
<dd>partition <b>Exclusive=NODE</b>).</dd> 
<dt><b>TOPO</b>: only one job per topology segment (job submitted with</dt> 
<dd><b>--exclusive=topo</b>, or partition <b>Exclusive=TOPO</b>). Same tokens as the <b>Exclusive</b> field in <b>scontrol show job</b>.</dd> 
<dt><b>USER</b>: only one user's jobs may share a node (job submitted with</dt> 
<dd><b>--exclusive=user</b>, or partition <b>Exclusive=USER</b>).</dd>
</dl>
<dl> 
<dt><b>ExcNodes</b></dt> 
<dd>The nodes requested to be excluded when allocating this job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>exit_code</b></dt> 
<dd>The exit code returned by the job, typically as set by the exit() function. Following the colon is the signal that caused the process to terminate if it was terminated by a signal. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Feature</b></dt> 
<dd>Features required by the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>GroupID</b></dt> 
<dd>Group ID of the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>GroupName</b></dt> 
<dd>Group name of the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>HetJobID</b></dt> 
<dd>Job ID of the heterogeneous job leader.</dd>
</dl>
<dl> 
<dt><b>HetJobIDSet</b></dt> 
<dd>Expression identifying all components job IDs within a heterogeneous job.</dd>
</dl>
<dl> 
<dt><b>HetJobOffset</b></dt> 
<dd>Zero origin offset within a collection of heterogeneous job components.</dd>
</dl>
<dl> 
<dt><b>JobArrayID</b></dt> 
<dd>Job array's job ID. This is the base job ID. For non-array jobs, this is the job ID. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>JobID</b></dt> 
<dd>Job ID. This will have a unique value for each element of job arrays and each component of heterogeneous jobs. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>LastSchedEval</b></dt> 
<dd>Prints the last time the job was evaluated for scheduling. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Licenses</b></dt> 
<dd>Licenses requested by the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>LicensesAlloc</b></dt> 
<dd>Licenses allocated to the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>MaxCPUs</b></dt> 
<dd>Prints the max number of CPUs allocated to the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>MaxNodes</b></dt> 
<dd>Prints the max number of nodes allocated to the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>MCSLabel</b></dt> 
<dd>Prints the MCS_label of the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>mem-per-tres</b></dt> 
<dd>Print the memory (in MiB) required per trackable resources allocated to the job or job step.</dd>
</dl>
<dl> 
<dt><b>MinCpus</b></dt> 
<dd>Minimum number of CPUs (processors) per node requested by the job. This reports the value of the <b>srun --mincpus</b> option with a default value of zero. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>MinMemory</b></dt> 
<dd>Minimum size of memory (in MiB) requested by the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>MinTime</b></dt> 
<dd>Minimum time limit of the job (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>MinTmpDisk</b></dt> 
<dd>Minimum size of temporary disk space (in MiB) requested by the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Name</b></dt> 
<dd>Job or job step name. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>Network</b></dt> 
<dd>The network that the job is running on. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>Nice</b></dt> 
<dd>Nice value (adjustment to a job's scheduling priority). (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>NodeList</b></dt> 
<dd>List of nodes allocated to the job or job step. In the case of a <i>COMPLETING</i> job, the list of nodes will comprise only those nodes that have not yet been returned to service. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Nodes</b></dt> 
<dd>List of nodes allocated to the job or job step. In the case of a <i>COMPLETING</i> job, the list of nodes will comprise only those nodes that have not yet been returned to service. (Valid job steps only)</dd>
</dl>
<dl> 
<dt><b>NTPerBoard</b></dt> 
<dd>The number of tasks per board allocated to the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>NTPerCore</b></dt> 
<dd>The number of tasks per core allocated to the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>NTPerNode</b></dt> 
<dd>The number of tasks per node allocated to the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>NTPerSocket</b></dt> 
<dd>The number of tasks per socket allocated to the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>NumCPUs</b></dt> 
<dd>Number of CPUs (processors) requested by the job or allocated to it if already running. As a job is completing, this number will reflect the current number of CPUs allocated. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>NumNodes</b></dt> 
<dd>Number of nodes allocated to the job or the minimum number of nodes required by a pending job. The actual number of nodes allocated to a pending job may exceed this number if the job specified a node range count (e.g. minimum and maximum node counts) or the job specifies a processor count instead of a node count. As a job is completing this number will reflect the current number of nodes allocated. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>NumTasks</b></dt> 
<dd>Number of tasks requested by a job or job step. This reports the value of the <b>--ntasks</b> option. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>Origin</b></dt> 
<dd>Cluster name where federated job originated from. (Valid for federated jobs only)</dd>
</dl>
<dl> 
<dt><b>OriginRaw</b></dt> 
<dd>Cluster ID where federated job originated from. (Valid for federated jobs only)</dd>
</dl>
<dl> 
<dt><b>OverSubscribe</b></dt> 
<dd>Same values as <b>%h</b> / <b>OVER_SUBSCRIBE</b>: &quot;YES&quot;, &quot;NO&quot;, or &quot;OK&quot;. See <b>%h</b> above. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Partition</b></dt> 
<dd>Partition of the job or job step. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>PendingTime</b></dt> 
<dd>The time (in seconds) between start time and submit time of the job. If the job has not started yet, then the time (in seconds) between now and the submit time of the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>PreemptTime</b></dt> 
<dd>The preempt time for the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Prefer</b></dt> 
<dd>The preferred features of a pending job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Priority</b></dt> 
<dd>Priority of the job (converted to a floating point number between 0.0 and 1.0). Also see <b>prioritylong</b>. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>PriorityLong</b></dt> 
<dd>Priority of the job (generally a very large unsigned integer). Also see <b>priority</b>. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Profile</b></dt> 
<dd>Profile of the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>QOS</b></dt> 
<dd>Quality of service associated with the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Reason</b></dt> 
<dd>The reason a job is in its current state. See the <b>JOB REASON CODES</b> section below for more information. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>ReasonList</b></dt> 
<dd>For pending jobs: the reason a job is waiting for execution is printed within parenthesis. For terminated jobs with failure: an explanation as to why the job failed is printed within parenthesis. For all other job states: the list of allocate nodes. See the <b>JOB REASON CODES</b> section below for more information. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Reboot</b></dt> 
<dd>Indicates if the allocated nodes should be rebooted before starting the job. (Valid on jobs only)</dd>
</dl>
<dl> 
<dt><b>ReqNodes</b></dt> 
<dd>List of node names explicitly requested by the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>ReqSwitch</b></dt> 
<dd>The max number of requested switches by for the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Requeue</b></dt> 
<dd>Prints whether the job will be requeued on failure. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Reservation</b></dt> 
<dd>Reservation for the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>ResizeTime</b></dt> 
<dd>The amount of time changed for the job to run. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>RestartCnt</b></dt> 
<dd>The number of restarts for the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>ResvPort</b></dt> 
<dd>Reserved ports of the job. (Valid for job steps only)</dd>
</dl>
<dl> 
<dt><b>SchedNodes</b></dt> 
<dd>For pending jobs, a list of the nodes expected to be used when the job is started. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>SCT</b></dt> 
<dd>Number of requested sockets, cores, and threads (S:C:T) per node for the job. When (S:C:T) has not been set, &quot;*&quot; is displayed. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>SegmentSize</b></dt> 
<dd>Segment size requested by the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>SiblingsActive</b></dt> 
<dd>Cluster names of where federated sibling jobs exist. (Valid for federated jobs only)</dd>
</dl>
<dl> 
<dt><b>SiblingsActiveRaw</b></dt> 
<dd>Cluster IDs of where federated sibling jobs exist. (Valid for federated jobs only)</dd>
</dl>
<dl> 
<dt><b>SiblingsViable</b></dt> 
<dd>Cluster names of where federated sibling jobs are viable to run. (Valid for federated jobs only)</dd>
</dl>
<dl> 
<dt><b>SiblingsViableRaw</b></dt> 
<dd>Cluster IDs of where federated sibling jobs viable to run. (Valid for federated jobs only)</dd>
</dl>
<dl> 
<dt><b>Sluid</b></dt> 
<dd>The Slurm Lexicographically-sortable Unique Identifier assigned to the job. This value remains constant during the lifetime of the job, even after a resize. Note that the accounting database tracks a separate SLUID per accounting record that changes on resize or requeue.</dd>
</dl>
<dl> 
<dt><b>Sockets</b></dt> 
<dd>Number of sockets per node requested by the job. This reports the value of the <b>srun --sockets-per-node</b> option. When <b>--sockets-per-node</b> has not been set, &quot;*&quot; is displayed. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>SPerBoard</b></dt> 
<dd>Number of sockets per board allocated to the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>StartTime</b></dt> 
<dd>Actual or expected start time of the job or job step. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>State</b></dt> 
<dd>Job state in extended form. See the <b>JOB STATE CODES</b> section below for a list of possible states. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>StateCompact</b></dt> 
<dd>Job state in compact form. See the <b>JOB STATE CODES</b> section below for a list of possible states. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>STDERR</b></dt> 
<dd>The directory for standard error to output to. (Valid for jobs and steps)</dd>
</dl>
<dl> 
<dt><b>STDIN</b></dt> 
<dd>The directory for standard in. (Valid for jobs and steps)</dd>
</dl>
<dl> 
<dt><b>STDOUT</b></dt> 
<dd>The directory for standard out to output to. (Valid for jobs and steps)</dd>
</dl>
<dl> 
<dt><b>StepID</b></dt> 
<dd>Job or job step ID. In the case of job arrays, the job ID format will be of the form &quot;&lt;base_job_id&gt;_&lt;index&gt;&quot;. (Valid for job steps only)</dd>
</dl>
<dl> 
<dt><b>StepName</b></dt> 
<dd>Job step name. (Valid for job steps only)</dd>
</dl>
<dl> 
<dt><b>StepState</b></dt> 
<dd>The state of the job step. (Valid for job steps only)</dd>
</dl>
<dl> 
<dt><b>SubmitTime</b></dt> 
<dd>The time that the job was submitted at. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>system_comment</b></dt> 
<dd>System comment associated with the job. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>Threads</b></dt> 
<dd>Number of threads per core requested by the job. This reports the value of the <b>srun --threads-per-core</b> option. When <b>--threads-per-core</b> has not been set, &quot;*&quot; is displayed. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>TimeLeft</b></dt> 
<dd>Time left for the job to execute in days-hours:minutes:seconds. This value is calculated by subtracting the job's time used from its time limit. The value may be &quot;NOT_SET&quot; if not yet established or &quot;UNLIMITED&quot; for no limit. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>TimeLimit</b></dt> 
<dd>Timelimit for the job or job step. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>TimeUsed</b></dt> 
<dd>Time used by the job or job step in days-hours:minutes:seconds. The days and hours are printed only as needed. For job steps this field shows the elapsed time since execution began and thus will be inaccurate for job steps which have been suspended. Clock skew between nodes in the cluster will cause the time to be inaccurate. If the time is obviously wrong (e.g. negative), it displays as &quot;INVALID&quot;. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>tres-alloc</b></dt> 
<dd>Print the trackable resources allocated to the job if running. If not running, then print the trackable resources requested by the job.</dd>
</dl>
<dl> 
<dt><b>tres-bind</b></dt> 
<dd>Print the trackable resources task binding requested by the job or job step.</dd>
</dl>
<dl> 
<dt><b>tres-freq</b></dt> 
<dd>Print the trackable resources frequencies requested by the job or job step.</dd>
</dl>
<dl> 
<dt><b>tres-per-job</b></dt> 
<dd>Print the trackable resources requested by the job.</dd>
</dl>
<dl> 
<dt><b>tres-per-node</b></dt> 
<dd>Print the trackable resources per node requested by the job or job step.</dd>
</dl>
<dl> 
<dt><b>tres-per-socket</b></dt> 
<dd>Print the trackable resources per socket requested by the job or job step.</dd>
</dl>
<dl> 
<dt><b>tres-per-step</b></dt> 
<dd>Print the trackable resources requested by the job step.</dd>
</dl>
<dl> 
<dt><b>tres-per-task</b></dt> 
<dd>Print the trackable resources per task requested by the job or job step.</dd>
</dl>
<dl> 
<dt><b>UserID</b></dt> 
<dd>User ID for a job or job step. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>UserName</b></dt> 
<dd>User name for a job or job step. (Valid for jobs and job steps)</dd>
</dl>
<dl> 
<dt><b>Wait4Switch</b></dt> 
<dd>The amount of time to wait for the desired number of switches. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>WCKey</b></dt> 
<dd>Workload Characterization Key (wckey). (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>WorkDir</b></dt> 
<dd>The job's working directory. (Valid for jobs only)</dd>
</dl>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a help message describing all options <b>squeue</b>.</dd>
</dl>
<dl> 
<dt><b>--hide</b></dt> 
<dd>Do not display information about jobs and job steps in all partitions. By default, information about partitions that are configured as hidden or are not available to the user's group will not be displayed (i.e. this is the default behavior).</dd>
</dl>
<dl> 
<dt><b>-i</b>, <b>--iterate</b>=&lt;<i>seconds</i>&gt;</dt> 
<dd>Repeatedly gather and report the requested information at the interval specified (in seconds). By default, prints a time stamp with the header.</dd>
</dl>
<dl> 
<dt><b>-j</b>, <b>--jobs</b>[=&lt;<i>job_id_list</i>&gt;]</dt> 
<dd>Specify a comma separated list of job IDs to display. Defaults to all jobs. The <b>--jobs</b>=&lt;<i>job_id_list</i>&gt; option may be used in conjunction with the <b>--steps</b> option to print step information about specific jobs. Note: If a list of job IDs is provided, the jobs are displayed even if they are on hidden partitions. Since this option's argument is optional, for proper parsing the single letter option must be followed immediately with the value and not include a space between them. For example &quot;-j1008&quot; and not &quot;-j 1008&quot;. The job ID format is &quot;job_id[_array_id]&quot;. A SLUID may also be used in place of a numeric job ID. Performance of the command can be measurably improved for systems with large numbers of jobs when a single job ID is specified. By default, this field size will be limited to 64 bytes. Use the environment variable SLURM_BITSTR_LEN to specify larger field sizes.</dd>
</dl>
<dl> 
<dt><b>--json</b>, <b>--json</b>=<i>list</i>, <b>--json</b>=&lt;<i>data_parser</i>&gt;</dt> 
<dd>Dump information as JSON using the default data_parser plugin or explicit data_parser with parameters. All information is dumped, even if it would normally not be. Sorting and formatting arguments passed to other options are ignored; however, most filtering arguments are still used.</dd>
</dl>
<dl> 
<dt><b>-L</b>, <b>--licenses</b>=&lt;<i>license_list</i>&gt;</dt> 
<dd>Request jobs requesting or using one or more of the named licenses. The license list consists of a comma separated list of license names.</dd>
</dl>
<dl> 
<dt><b>--local</b></dt> 
<dd>Show only jobs local to this cluster. Ignore other clusters in this federation (if any). Overrides --federation.</dd>
</dl>
<dl> 
<dt><b>-l</b>, <b>--long</b></dt> 
<dd>Report more of the available information for the selected jobs or job steps, subject to any constraints specified.</dd>
</dl>
<dl> 
<dt><b>--me</b></dt> 
<dd>Equivalent to <b>--user=&lt;my username&gt;</b>.</dd>
</dl>
<dl> 
<dt><b>-n</b>, <b>--name</b>=&lt;<i>name_list</i>&gt;</dt> 
<dd>Request jobs or job steps having one of the specified names. The list consists of a comma separated list of job names.</dd>
</dl>
<dl> 
<dt><b>--noconvert</b></dt> 
<dd>Don't convert units from their original type (e.g. 2048M won't be converted to 2G).</dd>
</dl>
<dl> 
<dt><b>-w</b>, <b>--nodelist</b>=&lt;<i>hostlist</i>&gt;</dt> 
<dd>Report only on jobs allocated to the specified node or list of nodes. This may either be the <b>NodeName</b> or <b>NodeHostname</b> as defined in <b>slurm.conf(5)</b> in the event that they differ. A node_name of <b>localhost</b> is mapped to the current host name.</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--noheader</b></dt> 
<dd>Do not print a header on the output.</dd>
</dl>
<dl> 
<dt><b>--notme</b></dt> 
<dd>Opposite of <b>--me</b>; only display jobs that are not from the invoking user.</dd>
</dl>
<dl> 
<dt><b>--only-job-state</b></dt> 
<dd>Only query for the job state. Query utilizes RPC that only retains JobID and State information, reducing work required by slurmctld to respond.</dd>
</dl>
<dl> 
<dt><b>-p</b>, <b>--partition</b>=&lt;<i>part_list</i>&gt;</dt> 
<dd>Specify the partitions of the jobs or steps to view. Accepts a comma separated list of partition names.</dd>
</dl>
<dl> 
<dt><b>-P</b>, <b>--priority</b></dt> 
<dd>For pending jobs submitted to multiple partitions, list the job once per partition. In addition, if jobs are sorted by priority, consider both the partition and job priority. This option can be used to produce a list of pending jobs in the same order considered for scheduling by Slurm with appropriate additional options (e.g. &quot;--sort=-p,i --states=PD&quot;).</dd>
</dl>
<dl> 
<dt><b>-q</b>, <b>--qos</b>=&lt;<i>qos_list</i>&gt;</dt> 
<dd>Specify the qos(s) of the jobs or steps to view. Accepts a comma separated list of qos's.</dd>
</dl>
<dl> 
<dt><b>-R</b>, <b>--reservation</b>=&lt;<i>reservation_list</i>&gt;</dt> 
<dd>Specify the reservations of the jobs to view. Accepts a comma separated list of reservation names. Jobs matching any reservation will satisfy the filter (logic works like an OR).</dd>
</dl>
<dl> 
<dt><b>--running-over</b>=&lt;<i>time</i>&gt;</dt> 
<dd>Display only jobs that have been running over the amount of specified time. Acceptable time formats include &quot;minutes&quot;, &quot;minutes:seconds&quot;, &quot;hours:minutes:seconds&quot;, &quot;days-hours&quot;, &quot;days-hours:minutes&quot; and &quot;days-hours:minutes:seconds&quot;.</dd>
</dl>
<dl> 
<dt><b>--running-under</b>=&lt;<i>time</i>&gt;</dt> 
<dd>Display only jobs that have been running under the amount of specified time. Acceptable time formats include &quot;minutes&quot;, &quot;minutes:seconds&quot;, &quot;hours:minutes:seconds&quot;, &quot;days-hours&quot;, &quot;days-hours:minutes&quot; and &quot;days-hours:minutes:seconds&quot;.</dd>
</dl>
<dl> 
<dt><b>--sibling</b></dt> 
<dd>Show all sibling jobs on a federated cluster. Implies --federation.</dd>
</dl>
<dl> 
<dt><b>-S</b>, <b>--sort</b>=&lt;<i>sort_list</i>&gt;</dt> 
<dd>Specification of the order in which records should be reported. This uses the same field specification as the &lt;output_format&gt;. The long format option &quot;cluster&quot; can also be used to sort jobs or job steps by cluster name (e.g. federated jobs). Multiple sorts may be performed by listing multiple sort fields separated by commas. The field specifications may be preceded by &quot;+&quot; or &quot;-&quot; for ascending (default) and descending order respectively. For example, a sort value of &quot;P,U&quot; will sort the records by partition name then by user id. The default value of sort for jobs is &quot;P,t,-p&quot; (increasing partition name then within a given partition by increasing job state and then decreasing priority). The default value of sort for job steps is &quot;P,i&quot; (increasing partition name then within a given partition by increasing step id).</dd>
</dl>
<dl> 
<dt><b>--start</b></dt> 
<dd>Report the expected start time and resources to be allocated for pending jobs in order of increasing start time. This is equivalent to the following options: <b>--format=&quot;%.18i %.9P %.8j %.8u %.2t %.19S %.6D %20Y %R&quot;</b>, <b>--sort=S</b> and <b>--states=PENDING</b>. Any of these options may be explicitly changed as desired by combining the <b>--start</b> option with other option values (e.g. to use a different output format). The expected start time of pending jobs is only available if the Slurm is configured to use the backfill scheduling plugin.</dd>
</dl>
<dl> 
<dt><b>-t</b>, <b>--states</b>=&lt;<i>state_list</i>&gt;</dt> 
<dd>Specify the states of jobs to view. Accepts a comma separated list of state names or &quot;all&quot;. If &quot;all&quot; is specified then jobs of all states will be reported. If no state is specified then pending, running, and completing jobs are reported. See the <b>JOB STATE CODES</b> section below for a list of valid states. Both extended and compact forms are valid. Note the <b>&lt;state_list&gt;</b> supplied is case insensitive (&quot;pd&quot; and &quot;PD&quot; are equivalent).</dd>
</dl>
<dl> 
<dt><b>-s</b>, <b>--steps</b>[=&lt;<i>step_list</i>&gt;]</dt> 
<dd>Specify the job steps to view. This flag indicates that a comma separated list of job steps to view follows without an equal sign (see examples). The job step format is &quot;job_id[_array_id].step_id&quot;. Defaults to all job steps. Since this option's argument is optional, for proper parsing the single letter option must be followed immediately with the value and not include a space between them. For example &quot;-s1008.0&quot; and not &quot;-s 1008.0&quot;.</dd>
</dl>
<dl> 
<dt><b>--usage</b></dt> 
<dd>Print a brief help message listing the <b>squeue</b> options.</dd>
</dl>
<dl> 
<dt><b>-u</b>, <b>--user</b>=&lt;<i>user_list</i>&gt;</dt> 
<dd>Request jobs or job steps from a comma separated list of users. The list can consist of user names or user id numbers. Performance of the command can be measurably improved for systems with large numbers of jobs when a single user is specified.</dd>
</dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Report details of squeues actions.</dd>
</dl>
<dl> 
<dt><b>-V</b> , <b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl>
<dl> 
<dt><b>--yaml</b>, <b>--yaml</b>=<i>list</i>, <b>--yaml</b>=&lt;<i>data_parser</i>&gt;</dt> 
<dd>Dump information as YAML using the default data_parser plugin or explicit data_parser with parameters. All information is dumped, even if it would normally not be. Sorting and formatting arguments passed to other options are ignored; however, most filtering arguments are still used.</dd>
</dl> <h2>JOB REASON CODES</h2>
<p>These codes identify the reason that a job has not been started by the scheduler. There may be multiple reasons why a job cannot start yet, in which case only the reason that was encountered by the attempted scheduling method will be displayed.</p>
<p>The Reasons listed below are some of the more common ones you might see. For a full list of Reason codes refer to this page: &lt;https://slurm.schedmd.com/job_reason_codes.html&gt;</p>

<dl> 
<dt><b>AssocGrp*Limit</b></dt> 
<dd>The job's association has reached an aggregate limit on some resource.</dd>
</dl>
<dl> 
<dt><b>AssociationJobLimit</b></dt> 
<dd>The job's association has reached its maximum job count.</dd>
</dl>
<dl> 
<dt><b>AssocMax*Limit</b></dt> 
<dd>The job requests a resource that violates a per-job limit on the requested association.</dd>
</dl>
<dl> 
<dt><b>AssociationResourceLimit</b></dt> 
<dd>The job's association has reached some resource limit.</dd>
</dl>
<dl> 
<dt><b>AssociationTimeLimit</b></dt> 
<dd>The job's association has reached its time limit.</dd>
</dl>
<dl> 
<dt><b>BadConstraints</b></dt> 
<dd>The job's constraints can not be satisfied.</dd>
</dl>
<dl> 
<dt><b>BeginTime</b></dt> 
<dd>The job's earliest start time has not yet been reached.</dd>
</dl>
<dl> 
<dt><b>Cleaning</b></dt> 
<dd>The job is being requeued and still cleaning up from its previous execution.</dd>
</dl>
<dl> 
<dt><b>Dependency</b></dt> 
<dd>This job has a dependency on another job that has not been satisfied.</dd>
</dl>
<dl> 
<dt><b>DependencyNeverSatisfied</b></dt> 
<dd>This job has a dependency on another job that will never be satisfied.</dd>
</dl>
<dl> 
<dt><b>InactiveLimit</b></dt> 
<dd>The job reached the system InactiveLimit.</dd>
</dl>
<dl> 
<dt><b>InvalidAccount</b></dt> 
<dd>The job's account is invalid.</dd>
</dl>
<dl> 
<dt><b>InvalidQOS</b></dt> 
<dd>The job's QOS is invalid.</dd>
</dl>
<dl> 
<dt><b>JobHeldAdmin</b></dt> 
<dd>The job is held by a system administrator.</dd>
</dl>
<dl> 
<dt><b>JobHeldUser</b></dt> 
<dd>The job is held by the user.</dd>
</dl>
<dl> 
<dt><b>JobLaunchFailure</b></dt> 
<dd>The job could not be launched. This may be due to a file system problem, invalid program name, etc.</dd>
</dl>
<dl> 
<dt><b>Licenses</b></dt> 
<dd>The job is waiting for a license.</dd>
</dl>
<dl> 
<dt><b>NodeDown</b></dt> 
<dd>A node required by the job is down.</dd>
</dl>
<dl> 
<dt><b>NonZeroExitCode</b></dt> 
<dd>The job terminated with a non-zero exit code.</dd>
</dl>
<dl> 
<dt><b>PartitionDown</b></dt> 
<dd>The partition required by this job is in a DOWN state.</dd>
</dl>
<dl> 
<dt><b>PartitionInactive</b></dt> 
<dd>The partition required by this job is in an Inactive state and not able to start jobs.</dd>
</dl>
<dl> 
<dt><b>PartitionNodeLimit</b></dt> 
<dd>The number of nodes required by this job is outside of its partition's current limits. Can also indicate that required nodes are DOWN or DRAINED.</dd>
</dl>
<dl> 
<dt><b>PartitionTimeLimit</b></dt> 
<dd>The job's time limit exceeds its partition's current time limit.</dd>
</dl>
<dl> 
<dt><b>Priority</b></dt> 
<dd>One or more higher priority jobs exist for this partition or advanced reservation.</dd>
</dl>
<dl> 
<dt><b>Prolog</b></dt> 
<dd>Its Prolog program is still running.</dd>
</dl>
<dl> 
<dt><b>QOSGrp*Limit</b></dt> 
<dd>The job's QOS has reached an aggregate limit on some resource.</dd>
</dl>
<dl> 
<dt><b>QOSJobLimit</b></dt> 
<dd>The job's QOS has reached its maximum job count.</dd>
</dl>
<dl> 
<dt><b>QOSMax*Limit</b></dt> 
<dd>The job requests a resource that violates a per-job limit on the requested QOS.</dd>
</dl>
<dl> 
<dt><b>QOSResourceLimit</b></dt> 
<dd>The job's QOS has reached some resource limit.</dd>
</dl>
<dl> 
<dt><b>QOSTimeLimit</b></dt> 
<dd>The job's QOS has reached its time limit.</dd>
</dl>
<dl> 
<dt><b>QOSUsageThreshold</b></dt> 
<dd>Required QOS threshold has been breached.</dd>
</dl>
<dl> 
<dt><b>ReqNodeNotAvail</b></dt> 
<dd>Some node specifically required by the job is not currently available. The node may currently be in use, reserved for another job, in an advanced reservation, DOWN, DRAINED, or not responding. Nodes which are DOWN, DRAINED, or not responding will be identified as part of the job's &quot;reason&quot; field as &quot;UnavailableNodes&quot;. Such nodes will typically require the intervention of a system administrator to make available.</dd>
</dl>
<dl> 
<dt><b>Reservation</b></dt> 
<dd>The job is waiting its advanced reservation to become available.</dd>
</dl>
<dl> 
<dt><b>Resources</b></dt> 
<dd>The job is waiting for resources to become available.</dd>
</dl>
<dl> 
<dt><b>SystemFailure</b></dt> 
<dd>Failure of the Slurm system, a file system, the network, etc.</dd>
</dl>
<dl> 
<dt><b>TimeLimit</b></dt> 
<dd>The job exhausted its time limit.</dd>
</dl>
<dl> 
<dt><b>WaitingForScheduling</b></dt> 
<dd>No reason has been set for this job yet. Waiting for the scheduler to determine the appropriate reason.</dd>
</dl> <h2>JOB STATE CODES</h2>
<p>Jobs typically pass through several states in the course of their execution. The typical states are PENDING, RUNNING, SUSPENDED, COMPLETING, and COMPLETED. The following states are recognized by squeue. A full list of possible states is available at &lt;https://slurm.schedmd.com/job_state_codes.html&gt;.</p>

<dl> 
<dt><b>BF BOOT_FAIL</b></dt> 
<dd>Job terminated due to launch failure, typically due to a hardware failure (e.g. unable to boot the node or block and the job can not be requeued).</dd>
</dl>
<dl> 
<dt><b>CA CANCELLED</b></dt> 
<dd>Job was explicitly cancelled by the user or system administrator. The job may or may not have been initiated.</dd>
</dl>
<dl> 
<dt><b>CD COMPLETED</b></dt> 
<dd>Job has terminated all processes on all nodes with an exit code of zero.</dd>
</dl>
<dl> 
<dt><b>CF CONFIGURING</b></dt> 
<dd>Job has been allocated resources, but are waiting for them to become ready for use (e.g. booting).</dd>
</dl>
<dl> 
<dt><b>CG COMPLETING</b></dt> 
<dd>Job is in the process of completing. Some processes on some nodes may still be active.</dd>
</dl>
<dl> 
<dt><b>DL DEADLINE</b></dt> 
<dd>Job terminated on deadline.</dd>
</dl>
<dl> 
<dt><b>F FAILED</b></dt> 
<dd>Job terminated with non-zero exit code or other failure condition.</dd>
</dl>
<dl> 
<dt><b>NF NODE_FAIL</b></dt> 
<dd>Job terminated due to failure of one or more allocated nodes.</dd>
</dl>
<dl> 
<dt><b>OOM OUT_OF_MEMORY</b></dt> 
<dd>Job experienced out of memory error.</dd>
</dl>
<dl> 
<dt><b>PD PENDING</b></dt> 
<dd>Job is awaiting resource allocation.</dd>
</dl>
<dl> 
<dt><b>PR PREEMPTED</b></dt> 
<dd>Job terminated due to preemption.</dd>
</dl>
<dl> 
<dt><b>R RUNNING</b></dt> 
<dd>Job currently has an allocation.</dd>
</dl>
<dl> 
<dt><b>RD RESV_DEL_HOLD</b></dt> 
<dd>Job is being held after requested reservation was deleted.</dd>
</dl>
<dl> 
<dt><b>RF REQUEUE_FED</b></dt> 
<dd>Job is being requeued by a federation.</dd>
</dl>
<dl> 
<dt><b>RH REQUEUE_HOLD</b></dt> 
<dd>Held job is being requeued.</dd>
</dl>
<dl> 
<dt><b>RQ REQUEUED</b></dt> 
<dd>Completing job is being requeued.</dd>
</dl>
<dl> 
<dt><b>RS RESIZING</b></dt> 
<dd>Job is about to change size.</dd>
</dl>
<dl> 
<dt><b>RV REVOKED</b></dt> 
<dd>Sibling was removed from cluster due to other cluster starting the job.</dd>
</dl>
<dl> 
<dt><b>SI SIGNALING</b></dt> 
<dd>Job is being signaled.</dd>
</dl>
<dl> 
<dt><b>SE SPECIAL_EXIT</b></dt> 
<dd>The job was requeued in a special state. This state can be set by users, typically in EpilogSlurmctld, if the job has terminated with a particular exit value.</dd>
</dl>
<dl> 
<dt><b>SO STAGE_OUT</b></dt> 
<dd>Job is staging out files.</dd>
</dl>
<dl> 
<dt><b>ST STOPPED</b></dt> 
<dd>Job has an allocation, but execution has been stopped with SIGSTOP signal. CPUS have been retained by this job.</dd>
</dl>
<dl> 
<dt><b>S SUSPENDED</b></dt> 
<dd>Job has an allocation, but execution has been suspended and CPUs have been released for other jobs.</dd>
</dl>
<dl> 
<dt><b>TO TIMEOUT</b></dt> 
<dd>Job terminated upon reaching its time limit.</dd>
</dl> <h2>PERFORMANCE</h2>
<p>Executing <b>squeue</b> sends a remote procedure call to <b>slurmctld</b>. If enough calls from <b>squeue</b> or other Slurm client commands that send remote procedure calls to the <b>slurmctld</b> daemon come in at once, it can result in a degradation of performance of the <b>slurmctld</b> daemon, possibly resulting in a denial of service.</p>
<p>Do not run <b>squeue</b> or other Slurm client commands that send remote procedure calls to <b>slurmctld</b> from loops in shell scripts or other programs. Ensure that programs limit calls to <b>squeue</b> to the minimum necessary for the information you are trying to gather.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>Some <b>squeue</b> options may be set via environment variables. These environment variables, along with their corresponding options, are listed below. (Note: Command line options will always override these settings.)</p>

<dl> 
<dt><b>SLURM_BITSTR_LEN</b></dt> 
<dd>Specifies the string length to be used for holding a job array's task ID expression. The default value is 64 bytes. A value of 0 will print the full expression with any length required. Larger values may adversely impact the application performance.</dd>
</dl>
<dl> 
<dt><b>SLURM_CLUSTERS</b></dt> 
<dd>Same as <b>--clusters</b></dd>
</dl>
<dl> 
<dt><b>SLURM_CONF</b></dt> 
<dd>The location of the Slurm configuration file.</dd>
</dl>
<dl> 
<dt><b>SLURM_DEBUG_FLAGS</b></dt> 
<dd>Specify debug flags for squeue to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
</dl>
<dl> 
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
<dt><b>SLURM_TIME_FORMAT</b></dt> 
<dd>Specify the format used to report time stamps. A value of <i>standard</i>, the default value, generates output in the form &quot;year-month-dateThour:minute:second&quot;. A value of <i>relative</i> returns only &quot;hour:minute:second&quot; if the current day. For other dates in the current year it prints the &quot;hour:minute&quot; preceded by &quot;Tomorr&quot; (tomorrow), &quot;Ystday&quot; (yesterday), the name of the day for the coming week (e.g. &quot;Mon&quot;, &quot;Tue&quot;, etc.), otherwise the date (e.g. &quot;25 Apr&quot;). For other years it returns a date month and year without a time (e.g. &quot;6 Jun 2012&quot;). All of the time stamps use a 24 hour format. <p>A valid strftime() format can also be specified. For example, a value of &quot;%a %T&quot; will report the day of the week and a time stamp (e.g. &quot;Mon 12:34:56&quot;).</p> </dd>
</dl>
<dl> 
<dt><b>SLURM_YAML</b></dt> 
<dd>Control YAML serialization:</dd>
</dl> <dl> 
<dt><b>compact</b> Output YAML as compact as possible.</dt> 

</dl>
<dl> 
<dt><b>pretty</b> Output YAML in pretty format to make it more readable.</dt> 

</dl>
<dl> 
<dt><b>SQUEUE_ACCOUNT</b></dt> 
<dd><b>-A &lt;account_list&gt;, --account=&lt;account_list&gt;</b></dd>
</dl>
<dl> 
<dt><b>SQUEUE_ALL</b></dt> 
<dd><b>-a, --all</b></dd>
</dl>
<dl> 
<dt><b>SQUEUE_ARRAY</b></dt> 
<dd><b>-r, --array</b></dd>
</dl>
<dl> 
<dt><b>SQUEUE_NAMES</b></dt> 
<dd><b>--name=&lt;name_list&gt;</b></dd>
</dl>
<dl> 
<dt><b>SQUEUE_FEDERATION</b></dt> 
<dd><b>--federation</b></dd>
</dl>
<dl> 
<dt><b>SQUEUE_FORMAT</b></dt> 
<dd><b>-o &lt;output_format&gt;, --format=&lt;output_format&gt;</b></dd>
</dl>
<dl> 
<dt><b>SQUEUE_FORMAT2</b></dt> 
<dd><b>-O &lt;output_format&gt;, --Format=&lt;output_format&gt;</b></dd>
</dl>
<dl> 
<dt><b>SQUEUE_LICENSES</b></dt> 
<dd><b>-p-l &lt;license_list&gt;, --license=&lt;license_list&gt;</b></dd>
</dl>
<dl> 
<dt><b>SQUEUE_LOCAL</b></dt> 
<dd><b>--local</b></dd>
</dl>
<dl> 
<dt><b>SQUEUE_PARTITION</b></dt> 
<dd><b>-p &lt;part_list&gt;, --partition=&lt;part_list&gt;</b></dd>
</dl>
<dl> 
<dt><b>SQUEUE_PRIORITY</b></dt> 
<dd><b>-P</b>, <b>--priority</b></dd>
</dl>
<dl> 
<dt><b>SQUEUE_QOS</b></dt> 
<dd><b>-p &lt;qos_list&gt;, --qos=&lt;qos_list&gt;</b></dd>
</dl>
<dl> 
<dt><b>SQUEUE_SIBLING</b></dt> 
<dd><b>--sibling</b></dd>
</dl>
<dl> 
<dt><b>SQUEUE_SORT</b></dt> 
<dd><b>-S &lt;sort_list&gt;, --sort=&lt;sort_list&gt;</b></dd>
</dl>
<dl> 
<dt><b>SQUEUE_STATES</b></dt> 
<dd><b>-t &lt;state_list&gt;, --states=&lt;state_list&gt;</b></dd>
</dl>
<dl> 
<dt><b>SQUEUE_USERS</b></dt> 
<dd><b>-u &lt;user_list&gt;, --users=&lt;user_list&gt;</b></dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Print the jobs scheduled in the debug partition and in the COMPLETED state in the format with six right justified digits for the job id followed by the priority with an arbitrary fields size:</dt> 

<dd> <pre>$ squeue -p debug -t COMPLETED -o &quot;%.6i %p&quot;
 JOBID PRIORITY
 65543 99993
 65544 99992
 65545 99991</pre>  </dd></dl>
<dl> 
<dt>Print the job steps in the debug partition sorted by user:</dt> 

<dd> <pre>$ squeue -s -p debug -S u
  STEPID        NAME PARTITION     USER      TIME NODELIST
 65552.1       test1     debug    alice      0:23 dev[1-4]
 65562.2     big_run     debug      bob      0:18 dev22
 65550.1      param1     debug  candice   1:43:21 dev[6-12]</pre>  </dd></dl>
<dl> 
<dt>Print information only about jobs 12345, 12346 and 12348:</dt> 

<dd> <pre>$ squeue --jobs 12345,12346,12348
 JOBID PARTITION NAME USER ST  TIME  NODES NODELIST(REASON)
 12345     debug job1 dave  R   0:21     4 dev[9-12]
 12346     debug job2 dave PD   0:00     8 (Resources)
 12348     debug job3 ed   PD   0:00     4 (Priority)</pre>  </dd></dl>
<dl> 
<dt>Print information only about job step 65552.1:</dt> 

<dd> <pre>$ squeue --steps 65552.1
  STEPID     NAME PARTITION    USER    TIME  NODELIST
 65552.1    test2     debug   alice   12:49  dev[1-4]</pre>  </dd></dl> <h2>COPYING</h2>
<p>Copyright (C) 2002-2007 The Regents of the University of California. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2008-2010 Lawrence Livermore National Security. <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>SEE ALSO</h2>
<p><b>scancel</b>(1), <b>scontrol</b>(1), <b>sinfo</b>(1), <b>srun</b>(1), <b>slurm_load_ctl_conf</b> (3), <b>slurm_load_jobs</b> (3), <b>slurm_load_node</b> (3), <b>slurm_load_partitions</b> (3)</p>
