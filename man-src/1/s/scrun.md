---
title: "scrun(1)"
name: "scrun"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scrun/"
description: "scrun – an OCI runtime proxy for Slurm."
---

<p><b>scrun</b> - an OCI runtime proxy for Slurm.</p>
  <h2>Create Operation</h2>
<p><b>scrun</b> [<i>GLOBAL OPTIONS</i>...] <i>create</i> [<i>CREATE OPTIONS</i>] &lt;<i>container-id</i>&gt;</p>
<dl> 
 
<dd>Prepares a new container with container-id in current working directory.</dd>
</dl>
 <h2>Start Operation</h2>
<p><b>scrun</b> [<i>GLOBAL OPTIONS</i>...] <i>start</i> &lt;<i>container-id</i>&gt;</p>
<dl> 
 
<dd>Request to start and run container in job.</dd>
</dl>
 <h2>Query State Operation</h2>
<p><b>scrun</b> [<i>GLOBAL OPTIONS</i>...] <i>state</i> &lt;<i>container-id</i>&gt;</p>
<dl> 
 
<dd>Output OCI defined JSON state of container.</dd>
</dl>
 <h2>Kill Operation</h2>
<p><b>scrun</b> [<i>GLOBAL OPTIONS</i>...] <i>kill</i> &lt;<i>container-id</i>&gt; [<i>signal</i>]</p>
<dl> 
 
<dd>Send signal (default: SIGTERM) to container.</dd>
</dl>
 <h2>Delete Operation</h2>
<p><b>scrun</b> [<i>GLOBAL OPTIONS</i>...] <i>delete</i> [<i>DELETE OPTIONS</i>] &lt;<i>container-id</i>&gt;</p>
<dl> 
 
<dd>Release any resources held by container locally and remotely.</dd>
</dl>
<p>Perform OCI runtime operations against <i>container-id</i> per: <br/> https://github.com/opencontainers/runtime-spec/blob/main/runtime.md</p>
<p><b>scrun</b> attempts to mimic the commandline behavior as closely as possible to <b>crun</b> and <b>runc</b> in order to maintain in place replacement compatibility with <b>DOCKER</b> and <b>podman</b>. All commandline arguments for <b>crun</b> and <b>runc</b> will be accepted for compatibility but may be ignored depending on their applicability.</p>
 <h2>DESCRIPTION</h2>
<p><b>scrun</b> is an OCI runtime proxy for Slurm. It acts as a common interface to <b>DOCKER</b> or <b>podman</b> to allow container operations to be executed under Slurm as jobs. <b>scrun</b> will accept all commands as an OCI compliant runtime but will proxy the container and all STDIO to Slurm for scheduling and execution. The containers will be executed remotely on Slurm compute nodes according to settings in <b>oci.conf</b>(5).</p>
<p><b>scrun</b> requires all containers to be OCI image compliant per: <br/> https://github.com/opencontainers/image-spec/blob/main/spec.md</p>
 <h2>RETURN VALUE</h2>
<p>On successful operation, <b>scrun</b> will return 0. For any other condition <b>scrun</b> will return any non-zero number to denote a error.</p>
 <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt><b>--cgroup-manager</b></dt> 
<dd>Ignored.</dd>
</dl>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Activate debug level logging.</dd>
</dl>
<dl> 
<dt><b>-f</b> &lt;<i>slurm_conf_path</i>&gt;</dt> 
<dd>Use specified slurm.conf for configuration. <br/> Default: sysconfdir from <b>configure</b> during compilation</dd>
</dl>
<dl> 
<dt><b>--usage</b></dt> 
<dd>Show quick help on how to call <b>scrun</b></dd>
</dl>
<dl> 
<dt><b>--log-format</b>=&lt;<i>json|text</i>&gt;</dt> 
<dd>Optional select format for logging. May be &quot;json&quot; or &quot;text&quot;. <br/> Default: text</dd>
</dl>
<dl> 
<dt><b>--root</b>=&lt;<i>root_path</i>&gt;</dt> 
<dd>Path to spool directory to communication sockets and temporary directories and files. This should be a tmpfs and should be cleared on reboot. <br/> Default: /run/user/<i>{user_id}</i>/scrun/</dd>
</dl>
<dl> 
<dt><b>--rootless</b></dt> 
<dd>Ignored. All <b>scrun</b> commands are always rootless.</dd>
</dl>
<dl> 
<dt><b>--systemd-cgroup</b></dt> 
<dd>Ignored.</dd>
</dl>
<dl> 
<dt><b>-v</b></dt> 
<dd>Increase logging verbosity. Multiple -v's increase verbosity.</dd>
</dl>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>CREATE OPTIONS</h2>
<dl> 
<dt><b>-b</b> &lt;<i>bundle_path</i>&gt;, <b>--bundle</b>=&lt;<i>bundle_path</i>&gt;</dt> 
<dd>Path to the root of the bundle directory. <br/> Default: caller's working directory</dd>
</dl>
<dl> 
<dt><b>--console-socket</b>=&lt;<i>console_socket_path</i>&gt;</dt> 
<dd>Optional path to an AF_UNIX socket which will receive a file descriptor referencing the master end of the console's pseudoterminal. <br/> Default: <i>ignored</i></dd>
</dl>
<dl> 
<dt><b>--no-pivot</b></dt> 
<dd>Ignored.</dd>
</dl>
<dl> 
<dt><b>--no-new-keyring</b></dt> 
<dd>Ignored.</dd>
</dl>
<dl> 
<dt><b>--pid-file</b>=&lt;<i>pid_file_path</i>&gt;</dt> 
<dd>Specify the file to lock and populate with process ID. <br/> Default: <i>ignored</i></dd>
</dl>
<dl> 
<dt><b>--preserve-fds</b></dt> 
<dd>Ignored.</dd>
</dl> <h2>DELETE OPTIONS</h2>
<dl> 
<dt><b>--force</b></dt> 
<dd>Ignored. All delete requests are forced and will kill any running jobs.</dd>
</dl> <h2>INPUT ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SCRUN_DEBUG</b>=&lt;quiet|fatal|error|info|verbose|debug|debug2|debug3|debug4|debug5&gt;</dt> 
<dd>Set logging level.</dd>
</dl>
<dl> 
<dt><b>SCRUN_STDERR_DEBUG</b>=&lt;quiet|fatal|error|info|verbose|debug|debug2|debug3|debug4|debug5&gt;</dt> 
<dd>Set logging level for standard error output only.</dd>
</dl>
<dl> 
<dt><b>SCRUN_SYSLOG_DEBUG</b>=&lt;quiet|fatal|error|info|verbose|debug|debug2|debug3|debug4|debug5&gt;</dt> 
<dd>Set logging level for syslogging only.</dd>
</dl>
<dl> 
<dt><b>SCRUN_FILE_DEBUG</b>=&lt;quiet|fatal|error|info|verbose|debug|debug2|debug3|debug4|debug5&gt;</dt> 
<dd>Set logging level for log file only.</dd>
</dl> <h2>JOB INPUT ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SCRUN_ACCOUNT</b></dt> 
<dd>See <b>SLURM_ACCOUNT</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_ACCTG_FREQ</b></dt> 
<dd>See <b>SLURM_ACCTG_FREQ</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_BURST_BUFFER</b></dt> 
<dd>See <b>SLURM_BURST_BUFFER</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_CLUSTER_CONSTRAINT</b></dt> 
<dd>See <b>SLURM_CLUSTER_CONSTRAINT</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_CLUSTERS</b></dt> 
<dd>See <b>SLURM_CLUSTERS</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_CONSTRAINT</b></dt> 
<dd>See <b>SLURM_CONSTRAINT</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SLURM_CORE_SPEC</b></dt> 
<dd>See <b>SLURM_ACCOUNT</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_CPU_BIND</b></dt> 
<dd>See <b>SLURM_CPU_BIND</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_CPU_FREQ_REQ</b></dt> 
<dd>See <b>SLURM_CPU_FREQ_REQ</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_CPUS_PER_GPU</b></dt> 
<dd>See <b>SLURM_CPUS_PER_GPU</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_CPUS_PER_TASK</b></dt> 
<dd>See <b>SRUN_CPUS_PER_TASK</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_DELAY_BOOT</b></dt> 
<dd>See <b>SLURM_DELAY_BOOT</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_DEPENDENCY</b></dt> 
<dd>See <b>SLURM_DEPENDENCY</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_DISTRIBUTION</b></dt> 
<dd>See <b>SLURM_DISTRIBUTION</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_EPILOG</b></dt> 
<dd>See <b>SLURM_EPILOG</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_EXACT</b></dt> 
<dd>See <b>SLURM_EXACT</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_EXCLUSIVE</b></dt> 
<dd>See <b>SLURM_EXCLUSIVE</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_GPU_BIND</b></dt> 
<dd>See <b>SLURM_GPU_BIND</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_GPU_FREQ</b></dt> 
<dd>See <b>SLURM_GPU_FREQ</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_GPUS</b></dt> 
<dd>See <b>SLURM_GPUS</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_GPUS_PER_NODE</b></dt> 
<dd>See <b>SLURM_GPUS_PER_NODE</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_GPUS_PER_SOCKET</b></dt> 
<dd>See <b>SLURM_GPUS_PER_SOCKET</b> from <b>salloc</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_GPUS_PER_TASK</b></dt> 
<dd>See <b>SLURM_GPUS_PER_TASK</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_GRES_FLAGS</b></dt> 
<dd>See <b>SLURM_GRES_FLAGS</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_GRES</b></dt> 
<dd>See <b>SLURM_GRES</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_HINT</b></dt> 
<dd>See <b>SLURM_HIST</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_JOB_NAME</b></dt> 
<dd>See <b>SLURM_JOB_NAME</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_JOB_NODELIST</b></dt> 
<dd>See <b>SLURM_JOB_NODELIST</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_JOB_NUM_NODES</b></dt> 
<dd>See <b>SLURM_JOB_NUM_NODES</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_LABELIO</b></dt> 
<dd>See <b>SLURM_LABELIO</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_MEM_BIND</b></dt> 
<dd>See <b>SLURM_MEM_BIND</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_MEM_PER_CPU</b></dt> 
<dd>See <b>SLURM_MEM_PER_CPU</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_MEM_PER_GPU</b></dt> 
<dd>See <b>SLURM_MEM_PER_GPU</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_MEM_PER_NODE</b></dt> 
<dd>See <b>SLURM_MEM_PER_NODE</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_MPI_TYPE</b></dt> 
<dd>See <b>SLURM_MPI_TYPE</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_NCORES_PER_SOCKET</b></dt> 
<dd>See <b>SLURM_NCORES_PER_SOCKET</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_NETWORK</b></dt> 
<dd>See <b>SLURM_NETWORK</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_NSOCKETS_PER_NODE</b></dt> 
<dd>See <b>SLURM_NSOCKETS_PER_NODE</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_NTASKS</b></dt> 
<dd>See <b>SLURM_NTASKS</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_NTASKS_PER_CORE</b></dt> 
<dd>See <b>SLURM_NTASKS_PER_CORE</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_NTASKS_PER_GPU</b></dt> 
<dd>See <b>SLURM_NTASKS_PER_GPU</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_NTASKS_PER_NODE</b></dt> 
<dd>See <b>SLURM_NTASKS_PER_NODE</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_NTASKS_PER_TRES</b></dt> 
<dd>See <b>SLURM_NTASKS_PER_TRES</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_OPEN_MODE</b></dt> 
<dd>See <b>SLURM_MODE</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_OVERCOMMIT</b></dt> 
<dd>See <b>SLURM_OVERCOMMIT</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_OVERLAP</b></dt> 
<dd>See <b>SLURM_OVERLAP</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_PARTITION</b></dt> 
<dd>See <b>SLURM_PARTITION</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_POWER</b></dt> 
<dd>See <b>SLURM_POWER</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_PROFILE</b></dt> 
<dd>See <b>SLURM_PROFILE</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_PROLOG</b></dt> 
<dd>See <b>SLURM_PROLOG</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_QOS</b></dt> 
<dd>See <b>SLURM_QOS</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_REMOTE_CWD</b></dt> 
<dd>See <b>SLURM_REMOTE_CWD</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_REQ_SWITCH</b></dt> 
<dd>See <b>SLURM_REQ_SWITCH</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_RESERVATION</b></dt> 
<dd>See <b>SLURM_RESERVATION</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_SIGNAL</b></dt> 
<dd>See <b>SLURM_SIGNAL</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_SLURMD_DEBUG</b></dt> 
<dd>See <b>SLURMD_DEBUG</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_SPREAD_JOB</b></dt> 
<dd>See <b>SLURM_SPREAD_JOB</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_TASK_EPILOG</b></dt> 
<dd>See <b>SLURM_TASK_EPILOG</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_TASK_PROLOG</b></dt> 
<dd>See <b>SLURM_TASK_PROLOG</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_THREAD_SPEC</b></dt> 
<dd>See <b>SLURM_THREAD_SPEC</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_THREADS_PER_CORE</b></dt> 
<dd>See <b>SLURM_THREADS_PER_CORE</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_THREADS</b></dt> 
<dd>See <b>SLURM_THREADS</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_TIMELIMIT</b></dt> 
<dd>See <b>SLURM_TIMELIMIT</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_TRES_BIND</b></dt> 
<dd>Same as <b>--tres-bind</b></dd>
</dl>
<dl> 
<dt><b>SCRUN_TRES_PER_TASK</b></dt> 
<dd>See <b>SLURM_TRES_PER_TASK</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_UNBUFFEREDIO</b></dt> 
<dd>See <b>SLURM_UNBUFFEREDIO</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_USE_MIN_NODES</b></dt> 
<dd>See <b>SLURM_USE_MIN_NODES</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_WAIT4SWITCH</b></dt> 
<dd>See <b>SLURM_WAIT4SWITCH</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_WCKEY</b></dt> 
<dd>See <b>SLURM_WCKEY</b> from <b>srun</b>(1).</dd>
</dl>
<dl> 
<dt><b>SCRUN_WORKING_DIR</b></dt> 
<dd>See <b>SLURM_WORKING_DIR</b> from <b>srun</b>(1).</dd>
</dl> <h2>OUTPUT ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SCRUN_OCI_VERSION</b></dt> 
<dd>Advertised version of OCI compliance of container.</dd>
</dl>
<dl> 
<dt><b>SCRUN_CONTAINER_ID</b></dt> 
<dd>Value based as <i>container_id</i> during create operation.</dd>
</dl>
<dl> 
<dt><b>SCRUN_PID</b></dt> 
<dd>PID of process used to monitor and control container on allocation node.</dd>
</dl>
<dl> 
<dt><b>SCRUN_BUNDLE</b></dt> 
<dd>Path to container bundle directory.</dd>
</dl>
<dl> 
<dt><b>SCRUN_SUBMISSION_BUNDLE</b></dt> 
<dd>Path to container bundle directory before modification by Lua script.</dd>
</dl>
<dl> 
<dt><b>SCRUN_ANNOTATION_*</b></dt> 
<dd>List of annotations from container's config.json.</dd>
</dl>
<dl> 
<dt><b>SCRUN_PID_FILE</b></dt> 
<dd>Path to pid file that is locked and populated with PID of scrun.</dd>
</dl>
<dl> 
<dt><b>SCRUN_SOCKET</b></dt> 
<dd>Path to control socket for scrun.</dd>
</dl>
<dl> 
<dt><b>SCRUN_SPOOL_DIR</b></dt> 
<dd>Path to workspace for all temporary files for current container. Purged by deletion operation.</dd>
</dl>
<dl> 
<dt><b>SCRUN_SUBMISSION_CONFIG_FILE</b></dt> 
<dd>Path to container's config.json file at time of submission.</dd>
</dl>
<dl> 
<dt><b>SCRUN_USER</b></dt> 
<dd>Name of user that called create operation.</dd>
</dl>
<dl> 
<dt><b>SCRUN_USER_ID</b></dt> 
<dd>Numeric ID of user that called create operation.</dd>
</dl>
<dl> 
<dt><b>SCRUN_GROUP</b></dt> 
<dd>Name of user's primary group that called create operation.</dd>
</dl>
<dl> 
<dt><b>SCRUN_GROUP_ID</b></dt> 
<dd>Numeric ID of user primary group that called create operation.</dd>
</dl>
<dl> 
<dt><b>SCRUN_ROOT</b></dt> 
<dd>See <b>--root</b>.</dd>
</dl>
<dl> 
<dt><b>SCRUN_ROOTFS_PATH</b></dt> 
<dd>Path to container's root directory.</dd>
</dl>
<dl> 
<dt><b>SCRUN_SUBMISSION_ROOTFS_PATH</b></dt> 
<dd>Path to container's root directory at submission time.</dd>
</dl>
<dl> 
<dt><b>SCRUN_LOG_FILE</b></dt> 
<dd>Path to scrun's log file during create operation.</dd>
</dl>
<dl> 
<dt><b>SCRUN_LOG_FORMAT</b></dt> 
<dd>Log format type during create operation.</dd>
</dl> <h2>JOB OUTPUT ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SLURM_*_HET_GROUP_#</b></dt> 
<dd>For a heterogeneous job allocation, the environment variables are set separately for each component.</dd>
</dl>
<dl> 
<dt><b>SLURM_CLUSTER_NAME</b></dt> 
<dd>Name of the cluster on which the job is executing.</dd>
</dl>
<dl> 
<dt><b>SLURM_CONTAINER</b></dt> 
<dd>OCI Bundle for job.</dd>
</dl>
<dl> 
<dt><b>SLURM_CONTAINER_ID</b></dt> 
<dd>OCI id for job.</dd>
</dl>
<dl> 
<dt><b>SLURM_CPUS_PER_GPU</b></dt> 
<dd>Number of CPUs requested per allocated GPU.</dd>
</dl>
<dl> 
<dt><b>SLURM_CPUS_PER_TASK</b></dt> 
<dd>Number of CPUs requested per task.</dd>
</dl>
<dl> 
<dt><b>SLURM_DIST_PLANESIZE</b></dt> 
<dd>Plane distribution size. Only set for plane distributions.</dd>
</dl>
<dl> 
<dt><b>SLURM_DISTRIBUTION</b></dt> 
<dd>Distribution type for the allocated jobs.</dd>
</dl>
<dl> 
<dt><b>SLURM_GPU_BIND</b></dt> 
<dd>Requested binding of tasks to GPU.</dd>
</dl>
<dl> 
<dt><b>SLURM_GPU_FREQ</b></dt> 
<dd>Requested GPU frequency.</dd>
</dl>
<dl> 
<dt><b>SLURM_GPUS</b></dt> 
<dd>Number of GPUs requested.</dd>
</dl>
<dl> 
<dt><b>SLURM_GPUS_PER_NODE</b></dt> 
<dd>Requested GPU count per allocated node.</dd>
</dl>
<dl> 
<dt><b>SLURM_GPUS_PER_SOCKET</b></dt> 
<dd>Requested GPU count per allocated socket.</dd>
</dl>
<dl> 
<dt><b>SLURM_GPUS_PER_TASK</b></dt> 
<dd>Requested GPU count per allocated task.</dd>
</dl>
<dl> 
<dt><b>SLURM_HET_SIZE</b></dt> 
<dd>Set to count of components in heterogeneous job.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_ACCOUNT</b></dt> 
<dd>Account name associated of the job allocation.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_CPUS_PER_NODE</b></dt> 
<dd>Count of CPUs available to the job on the nodes in the allocation, using the format <i>CPU_count</i>[(x<i>number_of_nodes</i>)][,<i>CPU_count</i> [(x<i>number_of_nodes</i>)] ...]. For example: SLURM_JOB_CPUS_PER_NODE='72(x2),36' indicates that on the first and second nodes (as listed by SLURM_JOB_NODELIST) the allocation has 72 CPUs, while the third node has 36 CPUs. <b>NOTE</b>: The <b>select/linear</b> plugin allocates entire nodes to jobs, so the value indicates the total count of CPUs on allocated nodes. The <b>select/cons_tres</b> plugin allocates individual CPUs to jobs, so this number indicates the number of CPUs allocated to the job.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_END_TIME</b></dt> 
<dd>The UNIX timestamp for a job's projected end time.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_GPUS</b></dt> 
<dd>The global GPU IDs of the GPUs allocated to this job. The GPU IDs are not relative to any device cgroup, even if devices are constrained with task/cgroup. Only set in batch and interactive jobs.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_ID</b></dt> 
<dd>The ID of the job allocation.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_NODELIST</b></dt> 
<dd>List of nodes allocated to the job.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_NUM_NODES</b></dt> 
<dd>Total number of nodes in the job allocation.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_PARTITION</b></dt> 
<dd>Name of the partition in which the job is running.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_QOS</b></dt> 
<dd>Quality Of Service (QOS) of the job allocation.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_RESERVATION</b></dt> 
<dd>Advanced reservation containing the job allocation, if any.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_START_TIME</b></dt> 
<dd>UNIX timestamp for a job's start time.</dd>
</dl>
<dl> 
<dt><b>SLURM_MEM_BIND</b></dt> 
<dd>Bind tasks to memory.</dd>
</dl>
<dl> 
<dt><b>SLURM_MEM_BIND_LIST</b></dt> 
<dd>Set to bit mask used for memory binding.</dd>
</dl>
<dl> 
<dt><b>SLURM_MEM_BIND_PREFER</b></dt> 
<dd>Set to &quot;prefer&quot; if the <b>SLURM_MEM_BIND</b> option includes the prefer option.</dd>
</dl>
<dl> 
<dt><b>SLURM_MEM_BIND_TYPE</b></dt> 
<dd>Set to the memory binding type specified with the <b>SLURM_MEM_BIND</b> option. Possible values are &quot;none&quot;, &quot;rank&quot;, &quot;map_mem:&quot;, &quot;mask_mem:&quot; and &quot;local&quot;.</dd>
</dl>
<dl> 
<dt><b>SLURM_MEM_BIND_VERBOSE</b></dt> 
<dd>Set to &quot;verbose&quot; if the <b>SLURM_MEM_BIND</b> option includes the verbose option. Set to &quot;quiet&quot; otherwise.</dd>
</dl>
<dl> 
<dt><b>SLURM_MEM_PER_CPU</b></dt> 
<dd>Minimum memory required per usable allocated CPU.</dd>
</dl>
<dl> 
<dt><b>SLURM_MEM_PER_GPU</b></dt> 
<dd>Requested memory per allocated GPU.</dd>
</dl>
<dl> 
<dt><b>SLURM_MEM_PER_NODE</b></dt> 
<dd>Specify the real memory required per node.</dd>
</dl>
<dl> 
<dt><b>SLURM_NTASKS</b></dt> 
<dd>Specify the number of tasks to run.</dd>
</dl>
<dl> 
<dt><b>SLURM_NTASKS_PER_CORE</b></dt> 
<dd>Request the maximum <i>ntasks</i> be invoked on each core.</dd>
</dl>
<dl> 
<dt><b>SLURM_NTASKS_PER_GPU</b></dt> 
<dd>Request that there are <i>ntasks</i> tasks invoked for every GPU.</dd>
</dl>
<dl> 
<dt><b>SLURM_NTASKS_PER_NODE</b></dt> 
<dd>Request that <i>ntasks</i> be invoked on each node.</dd>
</dl>
<dl> 
<dt><b>SLURM_NTASKS_PER_SOCKET</b></dt> 
<dd>Request the maximum <i>ntasks</i> be invoked on each socket.</dd>
</dl>
<dl> 
<dt><b>SLURM_OVERCOMMIT</b></dt> 
<dd>Overcommit resources.</dd>
</dl>
<dl> 
<dt><b>SLURM_PROFILE</b></dt> 
<dd>Enables detailed data collection by the acct_gather_profile plugin.</dd>
</dl>
<dl> 
<dt><b>SLURM_SHARDS_ON_NODE</b></dt> 
<dd>Number of GPU Shards available to the step on this node.</dd>
</dl>
<dl> 
<dt><b>SLURM_SUBMIT_HOST</b></dt> 
<dd>The hostname of the computer from which <b>scrun</b> was invoked.</dd>
</dl>
<dl> 
<dt><b>SLURM_TASKS_PER_NODE</b></dt> 
<dd>Number of tasks to be initiated on each node. Values are comma separated and in the same order as SLURM_JOB_NODELIST. If two or more consecutive nodes are to have the same task count, that count is followed by &quot;(x#)&quot; where &quot;#&quot; is the repetition count. For example, &quot;SLURM_TASKS_PER_NODE=2(x3),1&quot; indicates that the first three nodes will each execute two tasks and the fourth node will execute one task.</dd>
</dl>
<dl> 
<dt><b>SLURM_THREADS_PER_CORE</b></dt> 
<dd>This is only set if <b>--threads-per-core</b> or <b>SCRUN_THREADS_PER_CORE</b> were specified. The value will be set to the value specified by <b>--threads-per-core</b> or <b>SCRUN_THREADS_PER_CORE</b>. This is used by subsequent srun calls within the job allocation.</dd>
</dl>
<dl> 
<dt><b>SLURM_TRES_PER_TASK</b></dt> 
<dd>Set to the value of <b>--tres-per-task</b>. If <b>--cpus-per-task</b> or <b>--gpus-per-task</b> is specified, it is also set in <b>SLURM_TRES_PER_TASK</b> as if it were specified in <b>--tres-per-task</b>.</dd>
</dl> <h2>SCRUN.LUA</h2>
<p>/etc/slurm/<b>scrun.lua</b> must be present on any node where <b>scrun</b> will be invoked. <b>scrun.lua</b> must be a compliant <b>lua</b> script.</p>
 <h3>Required functions</h3>
<p>The following functions must be defined.</p>

<dl> 
<dt>• function <b>slurm_scrun_stage_in</b>(<b>id</b>, <b>bundle</b>, <b>spool_dir</b>, <b>config_file</b>, <b>job_id</b>, <b>user_id</b>, <b>group_id</b>, <b>job_env</b>)</dt> 
<dd>Called right after job allocation to stage container into job node(s). Must return <i>SLURM.success</i> or job will be cancelled. It is required that function will prepare the container for execution on job node(s) as required to run as configured in <b>oci.conf</b>(1). The function may block as long as required until container has been fully prepared (up to the job's max wall time).</dd>
</dl> <dl> 
<dt><b>id</b></dt> 
<dd>Container ID</dd> 
<dt><b>bundle</b></dt> 
<dd>OCI bundle path</dd> 
<dt><b>spool_dir</b></dt> 
<dd>Temporary working directory for container</dd> 
<dt><b>config_file</b></dt> 
<dd>Path to config.json for container</dd> 
<dt><b>job_id</b></dt> 
<dd><i>jobid</i> of job allocation</dd> 
<dt><b>user_id</b></dt> 
<dd>Resolved numeric user id of job allocation. It is generally expected that the lua script will be executed inside of a user namespace running under the <i>root(0)</i> user.</dd> 
<dt><b>group_id</b></dt> 
<dd>Resolved numeric group id of job allocation. It is generally expected that the lua script will be executed inside of a user namespace running under the <i>root(0)</i> group.</dd> 
<dt><b>job_env</b></dt> 
<dd>Table with each entry of Key=Value or Value of each environment variable of the job.</dd>
</dl> 
<dl> 
<dt>• function <b>slurm_scrun_stage_out</b>(<b>id</b>, <b>bundle</b>, <b>orig_bundle</b>, <b>root_path</b>, <b>orig_root_path</b>, <b>spool_dir</b>, <b>config_file</b>, <b>jobid</b>, <b>user_id</b>, <b>group_id</b>)</dt> 
<dd>Called right after container step completes to stage out files from job nodes. Must return <i>SLURM.success</i> or job will be cancelled. It is required that function will pull back any changes and cleanup the container on job node(s). The function may block as long as required until container has been fully prepared (up to the job's max wall time).  </dd>
</dl> <dl> 
<dt><b>id</b></dt> 
<dd>Container ID</dd> 
<dt><b>bundle</b></dt> 
<dd>OCI bundle path</dd> 
<dt><b>orig_bundle</b></dt> 
<dd>Originally submitted OCI bundle path before modification by <b>set_bundle_path</b>().</dd> 
<dt><b>root_path</b></dt> 
<dd>Path to directory root of container contents.</dd> 
<dt><b>orig_root_path</b></dt> 
<dd>Original path to directory root of container contents before modification by <b>set_root_path</b>().</dd> 
<dt><b>spool_dir</b></dt> 
<dd>Temporary working directory for container</dd> 
<dt><b>config_file</b></dt> 
<dd>Path to config.json for container</dd> 
<dt><b>job_id</b></dt> 
<dd><i>jobid</i> of job allocation</dd> 
<dt><b>user_id</b></dt> 
<dd>Resolved numeric user id of job allocation. It is generally expected that the lua script will be executed inside of a user namespace running under the <i>root(0)</i> user.</dd> 
<dt><b>group_id</b></dt> 
<dd>Resolved numeric group id of job allocation. It is generally expected that the lua script will be executed inside of a user namespace running under the <i>root(0)</i> group.</dd>
</dl>  <h3>Provided functions</h3>
<p>The following functions are provided for any Lua function to call as needed.</p>

<dl> 
<dt>• <b>slurm.set_bundle_path</b>(<i>PATH</i>)</dt> 
<dd>Called to notify <b>scrun</b> to use <i>PATH</i> as new OCI container bundle path. Depending on the filesystem layout, cloning the container bundle may be required to allow execution on job nodes.  </dd> 
<dt>• <b>slurm.set_root_path</b>(<i>PATH</i>)</dt> 
<dd>Called to notify <b>scrun</b> to use <i>PATH</i> as new container root filesystem path. Depending on the filesystem layout, cloning the container bundle may be required to allow execution on job nodes. Script must also update #/root/path in config.json when changing root path.  </dd> 
<dt>• <i>STATUS</i>,<i>OUTPUT</i> = <b>slurm.remote_command</b>(<i>SCRIPT</i>)</dt> 
<dd>Run <i>SCRIPT</i> in new job step on all job nodes. Returns numeric job status as <i>STATUS</i> and job stdio as <i>OUTPUT</i>. Blocks until <i>SCRIPT</i> exits.  </dd> 
<dt>• <i>STATUS</i>,<i>OUTPUT</i> = <b>slurm.allocator_command</b>(<i>SCRIPT</i>)</dt> 
<dd>Run <i>SCRIPT</i> as forked child process of <b>scrun</b>. Returns numeric job status as <i>STATUS</i> and job stdio as <i>OUTPUT</i>. Blocks until <i>SCRIPT</i> exits.  </dd> 
<dt>• <b>slurm.log</b>(<i>MSG</i>, <i>LEVEL</i>)</dt> 
<dd>Log <i>MSG</i> at log <i>LEVEL</i>. Valid range of values for <i>LEVEL</i> is [0, 4].  </dd> 
<dt>• <b>slurm.error</b>(<i>MSG</i>)</dt> 
<dd>Log error <i>MSG</i>.  </dd> 
<dt>• <b>slurm.log_error</b>(<i>MSG</i>)</dt> 
<dd>Log error <i>MSG</i>.  </dd> 
<dt>• <b>slurm.log_info</b>(<i>MSG</i>)</dt> 
<dd>Log <i>MSG</i> at log level INFO.  </dd> 
<dt>• <b>slurm.log_verbose</b>(<i>MSG</i>)</dt> 
<dd>Log <i>MSG</i> at log level VERBOSE.  </dd> 
<dt>• <b>slurm.log_verbose</b>(<i>MSG</i>)</dt> 
<dd>Log <i>MSG</i> at log level VERBOSE.  </dd> 
<dt>• <b>slurm.log_debug</b>(<i>MSG</i>)</dt> 
<dd>Log <i>MSG</i> at log level DEBUG.  </dd> 
<dt>• <b>slurm.log_debug2</b>(<i>MSG</i>)</dt> 
<dd>Log <i>MSG</i> at log level DEBUG2.  </dd> 
<dt>• <b>slurm.log_debug3</b>(<i>MSG</i>)</dt> 
<dd>Log <i>MSG</i> at log level DEBUG3.  </dd> 
<dt>• <b>slurm.log_debug4</b>(<i>MSG</i>)</dt> 
<dd>Log <i>MSG</i> at log level DEBUG4.  </dd> 
<dt>• <i>MINUTES</i> = <b>slurm.time_str2mins</b>(<i>TIME_STRING</i>)</dt> 
<dd>Parse <i>TIME_STRING</i> into number of minutes as <i>MINUTES</i>. Valid formats:</dd>
</dl> <dl> 
<dt>• days-[hours[:minutes[:seconds]]]</dt> 
 
<dt>• hours:minutes:seconds</dt> 
 
<dt>• minutes[:seconds]</dt> 
 
<dt>• -1</dt> 
 
<dt>• INFINITE</dt> 
 
<dt>• UNLIMITED</dt> 

</dl>  <h3>Example <b>scrun.lua</b> scripts</h3>
<dl> 
<dt>Full Container staging example using rsync:</dt> 
<dd>This full example will stage a container as given by <b>docker</b> or <b>podman</b>. The container's config.json is modified to remove unwanted functions that may cause the container run to under <b>crun</b> or <b>runc</b>. The script uses <b>rsync</b> to move the container to a shared filesystem under the <i>scratch_path</i> variable. <p><b>NOTE</b>: Support for JSON in liblua must generally be installed before Slurm is compiled. scrun.lua's syntax and ability to load JSON support should be tested by directly calling the script using <b>lua</b> outside of Slurm.</p>  <pre>local open = io.open
local scratch_path = &quot;/run/user&quot;
local function read_file(path)
	local file = open(path, &quot;rb&quot;)
	if not file then return nil end
	local content = file:read &quot;*all&quot;
	file:close()
	return content
end
local function write_file(path, contents)
	local file = open(path, &quot;wb&quot;)
	if not file then return nil end
	file:write(contents)
	file:close()
	return
end
function slurm_scrun_stage_in(id, bundle, spool_dir, config_file, job_id, user_id, group_id, job_env)
	slurm.log_debug(string.format(&quot;stage_in(%s, %s, %s, %s, %d, %d, %d)&quot;,
		       id, bundle, spool_dir, config_file, job_id, user_id, group_id))
	local status, output, user, rc
	local config = slurm.from_json(read_file(config_file))
	local src_rootfs = config[&quot;root&quot;][&quot;path&quot;]
	rc, user = slurm.allocator_command(string.format(&quot;id -un %d&quot;, user_id))
	user = string.gsub(user, &quot;%s+&quot;, &quot;&quot;)
	local root = scratch_path..&quot;/&quot;..math.floor(user_id)..&quot;/slurm/scrun/&quot;
	local dst_bundle = root..&quot;/&quot;..id..&quot;/&quot;
	local dst_config = root..&quot;/&quot;..id..&quot;/config.json&quot;
	local dst_rootfs = root..&quot;/&quot;..id..&quot;/rootfs/&quot;
	if string.sub(src_rootfs, 1, 1) ~= &quot;/&quot;
	then
		-- always use absolute path
		src_rootfs = string.format(&quot;%s/%s&quot;, bundle, src_rootfs)
	end
	status, output = slurm.allocator_command(&quot;mkdir -p &quot;..dst_rootfs)
	if (status ~= 0)
	then
		slurm.log_info(string.format(&quot;mkdir(%s) failed %u: %s&quot;,
			       dst_rootfs, status, output))
		return slurm.ERROR
	end
	status, output = slurm.allocator_command(string.format(&quot;/usr/bin/env rsync --exclude sys --exclude proc --numeric-ids --delete-after --ignore-errors --stats -a -- %s/ %s/&quot;, src_rootfs, dst_rootfs))
	if (status ~= 0)
	then
		-- rsync can fail due to permissions which may not matter
		slurm.log_info(string.format(&quot;WARNING: rsync failed: %s&quot;, output))
	end
	slurm.set_bundle_path(dst_bundle)
	slurm.set_root_path(dst_rootfs)
	config[&quot;root&quot;][&quot;path&quot;] = dst_rootfs
	-- Always force user namespace support in container or runc will reject
	local process_user_id = 0
	local process_group_id = 0
	if ((config[&quot;process&quot;] ~= nil) and (config[&quot;process&quot;][&quot;user&quot;] ~= nil))
	then
		-- resolve out user in the container
		if (config[&quot;process&quot;][&quot;user&quot;][&quot;uid&quot;] ~= nil)
		then
			process_user_id=config[&quot;process&quot;][&quot;user&quot;][&quot;uid&quot;]
		else
			process_user_id=0
		end
		-- resolve out group in the container
		if (config[&quot;process&quot;][&quot;user&quot;][&quot;gid&quot;] ~= nil)
		then
			process_group_id=config[&quot;process&quot;][&quot;user&quot;][&quot;gid&quot;]
		else
			process_group_id=0
		end
		-- purge additionalGids as they are not supported in rootless
		if (config[&quot;process&quot;][&quot;user&quot;][&quot;additionalGids&quot;] ~= nil)
		then
			config[&quot;process&quot;][&quot;user&quot;][&quot;additionalGids&quot;] = nil
		end
	end
	if (config[&quot;linux&quot;] ~= nil)
	then
		-- force user namespace to always be defined for rootless mode
		local found = false
		if (config[&quot;linux&quot;][&quot;namespaces&quot;] == nil)
		then
			config[&quot;linux&quot;][&quot;namespaces&quot;] = {}
		else
			for _, namespace in ipairs(config[&quot;linux&quot;][&quot;namespaces&quot;]) do
				if (namespace[&quot;type&quot;] == &quot;user&quot;)
				then
					found=true
					break
				end
			end
		end
		if (found == false)
		then
			table.insert(config[&quot;linux&quot;][&quot;namespaces&quot;], {type= &quot;user&quot;})
		end
		-- Provide default user map as root if one not provided
		if (true or config[&quot;linux&quot;][&quot;uidMappings&quot;] == nil)
		then
			config[&quot;linux&quot;][&quot;uidMappings&quot;] =
				{{containerID=process_user_id, hostID=math.floor(user_id), size=1}}
		end
		-- Provide default group map as root if one not provided
		-- mappings fail with build???
		if (true or config[&quot;linux&quot;][&quot;gidMappings&quot;] == nil)
		then
			config[&quot;linux&quot;][&quot;gidMappings&quot;] =
				{{containerID=process_group_id, hostID=math.floor(group_id), size=1}}
		end
		-- disable trying to use a specific cgroup
		config[&quot;linux&quot;][&quot;cgroupsPath&quot;] = nil
	end
	if (config[&quot;mounts&quot;] ~= nil)
	then
		-- Find and remove any user/group settings in mounts
		for _, mount in ipairs(config[&quot;mounts&quot;]) do
			local opts = {}
			if (mount[&quot;options&quot;] ~= nil)
			then
				for _, opt in ipairs(mount[&quot;options&quot;]) do
					if ((string.sub(opt, 1, 4) ~= &quot;gid=&quot;) and (string.sub(opt, 1, 4) ~= &quot;uid=&quot;))
					then
						table.insert(opts, opt)
					end
				end
			end
			if (opts ~= nil and #opts &gt; 0)
			then
				mount[&quot;options&quot;] = opts
			else
				mount[&quot;options&quot;] = nil
			end
		end
		-- Remove all bind mounts by copying files into rootfs
		local mounts = {}
		for i, mount in ipairs(config[&quot;mounts&quot;]) do
			if ((mount[&quot;type&quot;] ~= nil) and (mount[&quot;type&quot;] == &quot;bind&quot;) and (string.sub(mount[&quot;source&quot;], 1, 4) ~= &quot;/sys&quot;) and (string.sub(mount[&quot;source&quot;], 1, 5) ~= &quot;/proc&quot;))
			then
				status, output = slurm.allocator_command(string.format(&quot;/usr/bin/env rsync --numeric-ids --ignore-errors --stats -a -- %s %s&quot;, mount[&quot;source&quot;], dst_rootfs..mount[&quot;destination&quot;]))
				if (status ~= 0)
				then
					-- rsync can fail due to permissions which may not matter
					slurm.log_info(&quot;rsync failed&quot;)
				end
			else
				table.insert(mounts, mount)
			end
		end
		config[&quot;mounts&quot;] = mounts
	end
	-- Force version to one compatible with older runc/crun at risk of new features silently failing
	config[&quot;ociVersion&quot;] = &quot;1.0.0&quot;
	-- Merge in Job environment into container -- this is optional!
	if (config[&quot;process&quot;][&quot;env&quot;] == nil)
	then
		config[&quot;process&quot;][&quot;env&quot;] = {}
	end
	for _, env in ipairs(job_env) do
		table.insert(config[&quot;process&quot;][&quot;env&quot;], env)
	end
	-- Remove all prestart hooks to squash any networking attempts
	if ((config[&quot;hooks&quot;] ~= nil) and (config[&quot;hooks&quot;][&quot;prestart&quot;] ~= nil))
	then
		config[&quot;hooks&quot;][&quot;prestart&quot;] = nil
	end
	-- Remove all rlimits
	if ((config[&quot;process&quot;] ~= nil) and (config[&quot;process&quot;][&quot;rlimits&quot;] ~= nil))
	then
		config[&quot;process&quot;][&quot;rlimits&quot;] = nil
	end
	write_file(dst_config, slurm.to_json(config))
	slurm.log_info(&quot;created: &quot;..dst_config)
	return slurm.SUCCESS
end
function slurm_scrun_stage_out(id, bundle, orig_bundle, root_path, orig_root_path, spool_dir, config_file, jobid, user_id, group_id)
	if (root_path == nil)
	then
		root_path = &quot;&quot;
	end
	slurm.log_debug(string.format(&quot;stage_out(%s, %s, %s, %s, %s, %s, %s, %d, %d, %d)&quot;,
		       id, bundle, orig_bundle, root_path, orig_root_path, spool_dir, config_file, jobid, user_id, group_id))
	if (bundle == orig_bundle)
	then
		slurm.log_info(string.format(&quot;skipping stage_out as bundle=orig_bundle=%s&quot;, bundle))
		return slurm.SUCCESS
	end
	status, output = slurm.allocator_command(string.format(&quot;/usr/bin/env rsync --numeric-ids --delete-after --ignore-errors --stats -a -- %s/ %s/&quot;, root_path, orig_root_path))
	if (status ~= 0)
	then
		-- rsync can fail due to permissions which may not matter
		slurm.log_info(&quot;rsync failed&quot;)
	else
		-- cleanup temporary after they have been synced backed to source
		slurm.allocator_command(string.format(&quot;/usr/bin/rm --preserve-root=all --one-file-system -dr -- %s&quot;, bundle))
	end
	return slurm.SUCCESS
end
slurm.log_info(&quot;initialized scrun.lua&quot;)
return slurm.SUCCESS</pre>   </dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGINT</b></dt> 
<dd>Attempt to gracefully cancel any related jobs (if any) and cleanup.</dd>
</dl>
<dl> 
<dt><b>SIGCHLD</b></dt> 
<dd>Wait for all children, cleanup anchor and gracefully shutdown.</dd>
</dl> <h2>COPYING</h2>
<p>Copyright (C) 2023 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>slurm</b>(1), <b>oci.conf</b>(5), <b>srun</b>(1), <b>crun</b>, <b>runc</b>, <b>DOCKER</b> and <b>podman</b></p>
