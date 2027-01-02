---
title: "scontrol(1)"
name: "scontrol"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scontrol/"
description: "scontrol – view or modify Slurm configuration and state."
---

<p>scontrol – view or modify Slurm configuration and state.</p>
 <h2>SYNOPSIS</h2>
<pre><code>scontrol [OPTIONS...] [COMMAND...]</code></pre><h2>DESCRIPTION</h2>
<p><b>scontrol</b> is used to view or modify Slurm configuration including: job, job step, node, partition, reservation, and overall system configuration. Most of the commands require elevated permissions to run (also see the <b>AUTHORIZATION</b> section). If a user runs a command without the required permissions, an error message will be printed and the requested action will not occur. If no command is entered on the execute line, <b>scontrol</b> will operate in an interactive mode and prompt for input. It will continue prompting for input and executing commands until explicitly terminated. If a command is entered on the execute line, <b>scontrol</b> will execute that command and terminate. All commands and options are case-insensitive, although node names, partition names, and reservation names are case-sensitive (node names &quot;LX&quot; and &quot;lx&quot; are distinct). All commands and options can be abbreviated to the extent that the specification is unique. A modified Slurm configuration can be written to a file using the <i>scontrol write config</i> command. The resulting file will be named using the convention &quot;slurm.conf.&lt;datetime&gt;&quot; and located in the same directory as the original &quot;slurm.conf&quot; file. The directory containing the original slurm.conf must be writable for this to occur.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>When the <i>show</i> command is used, then display all partitions, their jobs and jobs steps. This causes information to be displayed about partitions that are configured as hidden and partitions that are unavailable to user's group.</dd>
</dl>
<dl> 
<dt><b>-M</b>, <b>--clusters</b>=&lt;<i>string</i>&gt;</dt> 
<dd>The cluster to issue commands to. Only one cluster name may be specified. Note that the <b>slurmdbd</b> must be up for this option to work properly, unless running in a federation with either <b>FederationParameters=fed_display</b> configured or the <b>--federation</b> option set. This option implicitly sets the <b>--local</b> option.</dd>
</dl>
<dl> 
<dt><b>-d</b>, <b>--details</b></dt> 
<dd>Causes the <i>show</i> command to provide additional details where available.</dd>
</dl>
<dl> 
<dt><b>--federation</b></dt> 
<dd>Report jobs from federation if a member of one.</dd>
</dl>
<dl> 
<dt><b>-F</b>, <b>--future</b></dt> 
<dd>Report nodes in FUTURE state.</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a help message describing the usage of scontrol.</dd>
</dl>
<dl> 
<dt><b>--hide</b></dt> 
<dd>Do not display information about hidden partitions, their jobs and job steps. By default, neither partitions that are configured as hidden nor those partitions unavailable to user's group will be displayed (i.e. this is the default behavior).</dd>
</dl>
<dl> 
<dt><b>--json</b>, <b>--json</b>=<i>list</i>, <b>--json</b>=&lt;<i>data_parser</i>&gt;</dt> 
<dd>Dump information as JSON using the default data_parser plugin or explicit data_parser with parameters. All information is dumped, even if it would normally not be. Sorting and formatting arguments passed to other options are ignored; however, most filtering arguments are still used. This option is not available for every command. This option implicitly sets the <b>--details</b> option.</dd>
</dl>
<dl> 
<dt><b>--local</b></dt> 
<dd>Show only information local to this cluster. Ignore other clusters in the federated if a member of one. Overrides --federation.</dd>
</dl>
<dl> 
<dt><b>-o</b>, <b>--oneliner</b></dt> 
<dd>Print information one line per record.</dd>
</dl>
<dl> 
<dt><b>-Q</b>, <b>--quiet</b></dt> 
<dd>Print no warning or informational messages, only fatal error messages.</dd>
</dl>
<dl> 
<dt><b>--sibling</b></dt> 
<dd>Show all sibling jobs on a federated cluster. Implies --federation.</dd>
</dl>
<dl> 
<dt><b>-u</b>, <b>--uid</b>=&lt;<i>uid</i>&gt;</dt> 
<dd>Attempt to update a job as user &lt;uid&gt; instead of the invoking user id.</dd>
</dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print detailed event logging. Multiple '<b>-v</b>'s will further increase the verbosity of logging. By default only errors will be displayed.</dd>
</dl>
<dl> 
<dt><b>-V</b> , <b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl>
<dl> 
<dt><b>--yaml</b>, <b>--yaml</b>=<i>list</i>, <b>--yaml</b>=&lt;<i>data_parser</i>&gt;</dt> 
<dd>Dump information as YAML using the default data_parser plugin or explicit data_parser with parameters. All information is dumped, even if it would normally not be. Sorting and formatting arguments passed to other options are ignored; however, most filtering arguments are still used. This option is not available for every command. This option implicitly sets the <b>--details</b> option.  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>cancel_reboot</b> &lt;<i>NodeList</i>&gt;</dt> 
<dd>Cancel pending reboots on nodes. The node will be undrain'ed and the reason cleared if the node was drained by an ASAP reboot.</dd>
</dl>
<dl> 
<dt><b>create</b> &lt;<i>SPECIFICATION</i>&gt;</dt> 
<dd>Create a new node, partition, or reservation. See the full list of parameters below.</dd>
</dl>
<dl> 
<dt><b>completing</b></dt> 
<dd>Display all jobs in a COMPLETING state along with associated nodes in either a COMPLETING or DOWN state.</dd>
</dl>
<dl> 
<dt><b>delete</b> &lt;<i>SPECIFICATION</i>&gt;</dt> 
<dd>Delete the entry with the specified <i>SPECIFICATION</i>. The following <i>SPECIFICATION</i> choices are available:</dd>
</dl> <dl> 
<dt><b>NodeName</b>=&lt;<i>nodelist</i>&gt;</dt> 
<dd>Node name or list of node names to delete. Only dynamic nodes that have no running jobs and that are not part of a reservation can be deleted. <p>Multiple node names may be specified using simple node range expressions (e.g., &quot;lx[10-20]&quot;). Nodesets can also be specified by themselves or mixed with node range expressions, using a comma as a list separator. If the keyword &quot;ALL&quot; is specified alone, then the delete will be attempted against all the nodes in the local cluster (and will fail on nodes ineligible for deletion).</p> </dd> 
<dt><b>PartitionName</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Name of partition to delete. The partition must have no associated jobs running or pending, otherwise the request is denied. It may be helpful to modify pending jobs or to change the partition state ahead of time. Note that if this partition is present in the <b>slurm.conf</b> file, it will be recreated the next time the controller is restarted or reconfigured.</dd> 
<dt><b>ReservationName</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Name of reservation to delete. The reservation must have no associated jobs, otherwise the request is denied. It may be helpful to modify pending jobs to not use the reservation. You can also plan the reservation's deletion ahead of time by setting an <b>EndTime</b> or <b>Duration</b>. <p>A privileged user can delete any reservation. An unprivileged user may be able to delete a reservation they have access to if <b>SlurmctldParameters=user_resv_delete</b> is set in <i>slurm.conf</i> or if <b>Flags=USER_DELETE</b> is set on the reservation.</p> </dd>
</dl>
<dl> 
<dt><b>errnumstr</b> &lt;<i>ERRNO</i>&gt;</dt> 
<dd>Given a Slurm error number, return a descriptive string.</dd>
</dl>
<dl> 
<dt><b>fsdampeningfactor</b> &lt;<i>FACTOR</i>&gt;</dt> 
<dd>Set the FairShareDampeningFactor in slurmctld.</dd>
</dl>
<dl> 
<dt><b>getaddrs</b> &lt;<i>NODES</i>&gt;</dt> 
<dd>Get IP addresses of &lt;<i>NODES</i>&gt; from slurmctld.</dd>
</dl>
<dl> 
<dt><b>getent</b> [&lt;<i>NodeName</i>&gt;]</dt> 
<dd>Print entities (users and groups) associated with each step running on the host that invokes this command. This contacts any slurmstepd's running locally, and does not contact slurmctld. Use &lt;<i>NodeName</i>&gt; if using --enable-multiple-slurmd. <p><b>NOTE</b>: This command will not work for any steps launched while <b>LaunchParameters=disable_send_gids</b> is set in slurm.conf.</p> </dd>
</dl>
<dl> 
<dt><b>help</b></dt> 
<dd>Display a description of scontrol options and commands.</dd>
</dl>
<dl> 
<dt><b>hold</b> &lt;<i>job_list</i>&gt;</dt> 
<dd>Prevent a pending job from being started (sets its priority to 0). The job_list argument is a space separated list of job IDs (numeric or SLUID) OR &quot;jobname=&quot; with the job's name, which will attempt to hold all jobs having that name. <p>Only a privileged user, account coordinator, or job owner may hold jobs. If issued by a privileged user an admin-hold will be placed on the job, otherwise a user-hold will be placed on the job. The hold type determines which users may remove the hold with the <b>release</b> command (also see <b>uhold</b>).</p> <p>Additionally, attempting to hold a running job will not suspend or cancel it. But, it will set the job priority to 0 and update the job reason field, which would hold the job if it was requeued at a later time.</p> </dd>
</dl>
<dl> 
<dt><b>listjobs</b> [&lt;<i>NodeName</i>&gt;]</dt> 
<dd>Print jobs running on the host that runs this. This contacts any slurmstepd's running locally, and does not contact slurmctld <p>Use &lt;<i>NodeName</i>&gt; if using --enable-multiple-slurmd.</p> </dd>
</dl>
<dl> 
<dt><b>listpids</b> [&lt;<i>job_id</i>&gt;[.&lt;<i>step_id</i>&gt;]] [&lt;<i>NodeName</i>&gt;]</dt> 
<dd>Print process IDs in a job step (if JOBID.STEPID is provided), or all of the job steps in a job (if <i>job_id</i> is provided), or all of the job steps in all of the jobs on the local node (if <i>job_id</i> is not provided or <i>job_id</i> is &quot;*&quot;). This will work only with processes on the node on which scontrol is run, and only for those processes spawned by Slurm and their descendants. Note that some Slurm configurations (<i>ProctrackType</i> value of <i>pgid</i>) are unable to identify all processes associated with a job or job step. <p>Note that the NodeName option is only really useful when you have multiple slurmd daemons running on the same host machine. Multiple slurmd daemons on one host are, in general, only used by Slurm developers.</p> </dd>
</dl>
<dl> 
<dt><b>liststeps</b> [&lt;<i>NodeName</i>&gt;]</dt> 
<dd>Print steps running on the host that runs this. This contacts any slurmstepd's running locally, and does not contact slurmctld <p>Use &lt;<i>NodeName</i>&gt; if using --enable-multiple-slurmd.</p> </dd>
</dl>
<dl> 
<dt><b>notify</b> &lt;<i>job_id</i>&gt; &lt;<i>message</i>&gt;</dt> 
<dd>Send a message to standard error of the salloc or srun command or batch job associated with the specified <i>job_id</i>.</dd>
</dl>
<dl> 
<dt><b>pidinfo</b> &lt;<i>proc_id</i>&gt;</dt> 
<dd>Print the Slurm job id and scheduled termination time corresponding to the supplied process id, <i>proc_id</i>, on the current node. This will work only with processes on node on which scontrol is run, and only for those processes spawned by Slurm and their descendants.</dd>
</dl>
<dl> 
<dt><b>ping</b></dt> 
<dd>Ping the primary and secondary slurmctld daemon and report if they are responding. If <b>--clusters</b> is specified it will only ping the primary slurmctld daemon of the specified cluster.</dd>
</dl>
<dl> 
<dt><b>power</b> {up|down} [asap|force] {ALL|&lt;<i>NodeList</i>&gt;|&lt;<i>NodeSet</i>&gt;} [Action=&lt;<i>name</i>&gt;] [Reason=&lt;<i>reason</i>&gt;]</dt> 
<dd>Control power state of the provided node list/set. For 'power down', the optional ASAP flag will be added to the power down request, but will otherwise be rejected for power up requests. All arguments will be processed insensitive of case except for the node list/set. Optional <i>reason</i> may be be specified only when powering down. If &quot;action&quot; is set, the <b>PowerAction</b> by the specified name will be used instead of the configured <b>ResumeProgram</b> or <b>SuspendProgram</b> for this request. Power up actions must be configured with <b>Location=slurmctld</b>. This subcommand obsoletes the prior usage of scontrol's update command: <p>scontrol update NodeName=&lt;<i>nodes</i>&gt; <br/> State={POWER_UP|POWER_DOWN|POWER_DOWN_ASAP|POWER_DOWN_FORCE}</p>  </dd>
</dl>
<p>Commands:</p><dl> 
<dt><b>down</b></dt> 
<dd>Will use the configured <i>SuspendProgram</i> program to explicitly place node(s) into power saving mode. If a node is already in the process of being powered down, the command will only change the state of the node but won't have any effect until the configured <i>SuspendTimeout</i> is reached. Use of this command can be useful in situations where a <i>ResumeProgram</i>, like <i>capmc</i> in Cray machines, is stalled and one wants to restore the node to &quot;IDLE&quot; manually. In this case rebooting the node and setting the state to &quot;power down&quot; will cancel the previous &quot;power up&quot; state and the node will become &quot;IDLE&quot;.</dd>
</dl>
<dl> 
<dt><b>down asap</b></dt> 
<dd>Will drain the node(s) and mark them for power down. Currently running jobs will complete first and no additional jobs will be allocated to the node(s).</dd>
</dl>
<dl> 
<dt><b>down force</b></dt> 
<dd>Will cancel all jobs on the node(s), power them down, and reset their state to &quot;IDLE&quot;.</dd>
</dl>
<dl> 
<dt><b>up</b></dt> 
<dd>Will use the configured <i>ResumeProgram</i> program to explicitly move node(s) out of power saving mode. If a node is already in the process of being powered up, the command will only change the state of the node but won't have any effect until the configured <i>ResumeTimeout</i> is reached.</dd>
</dl>
<dl> 
<dt><b>reboot</b> [ASAP] [FORCE] [nextstate={RESUME|DOWN}] [reason=&lt;<i>reason</i>&gt;][action=&lt;<i>power action name</i>&gt;] {ALL|&lt;<i>NodeList</i>&gt;|&lt;<i>NodeSet</i>&gt;}</dt> 
<dd>Reboot the nodes in the system when they become idle using the <b>RebootProgram</b> as configured in Slurm's slurm.conf file. If &quot;action&quot; is set, the <b>PowerAction</b> by the specified name will be used instead. Each node will have the &quot;REBOOT&quot; flag added to its node state. After a node reboots and the slurmd daemon starts up again, the HealthCheckProgram will run once. Then, the slurmd daemon will register itself with the slurmctld daemon and the &quot;REBOOT&quot; flag will be cleared. The &quot;ASAP&quot; option adds the &quot;DRAIN&quot; flag to each node's state, preventing additional jobs from running on the node so it can be rebooted and returned to service &quot;As Soon As Possible&quot; (i.e. ASAP). &quot;ASAP&quot; will also set the node reason to &quot;Reboot ASAP&quot; if the &quot;reason&quot; option isn't specified and will set nextstate=UNDRAIN if nextstate isn't specified. The &quot;FORCE&quot; option will ignore the current state and any jobs running, resetting reboot and power states, requeueing jobs, and requesting immediate reboot. If the &quot;nextstate&quot; option is specified as &quot;DOWN&quot;, then the node will remain in a down state after rebooting. If &quot;nextstate&quot; is specified as &quot;RESUME&quot;, then the nodes will resume as normal and the node's reason and &quot;DRAIN&quot; state will be cleared. Resuming nodes will be considered as available in backfill future scheduling and won't be replaced by idle nodes in a reservation. The &quot;reason&quot; option sets each node's reason to a user-defined message. A default reason of &quot;reboot requested&quot; is set if no other reason is set on the node. The reason will be appended with: &quot;reboot issued&quot; when the reboot is issued; &quot;reboot complete&quot; when the node registers and has a &quot;nextstate&quot; of &quot;DOWN&quot;; or &quot;reboot timed out&quot; when the node fails to register within <b>ResumeTimeout</b>. You must specify either a list of nodes or that ALL nodes are to be rebooted. <p><b>NOTE</b>: The reboot request will be ignored for hosts in the following states: FUTURE, POWER_DOWN, POWERED_DOWN, POWERING_DOWN, REBOOT_ISSUED, REBOOT_REQUESTED</p> <p><b>NOTE</b>: By default, this command does not prevent additional jobs from being scheduled on any nodes before reboot. To do this, you can either use the &quot;ASAP&quot; option or explicitly drain the nodes beforehand. You can alternately create an advanced reservation to prevent additional jobs from being initiated on nodes to be rebooted. Pending reboots can be cancelled by using &quot;scontrol cancel_reboot &lt;node&gt;&quot; or setting the node state to &quot;CANCEL_REBOOT&quot;. A node will be marked &quot;DOWN&quot; if it doesn't reboot within <b>ResumeTimeout</b>.</p> </dd>
</dl>
<dl> 
<dt><b>reconfigure</b></dt> 
<dd>Instruct all slurmctld and slurmd daemons to re-read the configuration file. This mechanism can be used to modify configuration parameters set in <b>slurm.conf</b>(5) without interrupting running jobs. Starting in 23.11, this command operates by creating new processes for the daemons, then passing control to the new processes when or if they start up successfully. This allows it to gracefully catch configuration problems and keep running with the previous configuration if there is a problem. This will <b>not</b> be able to change the daemons' listening TCP port settings or authentication mechanism.</dd>
</dl>
<dl> 
<dt><b>release</b> &lt;<i>job_list</i>&gt;</dt> 
<dd>Release a previously held job to begin execution. The job_list argument is a space separated list of job IDs (numeric or SLUID) OR &quot;jobname=&quot; with the job's name, which will attempt to release all jobs having that name. Note that a privileged user may release an admin-hold or a user-hold. An unprivileged job owner or coordinator may only release a user-hold. Also see <b>hold</b>.</dd>
</dl>
<dl> 
<dt><b>requeue</b> [&lt;<i>option</i>&gt;] &lt;<i>job_list</i>&gt;</dt> 
<dd>Requeue a running, suspended or finished Slurm batch job into pending state. The job_list argument is a comma separated list of job IDs. The command accepts the following option:</dd>
</dl> <dl> 
<dt><b>Incomplete</b></dt> 
<dd>Operate only on jobs (or tasks of a job array) which have not completed. Specifically only jobs in the following states will be requeued: CONFIGURING, RUNNING, STOPPED or SUSPENDED.</dd>
</dl>
<dl> 
<dt><b>requeuehold</b> [&lt;<i>option</i>&gt;] &lt;<i>job_list</i>&gt;</dt> 
<dd>Requeue a running, suspended or finished Slurm batch job into pending state, moreover the job is put in held state (priority zero). The job_list argument is a comma separated list of job IDs. A held job can be released using scontrol to reset its priority (e.g. &quot;scontrol release &lt;job_id&gt;&quot;). The command accepts the following options:</dd>
</dl> <dl> 
<dt><b>Incomplete</b></dt> 
<dd>Operate only on jobs (or tasks of a job array) which have not completed. Specifically only jobs in the following states will be requeued: CONFIGURING, RUNNING, STOPPED or SUSPENDED.</dd>
</dl>
<dl> 
<dt><b>State</b>=SpecialExit</dt> 
<dd>The &quot;SpecialExit&quot; keyword specifies that the job has to be put in a special state <b>JOB_SPECIAL_EXIT</b>. The &quot;scontrol show job&quot; command will display the JobState as <b>SPECIAL_EXIT</b>, while the &quot;squeue&quot; command as <b>SE</b>.</dd>
</dl>
<dl> 
<dt><b>resume</b> &lt;<i>job_list</i>&gt;</dt> 
<dd>Resume a previously suspended job. The job_list argument is a comma separated list of job IDs. Also see <b>suspend</b>. <p><b>NOTE</b>: A suspended job releases its CPUs for allocation to other jobs. Resuming a previously suspended job may result in multiple jobs being allocated the same CPUs, which could trigger gang scheduling with some configurations or severe degradation in performance with other configurations. Use of the scancel command to send SIGSTOP and SIGCONT signals would stop a job without releasing its CPUs for allocation to other jobs and would be a preferable mechanism in many cases. If performing system maintenance you may want to use suspend/resume in the following way. Before suspending set all nodes to draining or set all partitions to down so that no new jobs can be scheduled. Then suspend jobs. Once maintenance is done resume jobs then resume nodes and/or set all partitions back to up. Use with caution. Only a privileged user or an account coordinator can resume jobs.</p> </dd>
</dl>
<dl> 
<dt><b>schedloglevel</b> &lt;<i>LEVEL</i>&gt;</dt> 
<dd>Enable or disable scheduler logging. <i>LEVEL</i> may be &quot;0&quot;, &quot;1&quot;, &quot;disable&quot; or &quot;enable&quot;. &quot;0&quot; has the same effect as &quot;disable&quot;. &quot;1&quot; has the same effect as &quot;enable&quot;. This value is temporary and will be overwritten when the slurmctld daemon reads the slurm.conf configuration file (e.g. when the daemon is restarted or <b>scontrol reconfigure</b> is executed) if the SlurmSchedLogLevel parameter is present.</dd>
</dl>
<dl> 
<dt><b>setdebug</b> &lt;<i>LEVEL</i>&gt; [nodes=&lt;<i>NODES</i>&gt;]</dt> 
<dd>Change the debug level of the slurmctld daemon for all active logging channels not originally configured off (quiet). <i>LEVEL</i> may be an integer value between zero and nine (using the same values as <i>SlurmctldDebug</i> in the <i>slurm.conf</i> file) or the name of the most detailed message type to be printed: &quot;quiet&quot;, &quot;fatal&quot;, &quot;error&quot;, &quot;info&quot;, &quot;verbose&quot;, &quot;debug&quot;, &quot;debug2&quot;, &quot;debug3&quot;, &quot;debug4&quot;, or &quot;debug5&quot;. This value is temporary, and will be overwritten whenever the daemon reads the slurm.conf configuration file. (Such as when the daemon is restarted or <b>scontrol reconfigure</b> is executed).</dd>
</dl> <dl> 
<dt><b>nodes</b>=&lt;<i>NodeName</i>&gt;</dt> 
<dd>If set, the request to change debug level is sent to the slurmd processes on the nodes instead of to the slurmctld. A node range expression may be used for NodeName.</dd>
</dl>
<dl> 
<dt><b>setdebugflags</b> {+|-}&lt;<i>FLAG</i>&gt; [{+|-}&lt;<i>FLAG</i>&gt;] [nodes=&lt;<i>NODES</i>&gt;]</dt> 
<dd>Add or remove DebugFlags of the slurmctld daemon. See &quot;man slurm.conf&quot; for a list of supported DebugFlags. <p><b>NOTE</b>: Changing the value of some DebugFlags will have no effect without restarting the slurmctld daemon, which would set DebugFlags based upon the contents of the slurm.conf configuration file or the <b>SLURM_DEBUG_FLAGS</b> environment variable. The environment variable takes precedence over the setting in the slurm.conf.</p> </dd>
</dl> <dl> 
<dt><b>nodes</b>=&lt;<i>NodeName</i>&gt;</dt> 
<dd>The argument is optional and if used the request to change debug level is sent to slurmd instead of slurmctld. A node range expression may be used for NodeName.</dd>
</dl>
<dl> 
<dt><b>show</b> &lt;<i>ENTITY</i>&gt;[=&lt;<i>ID</i>&gt;] or &lt;<i>ENTITY</i>&gt; [&lt;<i>ID</i>&gt;]</dt> 
<dd>Display the state of the specified entity with the specified identification.</dd>
</dl> <dl> 
<dt><b>aliases</b></dt> 
<dd>Returns all <i>NodeName</i> values associated with a given <i>NodeHostname</i> (useful to get the list of virtual nodes associated with a real node in a configuration where multiple slurmd daemons execute on a single compute node).</dd>
</dl>
<dl> 
<dt><b>assoc_mgr</b></dt> 
<dd>Displays the current contents of the slurmctld's internal cache for users, associations and/or qos. The output can be filtered by different record types:</dd>
</dl> <dl> 
<dt><b>users</b>=&lt;<i>user1</i>&gt;[...,&lt;<i>userN</i>&gt;]</dt> 
<dd>Limit the User Records displayed to those with the specified user name(s). <p><b>NOTE</b>: If <b>PrivateData=users</b> is set in <i>slurm.conf</i>, unprivileged users will be limited to their own records. Privileged users will be able to see all records.</p> </dd>
</dl>
<dl> 
<dt><b>accounts</b>=&lt;<i>acct1</i>&gt;[...,&lt;<i>acctN</i>&gt;]</dt> 
<dd>Limit the Association Records displayed to those with the specified account name(s). <p><b>NOTE</b>: If <b>PrivateData=usage</b> is set in <i>slurm.conf</i>, unprivileged users will be limited to accounts where they are a member or coordinator. Privileged users will be able to see all records.</p> </dd>
</dl>
<dl> 
<dt><b>qos</b>=&lt;<i>qos1</i>&gt;[...,&lt;<i>qosN</i>&gt;]</dt> 
<dd>Limit the QOS Records displayed to those with the specified QOS name(s).</dd>
</dl>
<dl> 
<dt><b>flags</b>={users|assoc|qos}</dt> 
<dd>Specify the desired record type to be displayed. If no flags are specified, all record types are displayed.</dd>
</dl>
<dl> 
<dt><b>bbstat</b></dt> 
<dd>Displays output from the current burst buffer plugin's status tool (slurm_bb_get_status for lua or dwstat for datawarp). Options following <b>bbstat</b> are passed directly to the status tool by the slurmctld daemon and the response returned to the user. Equivalent to <b>dwstat</b>.</dd>
</dl>
<dl> 
<dt><b>burstbuffer</b></dt> 
<dd>Displays the current status of the BurstBuffer plugin.</dd>
</dl>
<dl> 
<dt><b>config</b></dt> 
<dd>Displays parameter names from the configuration files in mixed case (e.g. SlurmdPort=7003) while derived parameters names are in upper case only (e.g. SLURM_VERSION).</dd>
</dl>
<dl> 
<dt><b>daemons</b></dt> 
<dd>Reports which daemons should be running on this node.</dd>
</dl>
<dl> 
<dt><b>dwstat</b></dt> 
<dd>Displays output from the current burst buffer plugin's status tool (slurm_bb_get_status for lua or dwstat for datawarp). Options following <b>dwstat</b> are passed directly to the status tool by the slurmctld daemon and the response returned to the user. Equivalent to <b>bbstat</b>.</dd>
</dl>
<dl> 
<dt><b>federation</b></dt> 
<dd>The federation name that the controller is part of and the sibling clusters part of the federation will be listed.</dd>
</dl>
<dl> 
<dt><b>hostlist</b></dt> 
<dd>Takes a list of host names and prints the hostlist expression for them (the inverse of <b>hostnames</b>). <b>hostlist</b> can also take the absolute pathname of a file (beginning with the character '/') containing a list of hostnames, or a single '-' to have it read from stdin directly. Multiple node names may be specified using simple node range expressions (e.g. &quot;lx[10-20]&quot;). By default <b>hostlist</b> does not sort the node list or make it unique (e.g. tux2,tux1,tux2 = tux[2,1-2]). If you wanted a sorted list use <b>hostlistsorted</b> (e.g. tux2,tux1,tux2 = tux[1-2,2]).</dd>
</dl>
<dl> 
<dt><b>hostlistsorted</b></dt> 
<dd>Takes a list of host names and prints a sorted (but not unique) hostlist expression for them. See <b>hostlist</b>.</dd>
</dl>
<dl> 
<dt><b>hostnames</b></dt> 
<dd>Takes an optional hostlist expression as input and writes a list of individual host names to standard output (one per line). If no hostlist expression is supplied, the contents of the SLURM_JOB_NODELIST environment variable is used. For example &quot;tux[1-3]&quot; is mapped to &quot;tux1&quot;,&quot;tux2&quot; and &quot;tux3&quot; (one hostname per line).</dd>
</dl>
<dl> 
<dt><b>job</b></dt> 
<dd>Displays statistics about all jobs by default. If an optional jobid (numeric or SLUID) is specified, details for just that job will be displayed. If the job does not specify socket-per-node, cores-per-socket or threads-per-core then it will display '*' in the ReqS:C:T=*:*:* field.</dd>
</dl>
<dl> 
<dt><b>licenses</b></dt> 
<dd>Displays statistics about all configured licenses (local and remote) by default. If an optional license name is specified, details for just that license will be displayed.  </dd> 
<dt><b>node</b></dt> 
<dd>Displays statistics about all nodes by default. If an optional nodename is specified, details for just that node will be displayed.</dd>
</dl>
<dl> 
<dt><b>partition</b></dt> 
<dd>Displays statistics about all partitions by default. If an optional partition name is specified, details for just that partition will be displayed.</dd>
</dl>
<dl> 
<dt><b>reservation</b></dt> 
<dd>Displays statistics about all reservations by default. If an optional reservation name is specified, details for just that reservation will be displayed.</dd>
</dl>
<dl> 
<dt><b>slurmd</b></dt> 
<dd>Displays statistics for the slurmd running on the current node.</dd>
</dl>
<dl> 
<dt><b>step</b></dt> 
<dd>Displays statistics about all job steps by default. If an optional jobid (numeric or SLUID) is specified, details about steps for just that job will be displayed. If a jobid.stepid is specified, details for just that step will be displayed. If a container-id=&lt;<i>id</i>&gt; is specified, then the first matching step with the given container-id will be displayed.</dd>
</dl>
<dl> 
<dt><b>topoconf</b></dt> 
<dd>Displays running configurations of multiple topologies in the same format as <i>topology.yaml</i>.</dd>
</dl>
<dl> 
<dt><b>topology</b> [topology_name] [unit=NAME] [node=NAME]</dt> 
<dd>Displays information about the selected topology layout. If no arguments are provided, the default topology will be returned. <p>If a unit is specified, information about that unit will be shown. The <b>unit</b> keyword can be replaced with <b>switch</b>, <b>block</b>, or <b>ring</b> (e.g.block=b2).</p> <p>If one node name is specified, all units connected to that node (and their parent switches) will be shown. If more than one node name is specified, only units that connect to all named nodes will be shown.</p> </dd>
</dl>
<dl> 
<dt><b>shutdown</b> &lt;<i>OPTION</i>&gt;</dt> 
<dd>Instruct Slurm daemons to save current state and terminate. By default, the Slurm controller (slurmctld) forwards the request all other daemons (slurmd daemon on each compute node). An <i>OPTION</i> of <i>slurmctld</i> or <i>controller</i> results in only the slurmctld daemon being shutdown and the slurmd daemons remaining active.</dd>
</dl>
<dl> 
<dt><b>suspend</b> &lt;<i>job_list</i>&gt;</dt> 
<dd>Suspend a running job. The job_list argument is a comma separated list of job IDs. Use the <i>resume</i> command to resume its execution. User processes must stop on receipt of SIGSTOP signal and resume upon receipt of SIGCONT for this operation to be effective. Not all architectures and configurations support job suspension. If a suspended job is requeued, it will be placed in a held state. The time a job is suspended will not count against a job's time limit. Only a privileged user or an account coordinator can suspend jobs.</dd>
</dl>
<dl> 
<dt><b>takeover</b> [&lt;<i>INDEX</i>&gt;]</dt> 
<dd>Instruct one of Slurm's backup controllers (slurmctld) to take over system control. By default the first backup controller (INDEX=1) requests control from the primary and waits for its termination. After that, it switches from backup mode to controller mode. If primary controller can not be contacted, it directly switches to controller mode. This can be used to speed up the Slurm controller fail-over mechanism when the primary node is down. This can be used to minimize disruption if the computer executing the primary Slurm controller is scheduled down. <p><b>NOTE</b>: The primary controller daemon will shut down to allow the secondary to take control. It will take control back at startup.</p> </dd>
</dl>
<dl> 
<dt><b>top</b> &lt;<i>job_list</i>&gt;</dt> 
<dd>Move the specified job IDs to the top of the queue of jobs belonging to the identical user ID, partition name, account, and QOS. The job_list argument is a comma separated ordered list of job IDs. Any job not matching <b>all</b> of those fields will not be effected. Only jobs submitted to a single partition will be effected. This operation changes the order of jobs by adjusting job nice values. The net effect on that user's throughput will be negligible to slightly negative. This operation is disabled by default for unprivileged users, but may be enabled by including <b>SchedulerParameters=enable_user_top</b> in <i>slurm.conf</i>.</dd>
</dl>
<dl> 
<dt><b>token</b> [lifespan=&lt;<i>lifespan</i>&gt;] [username=&lt;<i>username</i>&gt;]</dt> 
<dd>Return an auth token which can be used to support JWT authentication if <i>AuthAltTypes=auth/jwt</i> has been enabled on the system. Supports two optional arguments. <b>lifespan=</b> may be used to specify the token's lifespan in seconds. <b>username</b> (only available to SlurmUser/root) may be used to request a token for a different username. Lifespan can be set to &quot;infinite&quot; to have a token that will not expire. Sites are suggested to use the smallest lifespan required and generate tokens more often instead of using longer lived tokens.</dd>
</dl>
<dl> 
<dt><b>uhold</b> &lt;<i>job_list</i>&gt;</dt> 
<dd>Similar to <b>hold</b>, but places a user-hold on the job even if the <b>uhold</b> command was issued by a privileged user. This allows the job owner or a coordinator to <b>release</b> the job without admin intervention.</dd>
</dl>
<dl> 
<dt><b>update</b> &lt;<i>SPECIFICATION</i>&gt;</dt> 
<dd>Update job, step, node, partition, or reservation configuration per the supplied specification. <i>SPECIFICATION</i> is in the same format as the Slurm configuration file and the output of the <i>show</i> command described above. It may be desirable to execute the <i>show</i> command (described above) on the specific entity you want to update, then use cut-and-paste tools to enter updated configuration values to the <i>update</i>. Note that while most configuration values can be changed using this command, not all can be changed using this mechanism. In particular, the hardware configuration of a node or the physical addition or removal of nodes from the cluster may only be accomplished through editing the Slurm configuration file and executing the <i>reconfigure</i> command (described above).</dd>
</dl>
<dl> 
<dt><b>update</b> &lt;SuspendExc*&gt;[=|+=|-=]&lt;<i>LIST</i>&gt;</dt> 
<dd>Update <i>SuspendExcNodes</i>, <i>SuspendExcParts</i>, or <i>SuspendExcStates</i>. &lt;<i>LIST</i>&gt; is either a NodeList, list of partitions, or list of node states respectively. Use +=/-= to add/remove nodes, partitions, or states to/from the currently configured list. Use = to replace the current list. SuspendExcNodes does not support &quot;+=&quot;/&quot;-=&quot; when the &quot;:&quot; option is used, however, direct assignment &quot;=&quot; is always supported. Consider using &quot;scontrol show config | grep SuspendExc&quot; to see current state of these settings.</dd>
</dl>
<dl> 
<dt><b>version</b></dt> 
<dd>Display the version number of scontrol being executed.</dd>
</dl>
<dl> 
<dt><b>wait_job</b> &lt;<i>job_id</i>&gt;</dt> 
<dd>Wait until a job and all of its nodes are ready for use or the job has entered some termination state. This option is particularly useful in the Slurm Prolog or in the batch script itself if nodes are powered down and restarted automatically as needed. <p><b>NOTE</b>: Don't use scontrol wait_job in PrologSlurmctld or Prolog with PrologFlags=Alloc as this will result in a deadlock.</p> </dd>
<dd> <p><b>NOTE</b>: When using <b>wait_job</b> for an array job, use the <b>SLURM_JOB_ID</b> environment variable to reference the job rather than the <b>SLURM_ARRAY_JOB_ID</b> variable.</p>  </dd></dl>
<dl> 
<dt><b>write batch_script</b> &lt;<i>job_id</i>&gt; [&lt;<i>optional_filename</i>&gt;]</dt> 
<dd>Write the batch script for a given job_id to a file or to stdout. The file will default to <i>slurm-&lt;job_id&gt;.sh</i> if the optional filename argument is not given. The script will be written to stdout if - is given instead of a filename. The batch script can only be retrieved by a privileged user, or by the owner of the job.</dd>
</dl>
<dl> 
<dt><b>write config</b> &lt;<i>optional_filename</i>&gt;</dt> 
<dd>Write the current configuration to a file with the naming convention of &quot;slurm.conf.&lt;datetime&gt;&quot; in the same directory as the original slurm.conf file. If a filename is given that file location with a .&lt;datetime&gt; suffix is created.</dd>
</dl> <h2>INTERACTIVE COMMANDS</h2>
<p><b>NOTE</b>: All commands listed below can be used in the interactive mode, but <i>NOT</i> on the initial command line.</p>

<dl> 
<dt><b>all</b></dt> 
<dd>Show all partitions, their jobs and jobs steps. This causes information to be displayed about partitions that are configured as hidden and partitions that are unavailable to user's group.</dd>
</dl>
<dl> 
<dt><b>cluster</b> &lt;<i>CLUSTER_NAME</i>&gt;</dt> 
<dd>The cluster to issue commands to. Only one cluster name may be specified.</dd>
</dl>
<dl> 
<dt><b>details</b></dt> 
<dd>Causes the <i>show</i> command to provide additional details where available. Job information will include CPUs and NUMA memory allocated on each node. Note that on computers with hyperthreading enabled and Slurm configured to allocate cores, each listed CPU represents one physical core. Each hyperthread on that core can be allocated a separate task, so a job's CPU count and task count may differ. See the <b>--cpu-bind</b> and <b>--mem-bind</b> option descriptions in srun man pages for more information. The <b>details</b> option is currently only supported for the <i>show job</i> command.</dd>
</dl>
<dl> 
<dt><b>exit</b></dt> 
<dd>Terminate scontrol interactive session.</dd>
</dl>
<dl> 
<dt><b>hide</b></dt> 
<dd>Do not display partition, job or jobs step information for partitions that are configured as hidden or partitions that are unavailable to the user's group. This is the default behavior.</dd>
</dl>
<dl> 
<dt><b>oneliner</b></dt> 
<dd>Print information one line per record.</dd>
</dl>
<dl> 
<dt><b>quiet</b></dt> 
<dd>Print no warning or informational messages, only fatal error messages.</dd>
</dl>
<dl> 
<dt><b>quit</b></dt> 
<dd>Terminate the execution of scontrol.</dd>
</dl>
<dl> 
<dt><b>verbose</b></dt> 
<dd>Print detailed event logging. This includes time-stamps on data structures, record counts, etc.</dd>
</dl>
<dl> 
<dt><b>!!</b></dt> 
<dd>Repeat the last command executed.</dd>
</dl> <h2>JOBS - SPECIFICATIONS FOR UPDATE COMMAND</h2>
<p>An unprivileged user may modify their own jobs subject to certain restrictions, as well as jobs and steps in any accounts where they have Coordinator permissions. Most of these fields can only be updated on pending jobs. Some may be updated on running or suspended jobs. A privileged user can modify any jobs without policy restrictions. For instance, if an administrator changes the QOS on a pending job, certain limits such as the TimeLimit will not be changed automatically as changes made by privileged users are allowed to violate these restrictions.</p>

<dl> 
<dt><b>JobName</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Identify the name of jobs to be modified or set the job's name to the specified value. When used to identify jobs to be modified, all jobs belonging to all users are modified unless the <i>UserID</i> option is used to identify a specific user. Either <i>JobId</i> or <i>JobName</i> is required.</dd>
</dl>
<dl> 
<dt><b>Account</b>=&lt;<i>account</i>&gt;</dt> 
<dd>Account name to be changed for this job's resource use. Value may be cleared with blank data value, &quot;Account=&quot;.</dd>
</dl>
<dl> 
<dt><b>AdminComment</b>=&lt;<i>spec</i>&gt;</dt> 
<dd>Arbitrary descriptive string. Can only be set by a Slurm administrator.</dd>
</dl>
<dl> 
<dt><b>ArrayTaskThrottle</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Specify the maximum number of tasks in a job array that can execute at the same time. Set the count to zero in order to eliminate any limit. The task throttle count for a job array is reported as part of its ArrayTaskId field, preceded with a percent sign. For example &quot;ArrayTaskId=1-10%2&quot; indicates the maximum number of running tasks is limited to 2.</dd>
</dl>
<dl> 
<dt><b>BurstBuffer</b>=&lt;<i>spec</i>&gt;</dt> 
<dd>Burst buffer specification to be changed for this job's resource use. Value may be cleared with blank data value, &quot;BurstBuffer=&quot;. Format is burst buffer plugin specific. Only a privileged user can change this parameter.</dd>
</dl>
<dl> 
<dt><b>Clusters</b>=&lt;<i>spec</i>&gt;</dt> 
<dd>Specifies the clusters that the federated job can run on.</dd>
</dl>
<dl> 
<dt><b>ClusterFeatures</b>=&lt;<i>spec</i>&gt;</dt> 
<dd>Specifies features that a federated cluster must have to have a sibling job submitted to it. Slurm will attempt to submit a sibling job to a cluster if it has at least one of the specified features.</dd>
</dl>
<dl> 
<dt><b>Comment</b>=&lt;<i>spec</i>&gt;</dt> 
<dd>Arbitrary descriptive string.</dd>
</dl>
<dl> 
<dt><b>Contiguous</b>={yes|no}</dt> 
<dd>Set the job's requirement for contiguous (consecutive) nodes to be allocated. Possible values are &quot;YES&quot; and &quot;NO&quot;. Only a privileged user can change this parameter to &quot;YES&quot;.</dd>
</dl>
<dl> 
<dt><b>CoreSpec</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Number of cores to reserve per node for system use. The job will be charged for these cores, but be unable to use them. Will be reported as &quot;*&quot; if not constrained. Only a privileged user can change this parameter.</dd>
</dl>
<dl> 
<dt><b>CPUsPerTask</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Change the CPUsPerTask job's value.</dd>
</dl>
<dl> 
<dt><b>Deadline</b>=&lt;<i>time_spec</i>&gt;</dt> 
<dd>Remove the job if no ending is possible before this deadline (start &gt; (deadline - time[-min])). Note that if neither <b>DefaultTime</b> nor <b>MaxTime</b> are configured on the partition the job is in, the job will need to specify some form of time limit (TimeMin/TimeLimit) if a deadline is to be used. The specified deadline must be later than the current time. Only a privileged user can change this parameter. <p>Valid time formats are: <br/> HH:MM[:SS] [AM|PM] <br/> MMDD[YY] or MM/DD[/YY] or MM.DD[.YY] <br/> MM/DD[/YY]-HH:MM[:SS] <br/> YYYY-MM-DD[THH:MM[:SS]] <br/> now[+<i>count</i>[seconds(default)|minutes|hours|days|weeks]] <br/> midnight, elevenses (11 AM), noon, fika (3 PM), teatime (4 PM), or tomorrow</p> <p>One or more time strings may be specified (e.g., 'tomorrow18:00'). If there is a conflict between them, the last one will silently take precedence.</p> </dd>
</dl>
<dl> 
<dt><b>DelayBoot</b>=&lt;<i>time_spec</i>&gt;</dt> 
<dd>Change the time to decide whether to reboot nodes in order to satisfy job's feature specification if the job has been eligible to run for less than this time period. See salloc/sbatch man pages option --delay-boot.</dd>
</dl>
<dl> 
<dt><b>Dependency</b>=&lt;<i>dependency_list</i>&gt;</dt> 
<dd>Defer job's initiation until specified job dependency specification is satisfied. Once a dependency is satisfied, it is removed from the job. Cancel dependency with an empty dependency_list (e.g. &quot;Dependency=&quot;). &lt;<i>dependency_list</i>&gt; is of the form &lt;<i>type:job_id[:job_id][,type:job_id[:job_id]]</i>&gt;. Many jobs can share the same dependency and these jobs may even belong to different users.</dd>
</dl> <dl> 
<dt><b>after:job_id[:jobid...]</b></dt> 
<dd>This job can begin execution after the specified jobs have begun execution or been canceled.</dd>
</dl>
<dl> 
<dt><b>afterany:job_id[:jobid...]</b></dt> 
<dd>This job can begin execution after the specified jobs have terminated.</dd>
</dl>
<dl> 
<dt><b>afternotok:job_id[:jobid...]</b></dt> 
<dd>This job can begin execution after the specified jobs have terminated in some failed state (non-zero exit code, node failure, timed out, etc). This dependency must be added while the specified job is still active or within <b>MinJobAge</b> seconds after the specified job has ended.</dd>
</dl>
<dl> 
<dt><b>afterok:job_id[:jobid...]</b></dt> 
<dd>This job can begin execution after the specified jobs have successfully executed (ran to completion with an exit code of zero). This dependency must be added while the specified job is still active or within <b>MinJobAge</b> seconds after the specified job has ended.</dd>
</dl>
<dl> 
<dt><b>singleton</b></dt> 
<dd>This job can begin execution after any previously launched jobs sharing the same job name and user have terminated. In other words, only one job by that name and owned by that user can be running or suspended at any point in time.</dd>
</dl>
<dl> 
<dt><b>EligibleTime</b>=&lt;<i>time_spec</i>&gt;</dt> 
<dd>See <i>StartTime</i>.</dd>
</dl>
<dl> 
<dt><b>EndTime</b>=&lt;<i>time_spec</i>&gt;</dt> 
<dd>Set the job's expected end time. The job's <b>TimeLimit</b> will be automatically recalculated to reflect the change. When the job ends, this field will be updated with the actual end time. Only a privileged user can extend a job's EndTime.</dd>
</dl>
<dl> 
<dt><b>ExcNodeList</b>=&lt;<i>nodes</i>&gt;</dt> 
<dd>Set the job's list of excluded node. Multiple node names may be specified using simple node range expressions (e.g. &quot;lx[10-20]&quot;). Value may be cleared with blank data value, &quot;ExcNodeList=&quot;.</dd>
</dl>
<dl> 
<dt><b>Extra</b>=&lt;<i>spec</i>&gt;</dt> 
<dd>An arbitrary string enclosed in single or double quotes if using spaces or some special characters. See &lt;https://slurm.schedmd.com/extra_constraints.html&gt; for more details.</dd>
</dl>
<dl> 
<dt><b>Features</b>=&lt;<i>features</i>&gt;</dt> 
<dd>Set the job's required node features. The list of features may include multiple feature names separated by ampersand (AND) and/or vertical bar (OR) operators. For example: <b>Features=&quot;opteron&amp;video&quot;</b> or <b>Features=&quot;fast|faster&quot;</b>. In the first example, only nodes having both the feature &quot;opteron&quot; AND the feature &quot;video&quot; will be used. There is no mechanism to specify that you want one node with feature &quot;opteron&quot; and another node with feature &quot;video&quot; in case no node has both features. If only one of a set of possible options should be used for all allocated nodes, then use the OR operator and enclose the options within square brackets. For example: &quot;<b>Features=[rack1|rack2|rack3|rack4]&quot;</b> might be used to specify that all nodes must be allocated on a single rack of the cluster, but any of those four racks can be used. A request can also specify the number of nodes needed with some feature by appending an asterisk and count after the feature name. For example &quot;<b>Features=graphics*4&quot;</b> indicates that at least four allocated nodes must have the feature &quot;graphics.&quot; Parenthesis are also supported for features to be ANDed together. For example &quot;<b>Features=[(knl&amp;a2a&amp;flat)*4&amp;haswell*2]&quot;</b> indicates the resource allocation should include 4 nodes with ALL of the features &quot;knl&quot;, &quot;a2a&quot;, and &quot;flat&quot; plus 2 nodes with the feature &quot;haswell&quot;. Constraints with node counts may only be combined with AND operators. Value may be cleared with blank data value, for example &quot;Features=&quot;.</dd>
</dl>
<dl> 
<dt><b>Gres</b>=&lt;<i>list</i>&gt;</dt> 
<dd>Specifies a comma-delimited list of generic consumable resources requested per node. The format of each entry on the list is &quot;name[:count[*cpu]]&quot;. The name is that of the consumable resource. The count is the number of those resources with a default value of 1. The specified resources will be allocated to the job on each node allocated unless &quot;*cpu&quot; is appended, in which case the resources will be allocated on a per cpu basis. The available generic consumable resources is configurable in slurm.conf. A list of available generic consumable resources will be printed and the command will exit if the option argument is &quot;help&quot;. Examples of use include &quot;Gres=gpus:2*cpu,disk=40G&quot; and &quot;Gres=help&quot;.</dd>
</dl>
<dl> 
<dt><b>JobId</b>=&lt;<i>job_list</i>&gt;</dt> 
<dd>Identify the job(s) to be updated. The job_list may be a comma separated list of job IDs. Either <i>JobId</i> or <i>JobName</i> is required. If the <i>JobId</i> is equal to the <i>ArrayJobID</i> then the update will affect all of the individual jobs of the array. In that case, to update the specific individual job, the form &lt;<i>ArrayJobID</i>&gt;_&lt;<i>ArrayTaskId</i>&gt; must be used.</dd>
</dl>
<dl> 
<dt><b>Licenses</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Specification of licenses (or other resources available on all nodes of the cluster) as described in salloc/sbatch/srun man pages. <p>An unprivileged user can modify the licenses of pending jobs. A privileged user can modify the licenses of pending or running jobs.</p> </dd>
</dl>
<dl> 
<dt><b>MailType</b>=&lt;<i>types</i>&gt;</dt> 
<dd>Set the mail event types. Valid type values are NONE, BEGIN, END, FAIL, REQUEUE, ALL (equivalent to BEGIN, END, FAIL, REQUEUE, and STAGE_OUT), STAGE_OUT (burst buffer stage out and teardown completed), TIME_LIMIT, TIME_LIMIT_90 (reached 90 percent of time limit), TIME_LIMIT_80 (reached 80 percent of time limit), TIME_LIMIT_50 (reached 50 percent of time limit) and ARRAY_TASKS (send emails for each array task). Multiple type values may be specified in a comma separated list. Unless the ARRAY_TASKS option is specified, mail notifications on job BEGIN, END and FAIL apply to a job array as a whole rather than generating individual email messages for each task in the job array.</dd>
</dl>
<dl> 
<dt><b>MailUser</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Set the user to receive email notification of state changes. A blank string will set the mail user to the default which is the submitting user.</dd>
</dl>
<dl> 
<dt><b>MCSLabel</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Set the MCS label for the job, which will take effect only if a MCS plugin is loaded in slurmctld.</dd>
</dl>
<dl> 
<dt><b>MinCPUsNode</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Set the job's minimum number of CPUs per node to the specified value.</dd>
</dl>
<dl> 
<dt><b>MinMemoryCPU</b>=&lt;<i>mebibytes</i>&gt;</dt> 
<dd>Set the job's minimum real memory required per allocated CPU to the specified value. Either <i>MinMemoryCPU</i> or <i>MinMemoryNode</i> may be set, but not both.</dd>
</dl>
<dl> 
<dt><b>MinMemoryNode</b>=&lt;<i>mebibytes</i>&gt;</dt> 
<dd>Set the job's minimum real memory required per node to the specified value. For running jobs, only reduction is allowed. If the job was submitted with <b>--mem-per-cpu</b>, the new per-node limit replaces the per-CPU limit (compared against the highest per-node allocation across all nodes). Either <i>MinMemoryCPU</i> or <i>MinMemoryNode</i> may be set, but not both (for pending jobs).</dd>
</dl>
<dl> 
<dt><b>MinTmpDiskNode</b>=&lt;<i>mebibytes</i>&gt;</dt> 
<dd>Set the job's minimum temporary disk space required per node to the specified value.</dd>
</dl>
<dl> 
<dt><b>Name</b>[=&lt;<i>name</i>&gt;]</dt> 
<dd>See JobName.</dd>
</dl>
<dl> 
<dt><b>Nice</b>[=&lt;<i>adjustment</i>&gt;]</dt> 
<dd>Update the job with an adjusted scheduling priority within Slurm. With no adjustment value the scheduling priority is decreased by 100. A negative nice value increases the priority, otherwise decreases it. The adjustment range is +/- 2147483645. Only a privileged user can specify a negative adjustment.</dd>
</dl>
<dl> 
<dt><b>NodeList</b>=&lt;<i>nodes</i>&gt;</dt> 
<dd>Change the nodes allocated to a running job to shrink its size. The specified list of nodes must be a subset of the nodes currently allocated to the job. Multiple node names may be specified using simple node range expressions (e.g. &quot;lx[10-20]&quot;). After a job's allocation is reduced, subsequent <b>srun</b> commands must explicitly specify node and task counts which are valid for the new allocation. <p><b>NOTE</b>: The allocated nodes of jobs with arbitrary distribution can not be updated.</p> </dd>
</dl>
<dl> 
<dt><b>NumCPUs</b>=&lt;<i>min_count</i>&gt;[-&lt;<i>max_count</i>&gt;]</dt> 
<dd>Set the job's minimum and optionally maximum count of CPUs to be allocated.</dd>
</dl>
<dl> 
<dt><b>NumNodes</b>=&lt;<i>min_count</i>&gt;[-&lt;<i>max_count</i>&gt;]</dt> 
<dd>Set the job's minimum and optionally maximum count of nodes to be allocated. If the job is already running, use this to specify a node count less than currently allocated and resources previously allocated to the job will be relinquished. After a job's allocation is reduced, subsequent <b>srun</b> commands must explicitly specify node and task counts which are valid for the new allocation. Also see the <i>NodeList</i> parameter above. This is the same as ReqNodes. <p><b>NOTE</b>: The node count of jobs with arbitrary distribution can not be updated.</p> </dd>
</dl>
<dl> 
<dt><b>NumTasks</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Set the job's count of requested tasks to the specified value. The number of tasks started in a specific step inside the allocation may differ from this value, for instance when a different number of tasks is requested on step creation. This is the same as ReqProcs.</dd>
</dl>
<dl> 
<dt><b>OverSubscribe</b>={yes|no}</dt> 
<dd>Set the job's ability to share compute resources (i.e. individual CPUs) with other jobs. Possible values are &quot;YES&quot; and &quot;NO&quot;. This option can only be changed for pending jobs. Only a privileged user can change this parameter.</dd>
</dl>
<dl> 
<dt><b>Partition</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Set the job's partition to the specified value.</dd>
</dl>
<dl> 
<dt><b>Prefer</b>=&lt;<i>features</i>&gt;</dt> 
<dd>Set the job's preferred node features. This list is only preferred, not required like <i>Features</i> is. This list will override what is requested in Features. See <i>Features</i> option above.</dd>
</dl>
<dl> 
<dt><b>Priority</b>=&lt;<i>number</i>&gt;</dt> 
<dd>Set the job's priority to the specified value. Note that a job priority of zero prevents the job from ever being scheduled. By setting a job's priority to zero it is held. Set the priority to a non-zero value to permit it to run and clear any previously set nice value. <p>When a privileged user explicitly sets a job's priority, it is fixed and the priority plugin will no longer modify it. In order to restore the priority/multifactor plugin's ability to manage a job's priority, hold and then release the job.</p> <p>An unprivileged user can only decrease job priority, and the priority plugin may still manage the value. Consider increasing <b>Nice</b> instead.</p> </dd>
</dl>
<dl> 
<dt><b>QOS</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Set the job's QOS (Quality Of Service) to the specified value, or comma separated list of QOS. If requesting a list it will be ordered based on the priority of the QOS given with the first being the highest priority. Value may be cleared with blank data value, &quot;QOS=&quot;.</dd>
</dl>
<dl> 
<dt><b>Reboot</b>={yes|no}</dt> 
<dd>Set the job's flag that specifies whether to force the allocated nodes to reboot before starting the job. This is only supported with some system configurations and therefore it could be silently ignored. Only a Slurm administrator can change this parameter.</dd>
</dl>
<dl> 
<dt><b>ReqCores</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Change the job's requested Cores count.</dd>
</dl>
<dl> 
<dt><b>ReqNodeList</b>=&lt;<i>nodes</i>&gt;</dt> 
<dd>Set the job's list of required node. Multiple node names may be specified using simple node range expressions (e.g. &quot;lx[10-20]&quot;). Value may be cleared with blank data value, &quot;ReqNodeList=&quot;.</dd>
</dl>
<dl> 
<dt><b>ReqNodes</b>=&lt;<i>min_count</i>&gt;[-&lt;<i>max_count</i>&gt;]</dt> 
<dd>See NumNodes.</dd>
</dl>
<dl> 
<dt><b>ReqProcs</b>=&lt;<i>count</i>&gt;</dt> 
<dd>See NumTasks.</dd>
</dl>
<dl> 
<dt><b>ReqSockets</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Change the job's requested socket count.</dd>
</dl>
<dl> 
<dt><b>ReqThreads</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Change the job's requested threads count.</dd>
</dl>
<dl> 
<dt><b>Requeue</b>={0|1}</dt> 
<dd>Stipulates whether a job should be requeued after a node failure: 0 for no, 1 for yes.</dd>
</dl>
<dl> 
<dt><b>ReservationName</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Set the job's reservation to the specified value. Value may be cleared with blank data value, &quot;ReservationName=&quot;.</dd>
</dl>
<dl> 
<dt><b>ResetAccrueTime</b></dt> 
<dd>Set the job's accrue time value to 'now' meaning it will lose any time previously accrued for priority. Helpful if you have a large queue of jobs already in the queue and want to start limiting how many jobs can accrue time without waiting for the queue to flush out.</dd>
</dl>
<dl> 
<dt><b>SiteFactor</b>=&lt;<i>account</i>&gt;</dt> 
<dd>Specify the job's site priority factor in the range of +/-2147483645. Only a privileged user can change this parameter.</dd>
</dl>
<dl> 
<dt><b>StdErr</b>=&lt;<i>filepath</i>&gt;</dt> 
<dd>Set the batch job's stderr file path. Value may be reset to job default with blank data value, &quot;StdErr=&quot;. <p><b>NOTE</b>: By default, StdErr will be merged into StdOut.</p> </dd>
</dl>
<dl> 
<dt><b>StdIn</b>=&lt;<i>filepath</i>&gt;</dt> 
<dd>Set the batch job's stdin file path. Value may be reset to job default with blank data value, &quot;StdIn=&quot;. <p><b>NOTE</b>: By default, StdIn will be '/dev/null'.</p> </dd>
</dl>
<dl> 
<dt><b>StdOut</b>=&lt;<i>filepath</i>&gt;</dt> 
<dd>Set the batch job's stdout file path. Value may be reset to job default with blank data value, &quot;StdOut=&quot;. <p><b>NOTE</b>: By default, StdOut will be based on the <i>JobId</i>.</p> </dd>
</dl>
<dl> 
<dt><b>StartTime</b>=&lt;<i>time_spec</i>&gt;</dt> 
<dd>Set the job's earliest initiation time. It accepts times of the form <i>HH:MM:SS</i> to run a job at a specific time of day (seconds are optional). (If that time is already past, the next day is assumed.) You may also specify <i>midnight</i>, <i>noon</i>, <i>elevenses</i> (11 AM), <i>fika</i> (3 PM) or <i>teatime</i> (4 PM) and you can have a time-of-day suffixed with <i>AM</i> or <i>PM</i> for running in the morning or the evening. You can also say what day the job will be run, by specifying a date of the form <i>MMDDYY</i> or <i>MM/DD/YY</i> or <i>MM.DD.YY</i>, or a date and time as <i>YYYY-MM-DD[THH:MM[:SS]]</i>. You can also give times like <i>now + count time-units</i>, where the time-units can be <i>seconds</i> (default), <i>minutes</i>, <i>hours</i>, <i>days</i>, or <i>weeks</i>. The keywords <i>today</i> and <i>tomorrow</i> may also be used.</dd>
</dl> <p>Notes on date/time specifications: <br/> - although the 'seconds' field of the HH:MM:SS time specification is allowed by the code, note that the poll time of the Slurm scheduler is not precise enough to guarantee dispatch of the job on the exact second. The job will be eligible to start on the next poll following the specified time. The exact poll interval depends on the Slurm scheduler (e.g., 60 seconds with the default sched/builtin). <br/> - if no time (HH:MM:SS) is specified, the default is (00:00:00). <br/> - if a date is specified without a year (e.g., MM/DD) then the current year is assumed, unless the combination of MM/DD and HH:MM:SS has already passed for that year, in which case the next year is used.</p> <dl> 
 

</dl>
<dl> 
<dt><b>Switches</b>=&lt;<i>count</i>&gt;[@&lt;<i>max-time-to-wait</i>&gt;]</dt> 
<dd>When a tree topology is used, this defines the maximum count of switches desired for the job allocation. If Slurm finds an allocation containing more switches than the count specified, the job remain pending until it either finds an allocation with desired switch count or the time limit expires. By default there is no switch count limit and no time limit delay. Set the count to zero in order to clean any previously set count (disabling the limit). The job's maximum time delay may be limited by setting <b>SchedulerParameters=max_switch_wait=#</b> in <i>slurm.conf</i>. Also see <i>wait-for-switch</i>.</dd>
</dl>
<dl> 
<dt><b>TasksPerNode</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Change the job's requested TasksPerNode. Only a privileged user can change this parameter.</dd>
</dl>
<dl> 
<dt><b>ThreadSpec</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Number of threads to reserve per node for system use. The job will be charged for these threads, but be unable to use them. Will be reported as &quot;*&quot; if not constrained.</dd>
</dl>
<dl> 
<dt><b>TimeLimit</b>=&lt;<i>time</i>&gt;</dt> 
<dd>The job's time limit. Output format is [days-]hours:minutes:seconds or &quot;UNLIMITED&quot;. Input format (for <b>update</b> command) set is minutes, minutes:seconds, hours:minutes:seconds, days-hours, days-hours:minutes or days-hours:minutes:seconds. Time resolution is one minute and second values are rounded up to the next minute. If changing the time limit of a job, either specify a new time limit value or precede the time and equal sign with a &quot;+&quot; or &quot;-&quot; to increment or decrement the current time limit (e.g. &quot;TimeLimit+=30&quot;). In order to increment or decrement the current time limit, the <i>JobId</i> specification must precede the <i>TimeLimit</i> specification. Note that incrementing or decrementing the time limit for a job array is only allowed before the job array has been split into more than one job record. Only a privileged user can increase a running or suspended job's TimeLimit.</dd>
</dl>
<dl> 
<dt><b>TimeMin</b>=&lt;<i>timespec</i>&gt;</dt> 
<dd>Change TimeMin value which specifies the minimum time limit minutes of the job.</dd>
</dl>
<dl> 
<dt><b>UserID</b>=&lt;<i>UID</i> or <i>name</i>&gt;</dt> 
<dd>Used with the <i>JobName</i> option to identify jobs to be modified. Either a user name or numeric ID (UID), may be specified.</dd>
</dl>
<dl> 
<dt><b>wait-for-switch</b>=&lt;<i>seconds</i>&gt;</dt> 
<dd>Change max time to wait for a switch &lt;seconds&gt; secs.</dd>
</dl>
<dl> 
<dt><b>WCKey</b>=&lt;<i>key</i>&gt;</dt> 
<dd>Set the job's workload characterization key to the specified value.</dd>
</dl>
<dl> 
<dt><b>WorkDir</b>=&lt;<i>directory_name</i>&gt;</dt> 
<dd>Set the job's working directory to the specified value. Note that this may only be set for jobs in the PENDING state, and that jobs may fail to launch if they rely on relative paths to the originally submitted WorkDir.</dd>
</dl> <h2>JOBS - SPECIFICATIONS FOR SHOW COMMAND</h2>
<p>The &quot;show&quot; command, when used with the &quot;job&quot; or &quot;job &lt;jobid&gt;&quot; entity displays detailed information about a job or jobs. Much of this information may be modified using the &quot;update job&quot; command as described above. However, the following fields displayed by the show job command are read-only and cannot be modified:</p>

<dl> 
<dt><b>AllocNode:Sid</b></dt> 
<dd>Local node and system id making the resource allocation.</dd>
</dl>
<dl> 
<dt><b>BatchFlag</b></dt> 
<dd>Jobs submitted using the sbatch command have BatchFlag set to 1. The BatchFlag will be incremented past 1 if the job is requeued due to a failure. Jobs submitted using other commands have BatchFlag set to 0 and will not be incremented.</dd>
</dl>
<dl> 
<dt><b>ExitCode</b>=&lt;<i>exit</i>&gt;:&lt;<i>sig</i>&gt;</dt> 
<dd>Exit status reported for the job by the wait() function. The first number is the exit code, typically as set by the exit() function. The second number of the signal that caused the process to terminate if it was terminated by a signal.</dd>
</dl>
<dl> 
<dt><b>GroupId</b></dt> 
<dd>The group under which the job was submitted.</dd>
</dl>
<dl> 
<dt><b>JobState</b></dt> 
<dd>The current state of the job.</dd>
</dl>
<dl> 
<dt><b>NodeListIndices</b></dt> 
<dd>The NodeIndices expose the internal indices into the node table associated with the node(s) allocated to the job.</dd>
</dl>
<dl> 
<dt><b>NtasksPerN:B:S:C</b>=&lt;<i>tasks_per_node</i>&gt;:&lt;<i>tasks_per_baseboard</i>&gt;:&lt;<i>tasks_per_socket</i>&gt;:&lt;<i>tasks_per_core</i>&gt;</dt> 
<dd>Specifies the number of tasks to be started per hardware component (node, baseboard, socket and core). Unconstrained values may be shown as &quot;0&quot; or &quot;*&quot;.</dd>
</dl>
<dl> 
<dt><b>PreemptEligibleTime</b></dt> 
<dd>Time the job becomes eligible for preemption. Modified by PreemptExemptTime, either from the global option in slurm.conf or the job QOS. This is hidden if the job has not started or if PreemptMode=OFF.</dd>
</dl>
<dl> 
<dt><b>PreemptTime</b></dt> 
<dd>Time at which job was signaled that it was selected for preemption. This value is only meaningful for <i>PreemptMode=CANCEL</i> and <i>PreemptMode=REQUEUE</i> and for jobs in a partition or QOS that has a GraceTime value designated. This is hidden if the job has not started or if <i>PreemptMode=OFF</i>.</dd>
</dl>
<dl> 
<dt><b>PreSusTime</b></dt> 
<dd>Time the job ran prior to last suspend.</dd>
</dl>
<dl> 
<dt><b>Reason</b></dt> 
<dd>The reason a job has not been started by the scheduler: e.g., waiting for &quot;Resources&quot;. Details of job reason codes are found on this page: &lt;https://slurm.schedmd.com/job_reason_codes.html&gt;</dd>
</dl>
<dl> 
<dt><b>ReqB:S:C:T</b>=&lt;<i>baseboard_count</i>&gt;:&lt;<i>socket_per_baseboard_count</i>&gt;:&lt;<i>core_per_socket_count</i>&gt;:&lt;<i>thread_per_core_count</i>&gt;</dt> 
<dd>Specifies the count of various hardware components requested by the job. Unconstrained values may be shown as &quot;0&quot; or &quot;*&quot;. The job submission flags <b>--extra-node-info</b>, <b>--cores-per-socket</b>, and <b>--threads-per-core</b> set the values of &quot;C&quot; and &quot;T&quot;.</dd>
</dl>
<dl> 
<dt><b>SecsPreSuspend</b>=&lt;<i>seconds</i>&gt;</dt> 
<dd>If the job is suspended, this is the run time accumulated by the job (in seconds) prior to being suspended.</dd>
</dl>
<dl> 
<dt><b>SegmentSize</b>=&lt;<i>size</i>&gt;</dt> 
<dd>Requested segment size for the job.</dd>
</dl>
<dl> 
<dt><b>Socks/Node</b>=&lt;count&gt;</dt> 
<dd>Count of desired sockets per node</dd>
</dl>
<dl> 
<dt><b>SubmitTime</b></dt> 
<dd>The time and date stamp (in localtime) the job was submitted. The format of the output is identical to that of the EndTime field. <p><b>NOTE</b>: If a job is requeued, the submit time is reset. To obtain the original submit time it is necessary to use the &quot;sacct -j &lt;job_id[.&lt;step_id&gt;]&quot; command also designating the -D or --duplicate option to display all duplicate entries for a job.</p> </dd>
</dl>
<dl> 
<dt><b>SuspendTime</b></dt> 
<dd>Time the job was last suspended or resumed. <p>NOTE on information displayed for various job states: When you submit a request for the &quot;show job&quot; function the scontrol process makes an RPC request call to slurmctld with a REQUEST_JOB_INFO message type. If the state of the job is PENDING, then it returns some detail information such as: min_nodes, min_procs, cpus_per_task, etc. If the state is other than PENDING the code assumes that it is in a further state such as RUNNING, COMPLETE, etc. In these cases the code explicitly returns zero for these values. These values are meaningless once the job resources have been allocated and the job has started.</p> </dd>
</dl> <h2>STEPS - SPECIFICATIONS FOR UPDATE COMMAND</h2>
<dl> 
<dt><b>StepId</b>=&lt;<i>job_id</i>&gt;[.&lt;<i>step_id</i>&gt;]</dt> 
<dd>Identify the step to be updated. If the job_id is given, but no step_id is specified then all steps of the identified job will be modified. This specification is required.</dd>
</dl>
<dl> 
<dt><b>TimeLimit</b>=&lt;<i>time</i>&gt;</dt> 
<dd>The job's time limit. Output format is [days-]hours:minutes:seconds or &quot;UNLIMITED&quot;. Input format (for <b>update</b> command) set is minutes, minutes:seconds, hours:minutes:seconds, days-hours, days-hours:minutes or days-hours:minutes:seconds. Time resolution is one minute and second values are rounded up to the next minute. If changing the time limit of a step, either specify a new time limit value or precede the time with a &quot;+&quot; or &quot;-&quot; to increment or decrement the current time limit (e.g. &quot;TimeLimit=+30&quot;). In order to increment or decrement the current time limit, the <i>StepId</i> specification must precede the <i>TimeLimit</i> specification.</dd>
</dl> <h2>NODES - SPECIFICATIONS FOR CREATE COMMAND</h2>
<p>Provide the same NodeName configuration as found in the slurm.conf. See slurm.conf man page for details. Only State=CLOUD and State=FUTURE nodes are allowed.</p>
 <h2>NODES - SPECIFICATIONS FOR UPDATE COMMAND</h2>
<dl> 
<dt><b>NodeName</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Identify the node(s) to be updated. Multiple node names may be specified using simple node range expressions (e.g. &quot;lx[10-20]&quot;). Nodesets can also be specified by themselves or mixed with node range expressions, using a comma as a list separator. If the keyword &quot;ALL&quot; is specified alone, then the update will be attempted against all the nodes in the local cluster. This specification is required.</dd>
</dl>
<dl> 
<dt><b>ActiveFeatures</b>=&lt;<i>features</i>&gt;</dt> 
<dd>Identify the feature(s) currently active on the specified node. Any previously active feature specification will be overwritten with the new value. Also see <i>AvailableFeatures</i>. Typically <i>ActiveFeatures</i> will be identical to <i>AvailableFeatures</i>; however <i>ActiveFeatures</i> may be configured as a subset of the <i>AvailableFeatures</i>. For example, a node may be booted in multiple configurations. In that case, all possible configurations may be identified as <i>AvailableFeatures</i>, while <i>ActiveFeatures</i> would identify the current node configuration. When updating the ActiveFeatures with scontrol, the change is only made in slurmctld. When using a node_features plugin the state/features of the node must be updated on the node such that a new node start will report the updated state/features.</dd>
</dl>
<dl> 
<dt><b>AvailableFeatures</b>=&lt;<i>features</i>&gt;</dt> 
<dd>Identify the feature(s) available on the specified node. Any previously defined available feature specification will be overwritten with the new value. AvailableFeatures assigned via <b>scontrol</b> will only persist across the restart of the slurmctld daemon with the <i>-R</i> option and state files preserved or slurmctld's receipt of a SIGHUP. Update slurm.conf with any changes meant to be persistent across normal restarts of slurmctld or the execution of <b>scontrol reconfig</b>. <p><b>NOTE</b>: Available features being removed via <b>scontrol</b> must not be active (i.e. remove them from <i>ActiveFeatures</i> first).</p> </dd>
</dl>
<dl> 
<dt><b>CertToken</b>=&lt;<i>token</i>&gt;</dt> 
<dd>Unique token string used by certmgr plugin interface to validate node identity.</dd>
</dl>
<dl> 
<dt><b>Comment</b>=&lt;<i>comment</i>&gt;</dt> 
<dd>Arbitrary descriptive string. Use quotes to enclose a comment having more than one word</dd>
</dl>
<dl> 
<dt><b>CpuBind</b>=&lt;<i>node</i>&gt;</dt> 
<dd>Specify the task binding mode to be used by default for this node. Supported options include: &quot;none&quot;, &quot;socket&quot;, &quot;ldom&quot; (NUMA), &quot;core&quot;, &quot;thread&quot; and &quot;off&quot; (remove previous binding mode).</dd>
</dl>
<dl> 
<dt><b>Extra</b>=&lt;<i>comment</i>&gt;</dt> 
<dd>Arbitrary string on the node. Use quotes to enclose a string having more than one word. See &lt;https://slurm.schedmd.com/extra_constraints.html&gt; for more details.</dd>
</dl>
<dl> 
<dt><b>Gres</b>=&lt;<i>gres</i>&gt;</dt> 
<dd>Identify generic resources to be associated with the specified node. Any previously defined generic resources will be overwritten with the new value. Specifications for multiple generic resources should be comma separated. Each resource specification consists of a name followed by an optional colon with a numeric value (default value is one) (e.g. &quot;Gres=bandwidth:10000&quot;). Modification of GRES count associated with specific files (e.g. GPUs) is not allowed other than to set their count on a node to zero. In order to change the GRES count to another value, modify your slurm.conf and gres.conf files and restart daemons. If GRES are associated with specific sockets, that information will be reported For example if all 4 GPUs on a node are all associated with socket zero, then &quot;Gres=gpu:4(S:0)&quot;. If associated with sockets 0 and 1 then &quot;Gres=gpu:4(S:0-1)&quot;. Generic resources assigned via <b>scontrol</b> will only persist across the restart of the slurmctld daemon with the <i>-R</i> option and state files preserved or slurmctld's receipt of a SIGHUP. Update slurm.conf with any changes meant to be persistent across normal restarts of slurmctld or the execution of <b>scontrol reconfig</b>.</dd>
</dl>
<dl> 
<dt><b>InstanceId</b>=&lt;<i>instance_id</i>&gt;</dt> 
<dd>Cloud instance ID. Multiple IDs may be specified using the same syntax as a node range expression (used in <b>NodeName</b>). If multiple IDs are specified, the total number must match the number of nodes being updated.</dd>
</dl>
<dl> 
<dt><b>InstanceType</b>=&lt;<i>instance_type</i>&gt;</dt> 
<dd>Cloud instance type. Multiple types may be specified using the same syntax as a node range expression (used in <b>NodeName</b>). If multiple types are specified, the total number must match the number of nodes being updated.</dd>
</dl>
<dl> 
<dt><b>NodeAddr</b>=&lt;<i>node address</i>&gt;</dt> 
<dd>Name that a node should be referred to in establishing a communications path. This name will be used as an argument to the getaddrinfo() function for identification. If a node range expression is used to designate multiple nodes, they must exactly match the entries in the <i>NodeName</i> (e.g. &quot;NodeName=lx[0-7] NodeAddr=elx[0-7]&quot;). <i>NodeAddr</i> may also contain IP addresses.</dd>
</dl>
<dl> 
<dt><b>NodeHostname</b>=&lt;<i>node hostname</i>&gt;</dt> 
<dd>Typically this would be the string that &quot;/bin/hostname -s&quot; returns. It may also be the fully qualified domain name as returned by &quot;/bin/hostname -f&quot; (e.g. &quot;foo1.bar.com&quot;), or any valid domain name associated with the host through the host database (/etc/hosts) or DNS, depending on the resolver settings. Note that if the short form of the hostname is not used, it may prevent use of hostlist expressions (the numeric portion in brackets must be at the end of the string). A node range expression can be used to specify a set of nodes. If an expression is used, the number of nodes identified by <i>NodeHostname</i> must be identical to the number of nodes identified by <i>NodeName</i>.</dd>
</dl>
<dl> 
<dt><b>Reason</b>=&lt;<i>reason</i>&gt;</dt> 
<dd>Identify the reason the node is in a &quot;DOWN&quot;, &quot;DRAINED&quot;, &quot;DRAINING&quot;, &quot;FAILING&quot; or &quot;FAIL&quot; state. Use quotes to enclose a reason having more than one word.</dd>
</dl>
<dl> 
<dt><b>ResumeAfter</b>=&lt;<i>seconds</i>&gt;</dt> 
<dd>Schedule a node state resume after this amount of seconds, when its state is updated to &quot;DOWN&quot; or &quot;DRAIN&quot;. Upon state resume, the node's state will be changed from <b>DRAIN</b>, <b>DRAINING</b>, <b>DOWN</b> or <b>REBOOT</b> to <b>IDLE</b> and <b>NoResp</b>. slurmctld will then attempt to contact slurmd to request that the node register itself. <p><b>NOTE</b>: A value of -1 will unschedule the node state resume.</p> </dd>
</dl>
<dl> 
<dt><b>State</b>=&lt;<i>state</i>&gt;</dt> 
<dd>Assign one of the following states/actions to the node(s) specified by the update command.</dd>
</dl> <dl> 
<dt><b>CANCEL_REBOOT</b></dt> 
<dd>Cancels a pending reboot on the node (same as <i>scontrol</i> <i>cancel_reboot &lt;node&gt;</i>).</dd>
</dl>
<dl> 
<dt><b>DOWN</b></dt> 
<dd>Stop all running and suspended jobs and make the node unavailable for new jobs.</dd>
</dl>
<dl> 
<dt><b>DRAIN</b></dt> 
<dd>Indicates that no new jobs may be started on this node. Existing jobs are allowed to run to completion, leaving the node in a <b>DRAINED</b> state once all the jobs have completed.</dd>
</dl>
<dl> 
<dt><b>FAIL</b></dt> 
<dd>Similar to <b>DRAIN</b> except that some applications will seek to relinquish those nodes before the job completes.</dd>
</dl>
<dl> 
<dt><b>FUTURE</b></dt> 
<dd>Indicates the node is not fully configured, but is expected to be available at some point in the future.</dd>
</dl>
<dl> 
<dt><b>IDLE</b></dt> 
<dd>Will clear <b>DOWN</b>, <b>DRAIN</b> and <b>FAIL</b> states. Will set the state to <b>IDLE</b> and <b>NoResp</b>. slurmctld will then attempt to contact slurmd to request that the node register itself. Once registered, the node state will then remove the <b>NoResp</b> flag and will resume normal operations.</dd>
</dl>
<dl> 
<dt><b>NoResp</b></dt> 
<dd>This will set the &quot;Not Responding&quot; flag for a node without changing its underlying state.</dd>
</dl>
<dl> 
<dt><b>RESUME</b></dt> 
<dd>Not an actual node state, but will change a node state from <b>DRAIN</b>, <b>DRAINING</b>, <b>DOWN</b> or <b>REBOOT</b> to <b>IDLE</b> and <b>NoResp</b>. slurmctld will then attempt to contact slurmd to request that the node register itself. Once registered, the node state will then remove the <b>NoResp</b> flag and will resume normal operations. It will also clear the <b>POWERING_DOWN</b> state of a node and make it eligible to be allocated.</dd>
</dl>
<dl> 
<dt><b>UNDRAIN</b></dt> 
<dd>Clears the node from being drained (like <b>RESUME</b>), but will not change the node's base state (e.g. <b>DOWN</b>). <b>UNDRAIN</b> requires a valid node registration before new jobs can be scheduled on the node. Setting a node <b>DOWN</b> will cause all running and suspended jobs on that node to be terminated.</dd>
<dd> <p>While all of the above states are valid, some of them are not valid new node states given their prior state.</p> <p><b>NOTE</b>: The scontrol command should not be used to change node state on Cray systems. Use Cray tools such as <i>xtprocadmin</i> instead.</p> </dd></dl>
<dl> 
<dt><b>Topology</b>=&lt;<i>topology_name</i>&gt;:&lt;<i>topology_unit</i>&gt;[,&lt;<i>topology_name</i>&gt;:&lt;<i>topology_unit</i>&gt;,...]</dt> 
<dd>Where &lt;<i>topology_unit</i>&gt; is the name of the block, leaf switch, or ring. A ring name must be followed by its numeric position in the ring (colon-delimited, e.g., Topology=topo-ring:ring1:2). The ring position must be 0 when creating a new ring. A switch name may be followed by one or more intermediate switch names, which will be created if needed (colon-delimited, e.g., Topology=topo-tree:sw_root:s1:s2). This configuration overrides node topology affiliation settings from <i>topology.conf</i> and <i>topology.yaml</i>.</dd>
</dl>
<dl> 
<dt><b>Weight</b>=&lt;<i>weight</i>&gt;</dt> 
<dd>Identify weight to be associated with specified nodes. This allows dynamic changes to weight associated with nodes, which will be used for the subsequent node allocation decisions. Weight assigned via <b>scontrol</b> will only persist across the restart of the slurmctld daemon with the <i>-R</i> option and state files preserved or slurmctld's receipt of a SIGHUP. Update slurm.conf with any changes meant to be persistent across normal restarts of slurmctld or the execution of <b>scontrol reconfig</b>.</dd>
</dl> <h2>NODES - SPECIFICATIONS FOR SHOW COMMAND</h2>
<dl> 
<dt><b>AllocMem</b></dt> 
<dd>The total memory, in MiB, currently allocated by jobs on the node.</dd>
</dl>
<dl> 
<dt><b>CPULoad</b></dt> 
<dd>CPU load of a node as reported by the OS.</dd>
</dl>
<dl> 
<dt><b>CPUSpecList</b></dt> 
<dd>The list of Slurm abstract CPU IDs on this node reserved for exclusive use by the Slurm compute node daemons (slurmd, slurmstepd).</dd>
</dl>
<dl> 
<dt><b>FreeMem</b></dt> 
<dd>The total memory, in MiB, currently free on the node as reported by the OS.</dd>
</dl>
<dl> 
<dt><b>LastBusyTime</b></dt> 
<dd>The last time the node was busy (i.e. last time the node had jobs on it). This time is used in PowerSave to determine when to suspend nodes (e.g. now - LastBusy &gt; SuspendTime).</dd>
</dl>
<dl> 
<dt><b>MemSpecLimit</b></dt> 
<dd>The combined memory limit, in mebibytes, on this node for the Slurm compute node daemons (slurmd, slurmstepd).</dd>
</dl>
<dl> 
<dt><b>RealMemory</b></dt> 
<dd>The total memory, in MiB, on the node.</dd>
</dl>
<dl> 
<dt><b>State</b></dt> 
<dd>Identify the state(s) assigned to the node with '+' delimited state flags. <p>States:</p> </dd>
</dl> <dl> 
<dt><b>ALLOCATED</b></dt> 
<dd>Indicates that the node has all CPUs allocated to job(s) running on the node.</dd>
</dl>
<dl> 
<dt><b>DOWN</b></dt> 
<dd>The node does not have any running jobs and is unavailable for new work.</dd>
</dl>
<dl> 
<dt><b>ERROR</b></dt> 
<dd>The node is in an error state. Consult the logs for more information about what caused this state.</dd>
</dl>
<dl> 
<dt><b>FUTURE</b></dt> 
<dd>The node is currently not fully configured, but expected to be available at some point in the indefinite future for use.</dd>
</dl>
<dl> 
<dt><b>IDLE</b></dt> 
<dd>Indicates that the node is available for work but does not currently have any jobs assigned to it.</dd>
</dl>
<dl> 
<dt><b>MIXED</b></dt> 
<dd>Indicates that the node is in multiple states. For instance if only part of the node is <b>ALLOCATED</b> and the rest of the node is <b>IDLE</b> the state will be <b>MIXED</b>.</dd>
</dl>
<dl> 
<dt><b>UNKNOWN</b></dt> 
<dd>The node has not yet registered with the controller and its state is not known.</dd>
<dd> <p>Flags:</p> </dd></dl> <dl> 
<dt><b>CLOUD</b></dt> 
<dd>Indicates that the node is configured as a cloud node, to be brought up on demand, but not currently running.</dd>
</dl>
<dl> 
<dt><b>COMPLETING</b></dt> 
<dd>Indicates that the only job on the node or that all jobs on the node are in the process of completing.</dd>
</dl>
<dl> 
<dt><b>DRAIN</b></dt> 
<dd>The node is not accepting any new jobs and any currently running jobs will complete.</dd>
</dl>
<dl> 
<dt><b>DYNAMIC</b></dt> 
<dd>Slurm allows you to define multiple types of nodes in a FUTURE state. When starting <b>slurmd</b> on a node you can specify the <b>-F</b> flag to have the node match and use an existing definition in your slurm.conf file. The DYNAMIC state indicates that the node was started as a Dynamic Future node.</dd>
</dl>
<dl> 
<dt><b>INVALID_REG</b></dt> 
<dd>The node did not register correctly with the controller. This happens when a node registers with less resources than configured in the slurm.conf file. The node will clear from this state with a valid registration (i.e. a slurmd restart is required).</dd>
</dl>
<dl> 
<dt><b>MAINTENANCE</b></dt> 
<dd>The node is currently in a reservation that includes the <i>maintenance</i> flag.</dd>
</dl>
<dl> 
<dt><b>NOT_RESPONDING</b></dt> 
<dd>Node is not responding.</dd>
</dl>
<dl> 
<dt><b>POWER_DOWN</b></dt> 
<dd>Node is pending power down.</dd>
</dl>
<dl> 
<dt><b>POWERED_DOWN</b></dt> 
<dd>Node is currently powered down and not capable of running any jobs.</dd>
</dl>
<dl> 
<dt><b>POWERING_DOWN</b></dt> 
<dd>Node is in the process of powering down.</dd>
</dl>
<dl> 
<dt><b>POWERING_UP</b></dt> 
<dd>Node is in the process of powering up.</dd>
</dl>
<dl> 
<dt><b>PLANNED</b></dt> 
<dd>The node is earmarked for a job that will start in the future.</dd>
</dl>
<dl> 
<dt><b>REBOOT_ISSUED</b></dt> 
<dd>A reboot request has been sent to the agent configured to handle this request.</dd>
</dl>
<dl> 
<dt><b>REBOOT_REQUESTED</b></dt> 
<dd>A request to reboot this node has been made, but hasn't been handled yet.</dd>
</dl>
<dl> 
<dt><b>RESERVED</b></dt> 
<dd>Indicates the node is in an advanced reservation and not generally available.</dd>
</dl> 
<dl> 
<dt>The meaning of the energy information is as follows:</dt> 

</dl> <dl> 
<dt><b>CurrentWatts</b></dt> 
<dd>The instantaneous power consumption of the node at the time of the last node energy accounting sample, in watts.</dd>
</dl>
<dl> 
<dt><b>LowestJoules</b></dt> 
<dd>The energy consumed by the node between the last time it was powered on and the last time it was registered by slurmd, in joules.</dd>
</dl>
<dl> 
<dt><b>ConsumedJoules</b></dt> 
<dd>The energy consumed by the node between the last time it was registered by the slurmd daemon and the last node energy accounting sample, in joules.</dd>
</dl>
<p>If the reported value is &quot;n/s&quot; (not supported), the node does not support the configured <b>AcctGatherEnergyType</b> plugin. If the reported value is zero, energy accounting for nodes is disabled.</p>  <h2>PARTITIONS - SPECIFICATIONS FOR CREATE AND UPDATE COMMANDS</h2>
<dl> 
<dt><b>PartitionName</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Identify the partition to be updated. This specification is required.</dd>
</dl>
<dl> 
<dt><b>AllocNodes</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Comma separated list of nodes from which users can execute jobs in the partition. Node names may be specified using the node range expression syntax described above. The default value is &quot;ALL&quot;.</dd>
</dl>
<dl> 
<dt><b>AllowAccounts</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Comma-separated list of accounts which may execute jobs in the partition. The default value is &quot;ALL&quot;. This list is hierarchical, meaning subaccounts are included automatically. <b>NOTE</b>: If AllowAccounts is used then DenyAccounts will not be enforced. Also refer to DenyAccounts.</dd>
</dl>
<dl> 
<dt><b>AllowGroups</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Identify the user groups which may use this partition. Multiple groups may be specified in a comma separated list. To permit all groups to use the partition specify &quot;AllowGroups=ALL&quot;.</dd>
</dl>
<dl> 
<dt><b>AllowQOS</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Identify the QOSs which may use this partition. Multiple QOSs may be specified in a comma separated list. To permit all QOSs to use the partition specify &quot;AllowQOS=ALL&quot;.</dd>
</dl>
<dl> 
<dt><b>Alternate</b>=&lt;<i>partition name</i>&gt;</dt> 
<dd>Alternate partition to be used if the state of this partition is &quot;DRAIN&quot; or &quot;INACTIVE.&quot; The value &quot;NONE&quot; will clear a previously set alternate partition.</dd>
</dl>
<dl> 
<dt><b>CpuBind</b>=&lt;<i>node</i>&gt;</dt> 
<dd>Specify the task binding mode to be used by default for this partition. Supported options include: &quot;none&quot;, &quot;socket&quot;, &quot;ldom&quot; (NUMA), &quot;core&quot;, &quot;thread&quot; and &quot;off&quot; (remove previous binding mode).</dd>
</dl>
<dl> 
<dt><b>Default</b>={yes|no}</dt> 
<dd>Specify if this partition is to be used by jobs which do not explicitly identify a partition to use. Possible output values are &quot;YES&quot; and &quot;NO&quot;. In order to change the default partition of a running system, use the scontrol update command and set Default=yes for the partition that you want to become the new default.</dd>
</dl>
<dl> 
<dt><b>DefaultTime</b>=&lt;<i>time</i>&gt;</dt> 
<dd>Run time limit used for jobs that don't specify a value. If not set then MaxTime will be used. Format is the same as for MaxTime.</dd>
</dl>
<dl> 
<dt><b>DefMemPerCPU</b>=&lt;<i>MB</i>&gt;</dt> 
<dd>Set the default memory to be allocated per CPU for jobs in this partition. The memory size is specified in mebibytes.</dd>
</dl>
<dl> 
<dt><b>DefMemPerNode</b>=&lt;<i>MB</i>&gt;</dt> 
<dd>Set the default memory to be allocated per node for jobs in this partition. The memory size is specified in mebibytes.</dd>
</dl>
<dl> 
<dt><b>DenyAccounts</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Comma-separated list of accounts which may not execute jobs in the partition. By default, no accounts are denied access. This list is hierarchical, meaning subaccounts are included automatically. <b>NOTE</b>: If AllowAccounts is used then DenyAccounts will not be enforced. Also refer to AllowAccounts.</dd>
</dl>
<dl> 
<dt><b>DenyQOS</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Identify the QOSs which should be denied access to this partition. Multiple QOSs may be specified in a comma separated list.</dd>
</dl>
<dl> 
<dt><b>DisableRootJobs</b>={yes|no}</dt> 
<dd>Specify if jobs can be executed as user root. Possible values are &quot;YES&quot; and &quot;NO&quot;.</dd>
</dl>
<dl> 
<dt><b>Exclusive</b>={no|none|node|user|topo}</dt> 
<dd>Set partition-level exclusivity to a single mode.</dd>
</dl> <dl> 
<dt><b>NO</b> (or <b>NONE</b>): no partition-level exclusivity (default).</dt> 
 
<dt><b>NODE</b>: allocate whole nodes (similar to job <b>--exclusive</b>).</dt> 
<dd>This implies <b>Oversubscribe=NO</b>.</dd> 
<dt><b>USER</b>: only one user's jobs may share a node (similar to</dt> 
<dd><b>--exclusive=user</b>).</dd> 
<dt><b>TOPO</b>: only one job per topology segment (similar to</dt> 
<dd><b>--exclusive=topo</b>); also implies <b>NODE</b>. This implies <b>Oversubscribe=NO</b></dd> 
<dt>See the <b>Exclusive</b> entry in <b>slurm.conf</b>(5) for full semantics.</dt> 

</dl> <p>Older <b>ExclusiveUser=YES</b> and <b>ExclusiveTopo=YES</b> are still accepted and are equivalent to <b>Exclusive=USER</b> and <b>Exclusive=TOPO</b> respectively. <b>ExclusiveUser=YES</b> and <b>ExclusiveTopo=YES</b> are mutually exclusive. If both deprecated options are set for the same partition, <b>ExclusiveUser</b> will be ignored.</p>

<dl> 
<dt><b>GraceTime</b>=&lt;<i>seconds</i>&gt;</dt> 
<dd>Specifies, in units of seconds, the preemption grace time to be extended to a job which has been selected for preemption. The default value is zero, no preemption grace time is allowed on this partition or qos. (Meaningful only for <i>PreemptMode=CANCEL</i> and <i>PreemptMode=REQUEUE</i>)</dd>
</dl>
<dl> 
<dt><b>Hidden</b>={yes|no}</dt> 
<dd>Specify if the partition and its jobs should be hidden from view. Hidden partitions will by default not be reported by Slurm APIs or commands. Possible values are &quot;YES&quot; and &quot;NO&quot;.</dd>
</dl>
<dl> 
<dt><b>JobDefaults</b>=&lt;<i>specs</i>&gt;</dt> 
<dd>Specify job default values using a comma-delimited list of &quot;key=value&quot; pairs. Supported keys include</dd>
</dl> <dl> 
<dt><b>DefCpuPerGPU</b></dt> 
<dd>Default number of CPUs per allocated GPU.</dd>
</dl>
<dl> 
<dt><b>DefMemPerGPU</b></dt> 
<dd>Default memory limit (in mebibytes) per allocated GPU.</dd>
</dl>
<dl> 
<dt><b>LLN</b>={yes|no}</dt> 
<dd>Schedule jobs on the least loaded nodes (based on the number of idle CPUs).</dd>
</dl>
<dl> 
<dt><b>MaxCPUsPerNode</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Set the maximum number of CPUs that can be allocated per node to all jobs in this partition.</dd>
</dl>
<dl> 
<dt><b>MaxCPUsPerSocket</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Set the maximum number of CPUs that can be allocated per socket to all jobs in this partition.</dd>
</dl>
<dl> 
<dt><b>MaxMemPerCPU</b>=&lt;<i>MB</i>&gt;</dt> 
<dd>Set the maximum memory to be allocated per CPU for jobs in this partition. The memory size is specified in mebibytes.</dd>
</dl>
<dl> 
<dt><b>MaxMemPerNode</b>=&lt;<i>MB</i>&gt;</dt> 
<dd>Set the maximum memory to be allocated per node for jobs in this partition. The memory size is specified in mebibytes.</dd>
</dl>
<dl> 
<dt><b>MaxNodes</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Set the maximum number of nodes which will be allocated to any single job in the partition. Specify a number, &quot;INFINITE&quot; or &quot;UNLIMITED&quot;. Changing the <i>MaxNodes</i> of a partition has no effect upon jobs that have already begun execution.</dd>
</dl>
<dl> 
<dt><b>MaxTime</b>=&lt;<i>time</i>&gt;</dt> 
<dd>The maximum run time for jobs. Output format is [days-]hours:minutes:seconds or &quot;UNLIMITED&quot;. Input format (for <b>update</b> command) is minutes, minutes:seconds, hours:minutes:seconds, days-hours, days-hours:minutes or days-hours:minutes:seconds. Time resolution is one minute and second values are rounded up to the next minute. Changing the <i>MaxTime</i> of a partition has no effect upon jobs that have already begun execution.</dd>
</dl>
<dl> 
<dt><b>MinNodes</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Set the minimum number of nodes which will be allocated to any single job in the partition. Changing the <i>MinNodes</i> of a partition has no effect upon jobs that have already begun execution. Increasing this value may prevent pending jobs from starting, even if they were submitted without -N/--nodes specification. If you do get in that situation, updating the <i>MinNodes</i> value of a pending job using the scontrol command will allow that job to be scheduled.</dd>
</dl>
<dl> 
<dt><b>Nodes</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Identify the node(s) to be associated with this partition. Multiple node names may be specified using simple node range expressions (e.g. &quot;lx[10-20]&quot;). A specification of &quot;ALL&quot; will associate all nodes. You can add or remove nodes by adding a '+' or '-' sign before the '=' sign. It also works to do nodes=+lx0,-lx[2-4] if you want to remove lx[2-4] and add lx0 at the same time. Note that jobs may only be associated with one partition at any time. Specify a blank data value to remove all nodes from a partition: &quot;Nodes=&quot;. Changing the <i>Nodes</i> in a partition has no effect upon jobs that have already begun execution.</dd>
</dl>
<dl> 
<dt><b>OverSubscribe</b>={yes|no|force}[:&lt;<i>job_count</i>&gt;]</dt> 
<dd>Specify if compute resources (i.e. individual CPUs) in this partition can be shared by multiple jobs. Possible values are &quot;YES&quot;, &quot;NO&quot;, and &quot;FORCE&quot;. An optional job count specifies how many jobs can be allocated to use each resource. Whole-node-exclusive partitions can be configured with <b>Exclusive</b>=node (see above).</dd>
</dl>
<dl> 
<dt><b>OverTimeLimit</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Number of minutes by which a job can exceed its time limit before being canceled. The configured job time limit is treated as a <i>soft</i> limit. Adding <b>OverTimeLimit</b> to the <i>soft</i> limit provides a <i>hard</i> limit, at which point the job is canceled. This is particularly useful for backfill scheduling, which bases upon each job's soft time limit. A partition-specific <i>OverTimeLimit</i> will override any global <i>OverTimeLimit</i> value. If not specified, the global <i>OverTimeLimit</i> value will take precedence. May not exceed 65533 minutes. An input value of &quot;UNLIMITED&quot; will clear any previously configured partition-specific <i>OverTimeLimit</i> value.</dd>
</dl>
<dl> 
<dt><b>PowerDownOnIdle</b></dt> 
<dd>If set to &quot;YES&quot;, then nodes allocated from this partition will immediately be requested to power down upon becoming IDLE. A power down request prevents further scheduling to the node until it has been put into power save mode by <b>SuspendProgram</b>. <p>Also see <b>SuspendTime</b>.</p> </dd>
</dl>
<dl> 
<dt><b>PreemptMode</b>=&lt;<i>mode</i>&gt;</dt> 
<dd>Reset the mechanism used to preempt jobs in this partition if <i>PreemptType</i> is configured to <i>preempt/partition_prio</i>. The default preemption mechanism is specified by the cluster-wide <i>PreemptMode</i> configuration parameter. Possible values are &quot;OFF&quot;, &quot;CANCEL&quot;, &quot;REQUEUE&quot; and &quot;SUSPEND&quot;.</dd>
</dl>
<dl> 
<dt><b>PriorityJobFactor</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Partition factor used by priority/multifactor plugin in calculating job priority. The value may not exceed 65533. Also see PriorityTier.</dd>
</dl>
<dl> 
<dt><b>PriorityTier</b>=&lt;<i>count</i>&gt;</dt> 
<dd>Jobs submitted to a partition with a higher priority tier value will be dispatched before pending jobs in partition with lower priority tier value and, if possible, they will preempt running jobs from partitions with lower priority tier values. Note that a partition's priority tier takes precedence over a job's priority. The value may not exceed 65533. Also see PriorityJobFactor.</dd>
</dl>
<dl> 
<dt><b>QOS</b>=&lt;<i>QOSname</i>|<i>blank to remove</i>&gt;</dt> 
<dd>Set the partition QOS with a QOS name or to remove the Partition QOS leave the option blank.</dd>
</dl>
<dl> 
<dt><b>ReqResv</b>={yes|no}</dt> 
<dd>Specify if only allocation requests designating a reservation will be satisfied. This is used to restrict partition usage to be allowed only within a reservation. Possible values are &quot;YES&quot; and &quot;NO&quot;.</dd>
</dl>
<dl> 
<dt><b>RootOnly</b>={yes|no}</dt> 
<dd>Specify if only allocation requests initiated by user root will be satisfied. This can be used to restrict control of the partition to some meta-scheduler. Possible values are &quot;YES&quot; and &quot;NO&quot;.</dd>
</dl>
<dl> 
<dt><b>State</b>={up|down|drain|inactive}</dt> 
<dd>Specify if jobs can be allocated nodes or queued in this partition. Possible values are &quot;UP&quot;, &quot;DOWN&quot;, &quot;DRAIN&quot; and &quot;INACTIVE&quot;.</dd>
</dl> <dl> 
<dt><b>UP</b></dt> 
<dd>Designates that new jobs may queued on the partition, and that jobs may be allocated nodes and run from the partition.</dd>
</dl>
<dl> 
<dt><b>DOWN</b></dt> 
<dd>Designates that new jobs may be queued on the partition, but queued jobs may not be allocated nodes and run from the partition. Jobs already running on the partition continue to run. The jobs must be explicitly canceled to force their termination.</dd>
</dl>
<dl> 
<dt><b>DRAIN</b></dt> 
<dd>Designates that no new jobs may be queued on the partition (job submission requests will be denied with an error message), but jobs already queued on the partition may be allocated nodes and run. See also the &quot;Alternate&quot; partition specification.</dd>
</dl>
<dl> 
<dt><b>INACTIVE</b></dt> 
<dd>Designates that no new jobs may be queued on the partition, and jobs already queued may not be allocated nodes and run. See also the &quot;Alternate&quot; partition specification.</dd>
</dl>
<dl> 
<dt><b>Topology</b>=&lt;<i>topology name</i>&gt;</dt> 
<dd>Name of the topology, defined in <i>topology.yaml</i>, used by jobs in this partition.</dd>
</dl>
<dl> 
<dt><b>TRESBillingWeights</b>=&lt;<i>TRES Billing Weights</i>&gt;</dt> 
<dd>TRESBillingWeights is used to define the billing weights of each TRES type that will be used in calculating the usage of a job. The calculated usage is used when calculating fairshare and when enforcing the TRES billing limit on jobs. Updates affect new jobs and not existing jobs. See the slurm.conf man page for more information.</dd>
</dl> <h2>RESERVATIONS - SPECIFICATIONS FOR CREATE AND UPDATE COMMANDS</h2>
<p>A new reservation must specify at least one access control field: <b>Users</b>, <b>Groups</b>, <b>Accounts</b>, <b>QOS</b>, and <b>AllowedPartitions</b>. However, Users and Groups are mutually exclusive. If multiple access control fields are specified, a job must be approved by all of them to use the reservation.</p>

<dl> 
<dt><b>ReservationName</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Identify the name of the reservation to be created or updated. This parameter is required for update. If omitted when creating a reservation, a name will be created automatically (e.g., &quot;scontrol create reservation ...&quot;).</dd>
</dl>
<dl> 
<dt><b>Accounts</b>=&lt;<i>account list</i>&gt;</dt> 
<dd>List of accounts permitted to use the reserved nodes, for example &quot;Accounts=physcode1,physcode2&quot;. A user in any of the specified accounts or subaccounts may use the reserved nodes. Refer to the start of this section for general details about access control fields. Accounts can also be denied access to reservations by preceding all of the account names with '-'. Alternately precede the equal sign with '-'. For example, &quot;Accounts=-physcode1,-physcode2&quot; or &quot;Accounts-=physcode1,physcode2&quot; will permit any account except physcode1 and physcode2 to use the reservation. You can add or remove individual accounts from an existing reservation by using the update command and adding a '+' or '-' sign before the '=' sign. If accounts are denied access to a reservation (account name preceded by a '-'), then all other accounts are implicitly allowed to use the reservation and it is not possible to also explicitly specify allowed accounts. Root and the SlurmUser are given access to all reservations, regardless of the accounts set here.</dd>
</dl>
<dl> 
<dt><b>AllowedPartitions</b>=&lt;<i>partition list</i>&gt;</dt> 
<dd>List of Partitions permitted to use the reserved resources, for example &quot;Partition=debug,low&quot;. A user using any of the specified Partition may use the reserved resources. Refer to the start of this section for general details about access control fields. Partition can also be denied access to reservations by preceding all of the partition names with '-'. Alternately precede the equal sign with '-'. For example, &quot;AllowedPartitions=-debug,-low&quot; or &quot;AllowedPartitions-=debug,low&quot; will permit any partition except debug and low to use the reservation. You can add or remove individual partitions from an existing reservation by using the update command and adding a '+' or '-' sign before the '=' sign. If any partitions are denied access to a reservation (partition name preceded by a '-'), then all other partitions are implicitly allowed to use the reservation and it is not possible to also explicitly specify allowed partitions. Root and the SlurmUser are given access to all reservations, regardless of the partition(s) set here.</dd>
</dl>
<dl> 
<dt><b>BurstBuffer</b>=&lt;<i>buffer_spec</i>&gt;[,&lt;<i>buffer_spec</i>&gt;,...]</dt> 
<dd>Specification of burst buffer resources which are to be reserved. &quot;buffer_spec&quot; consists of four elements: [plugin:][type:]#[units] &quot;plugin&quot; is the burst buffer plugin name, currently either &quot;datawarp&quot; or &quot;generic&quot;. If no plugin is specified, the reservation applies to all configured burst buffer plugins. &quot;type&quot; specifies a Cray generic burst buffer resource, for example &quot;nodes&quot;. if &quot;type&quot; is not specified, the number is a measure of storage space. The &quot;units&quot; may be &quot;N&quot; (nodes), &quot;K|KiB&quot;, &quot;M|MiB&quot;, &quot;G|GiB&quot;, &quot;T|TiB&quot;, &quot;P|PiB&quot; (for powers of 1024) and &quot;KB&quot;, &quot;MB&quot;, &quot;GB&quot;, &quot;TB&quot;, &quot;PB&quot; (for powers of 1000). The default units are bytes for reservations of storage space. For example &quot;BurstBuffer=datawarp:2TB&quot; (reserve 2TB of storage plus 3 nodes from the Cray plugin) or &quot;BurstBuffer=100GB&quot; (reserve 100 GB of storage from all configured burst buffer plugins). Jobs using this reservation are not restricted to these burst buffer resources, but may use these reserved resources plus any which are generally available. <b>NOTE</b>: Usually Slurm interprets KB, MB, GB, TB, PB units as powers of 1024, but for Burst Buffers size specifications Slurm supports both IEC/SI formats. This is because the CRAY API for managing DataWarps supports both formats.</dd>
</dl>
<dl> 
<dt><b>CoreCnt</b>=&lt;<i>num</i>&gt;</dt> 
<dd>This option is only supported when <i>select/cons_tres</i> is used. Identify number of cores to be reserved. If NodeCnt or Nodelist is used this is the total number of cores to reserve where cores per node is CoreCnt/NodeCnt.</dd>
</dl>
<dl> 
<dt><b>Duration</b>=&lt;<i>time</i>&gt;</dt> 
<dd>The length of a reservation. A new reservation must specify an end time or a duration. Valid formats are minutes, minutes:seconds, hours:minutes:seconds, days-hours, days-hours:minutes, days-hours:minutes:seconds, or UNLIMITED. Time resolution is one minute and second values are rounded up to the next minute. Output format is always [days-]hours:minutes:seconds.</dd>
</dl>
<dl> 
<dt><b>EndTime</b>=&lt;<i>time_spec</i>&gt;</dt> 
<dd>The end time for the reservation. A new reservation must specify an end time or a duration. Valid formats are the same as for StartTime.</dd>
</dl>
<dl> 
<dt><b>Flags</b>=&lt;<i>flags</i>&gt;</dt> 
<dd>Flags associated with the reservation. You can add or remove individual flags from an existing reservation by adding a '+' or '-' sign before the '=' sign. For example: Flags-=DAILY (<b>NOTE</b>: This shortcut is not supported for all flags). Currently supported flags include:</dd>
</dl> <dl> 
<dt><b>ANY_NODES</b></dt> 
<dd>This is a reservation for burst buffers and/or licenses only and not compute nodes. If this flag is set, a job using this reservation may use the associated burst buffers and/or licenses plus any compute nodes. If this flag is not set, a job using this reservation may use only the nodes and licenses associated with the reservation.</dd>
</dl>
<dl> 
<dt><b>DAILY</b></dt> 
<dd>Repeat the reservation at the same time every day.</dd>
</dl>
<dl> 
<dt><b>FLEX</b></dt> 
<dd>Permit jobs requesting the reservation to begin prior to the reservation's start time, end after the reservation's end time, and use any resources inside and/or outside of the reservation regardless of any constraints possibly set in the reservation. A typical use case is to prevent jobs not explicitly requesting the reservation from using those reserved resources rather than forcing jobs requesting the reservation to use those resources in the time frame reserved. Another use case could be to always have a particular number of nodes with a specific feature reserved for a specific account so users in this account may use this nodes plus possibly other nodes without this feature.</dd>
</dl>
<dl> 
<dt><b>FORCE_START</b></dt> 
<dd>Allow reoccurring reservations to have a start time in the past, so reoccurring reservations will not be required to be made a day in advance. This flag must be used with a reoccurring reservation flag.</dd>
</dl>
<dl> 
<dt><b>HOURLY</b></dt> 
<dd>Repeat the reservation at the same time every hour.</dd>
</dl>
<dl> 
<dt><b>IGNORE_JOBS</b></dt> 
<dd>Ignore currently running jobs when creating the reservation. This can be especially useful when reserving all nodes in the system for maintenance.</dd>
</dl>
<dl> 
<dt><b>LICENSE_ONLY</b></dt> 
<dd>See <i>ANY_NODES</i>.</dd>
</dl>
<dl> 
<dt><b>MAGNETIC</b></dt> 
<dd>This flag allows jobs to be considered for this reservation even if they didn't request it.</dd>
</dl>
<dl> 
<dt><b>MAINT</b></dt> 
<dd>Maintenance mode, receives special accounting treatment. This reservation is permitted to use resources that are already in another reservation. The MAINT flag behaves similar to STATIC_ALLOC (see below) in that it will not replace nodes once they are set.</dd>
</dl>
<dl> 
<dt><b>NO_HOLD_JOBS_AFTER</b></dt> 
<dd>By default, when a reservation ends the reservation request will be removed from any pending jobs submitted to the reservation and will be put into a held state. Use this flag to let jobs run outside of the reservation after the reservation is gone. Flag removal with '-=' is not supported.</dd>
</dl>
<dl> 
<dt><b>OVERLAP</b></dt> 
<dd>This reservation can be allocated resources that are already in another reservation. Flag removal with '-=' is not supported.</dd>
</dl>
<dl> 
<dt><b>PART_NODES</b></dt> 
<dd>This flag can be used to reserve all nodes within the specified partition. PartitionName and Nodes=ALL must be specified with this flag.</dd>
</dl>
<dl> 
<dt><b>PURGE_COMP</b>[=&lt;<i>timespec</i>&gt;]</dt> 
<dd>Purge the reservation if it is ever idle for timespec (no jobs associated with it). If timespec isn't given then 5 minutes is the default. Valid timespec formats are minutes, minutes:seconds, hours:minutes:seconds, days-hours, days-hours:minutes, days-hours:minutes:seconds. Time resolution is one minute and second values are rounded up to the next minute. Output format is always [days-]hours:minutes:seconds.</dd>
</dl>
<dl> 
<dt><b>REPLACE</b></dt> 
<dd>Nodes which are DOWN, DRAINED, or allocated to jobs are automatically replenished using idle resources. This option can be used to maintain a constant number of idle resources available for pending jobs (subject to availability of idle resources). This should be used with the <i>NodeCnt</i> reservation option; do not identify specific nodes to be included in the reservation. Flag removal with '-=' is not supported. <p><b>NOTE</b>: Removing a node from the cluster while in a reservation with the <i>REPLACE</i> flag will not cause it to be replaced.</p> </dd>
</dl>
<dl> 
<dt><b>REPLACE_DOWN</b></dt> 
<dd>Nodes which are DOWN or DRAINED are automatically replenished using idle resources. This is the default behavior. This option can be used to maintain a constant sized pool of resources available for pending jobs (subject to availability of idle resources). Nodes in use by another reservation will not be considered as possible replacement nodes. This should be used with the <i>NodeCnt</i> reservation option; do not identify specific nodes to be included in the reservation. Flag removal with '-=' is not supported. <p><b>NOTE</b>: Removing a node from the cluster while in a reservation with the <i>REPLACE_DOWN</i> flag will not cause it to be replaced.</p> </dd>
</dl>
<dl> 
<dt><b>SPEC_NODES</b></dt> 
<dd>Reservation is for specific nodes (output only).</dd>
</dl>
<dl> 
<dt><b>STATIC_ALLOC</b></dt> 
<dd>Make it so after the nodes are selected for a reservation they don't change. Without this option when nodes are selected for a reservation and one goes down the reservation will select a new node to fill the spot.</dd>
</dl>
<dl> 
<dt><b>TIME_FLOAT</b></dt> 
<dd>The reservation start time is relative to the current time and moves forward through time (e.g. a StartTime=now+10minutes will always be 10 minutes in the future). Repeating (e.g. DAILY) floating reservations are not supported. Flag cannot be added to or removed from an existing reservation.</dd>
</dl>
<dl> 
<dt><b>USER_DELETE</b></dt> 
<dd>Allow any user able to run in the reservation to delete it. <p><b>NOTE</b>: QOS and AllowedPartitions restrictions on the reservation do not apply to this option.</p> </dd>
</dl>
<dl> 
<dt><b>WEEKDAY</b></dt> 
<dd>Repeat the reservation at the same time on every weekday (Monday, Tuesday, Wednesday, Thursday and Friday).</dd>
</dl>
<dl> 
<dt><b>WEEKEND</b></dt> 
<dd>Repeat the reservation at the same time on every weekend day (Saturday and Sunday).</dd>
</dl>
<dl> 
<dt><b>WEEKLY</b></dt> 
<dd>Repeat the reservation at the same time every week.</dd>
</dl>
<dl> 
<dt><b>Features</b>=&lt;<i>features</i>&gt;</dt> 
<dd>Set the reservation's required node features. Multiple values may be &quot;&amp;&quot; separated if all features are required (AND operation) or separated by &quot;|&quot; if any of the specified features are required (OR operation). Parenthesis are also supported for features to be ANDed together with counts of nodes having the specified features. For example &quot;<b>Features=[(knl&amp;a2a&amp;flat)*4&amp;haswell*2]&quot;</b> indicates the advanced reservation should include 4 nodes with ALL of the features &quot;knl&quot;, &quot;a2a&quot;, and &quot;flat&quot; plus 2 nodes with the feature &quot;haswell&quot;. <p>Value may be cleared with blank data value, &quot;Features=&quot;.</p> </dd>
</dl>
<dl> 
<dt><b>Groups</b>=&lt;<i>group list</i>&gt;</dt> 
<dd>List of groups permitted to use the reserved nodes, for example &quot;Group=bio,chem&quot;. Refer to the start of this section for general details about access control fields. Unlike users, you cannot deny access to reservations based on group membership. Root and the SlurmUser are given access to all reservations, regardless of the groups set here. <p>You can add or remove individual groups from an existing reservation by using the update command and adding a '+' or '-' sign before the '=' sign. You can also unset the Groups field by updating the reservation with an empty string:</p> <pre>group=''</pre> <p>Prior to version 25.05, if a reservation used user- or group-based access controls and slurmctld ever failed to validate the user(s) or group(s), it would delete the reservation. Reservations are now resilient to temporary validation outages.</p> </dd>
</dl>
<dl> 
<dt><b>Licenses</b>=&lt;<i>license</i>&gt;</dt> 
<dd>Specification of licenses (or other resources available on all nodes of the cluster) which are to be reserved. License names can be followed by a colon and count (the default count is one). Multiple license names should be comma separated (e.g. &quot;Licenses=foo:4,bar&quot;). A new reservation must specify one or more resource to be included: NodeCnt, Nodes and/or Licenses. If a reservation includes Licenses, but no NodeCnt or Nodes, then the option <i>Flags=LICENSE_ONLY</i> must also be specified. Jobs using this reservation are not restricted to these licenses, but may use these reserved licenses plus any which are generally available.</dd>
</dl>
<dl> 
<dt><b>MaxStartDelay</b>[=&lt;<i>timespec</i>&gt;]</dt> 
<dd>Change MaxStartDelay value which specifies the maximum time an eligible job not requesting this reservation can delay a job requesting it. Default is none. Valid formats are minutes, minutes:seconds, hours:minutes:seconds, days-hours, days-hours:minutes, days-hours:minutes:seconds. Time resolution is one minute and second values are rounded up to the next minute. Output format is always [days-]hours:minutes:seconds.</dd>
</dl>
<dl> 
<dt><b>NodeCnt</b>=&lt;<i>num</i>&gt;</dt> 
<dd>Identify number of nodes to be reserved. The number can include a suffix of &quot;k&quot; or &quot;K&quot;, in which case the number specified is multiplied by 1024. A new reservation must specify one or more resource to be included: NodeCnt, Nodes and/or Licenses.</dd>
</dl>
<dl> 
<dt><b>Nodes</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Identify the node(s) to be reserved. Multiple node names may be specified using simple node range expressions (e.g. &quot;Nodes=lx[10-20]&quot;). When using <b>Nodes</b> to specify more or fewer nodes, <b>NodeCnt</b> will be updated to honor the new number of nodes. However, when setting an empty list (&quot;Nodes=&quot;), the nodelist will be filled with random nodes to fulfill the previous nodecnt and the <i>SPEC_NODES</i> flag will be removed. A new reservation must specify one or more resource to be included: NodeCnt, Nodes and/or Licenses. A specification of &quot;ALL&quot; will reserve all nodes. Set <i>Flags=PART_NODES</i> and <i>PartitionName=</i> in order for changes in the nodes associated with a partition to also be reflected in the nodes associated with a reservation. You can add or remove nodes from an existing reservation by adding a '+' or '-' sign before the '=' sign. It also works to do nodes=+lx0,-lx[2-4] if you want to remove lx[2-4] and add lx0 at the same time. <p><b>NOTE</b>: When updating a reservation, if Nodes and Nodecnt are set simultaneously, nodecnt will always be honored. The reservation will get a subset of nodes if nodes &gt; nodecnt, or it will add extra nodes to the list when nodes &lt; nodecnt.</p> </dd>
</dl>
<dl> 
<dt><b>PartitionName</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Partition used to reserve nodes from. This will attempt to allocate all nodes in the specified partition unless you request fewer resources than are available with <i>CoreCnt</i>, <i>NodeCnt</i> or <i>TRES</i>. If no partition is specified at submit time, this partition will override the job's default partition. Jobs explicitly requesting a different partition will still be allowed to use this reservation as long as there are enough overlapping nodes between both partitions to allocate the job. You cannot clear the reservation partition. <b>NOTE</b>: If <i>AllowedPartitions</i> is used and <i>PartitionName</i> is not given, the first partition in <i>AllowedPartitions</i> is what is used as <i>PartitionName</i>.</dd>
</dl>
<dl> 
<dt><b>QOS</b>=&lt;<i>qos list</i>&gt;</dt> 
<dd>List of QOS permitted to use the reserved resources, for example &quot;QOS=normal,standby&quot;. A user using any of the specified QOS may use the reserved resources. Refer to the start of this section for general details about access control fields. QOS can also be denied access to reservations by preceding all of the QOS names with '-'. Alternately precede the equal sign with '-'. For example, &quot;QOS=-normal,-standby&quot; or &quot;QOS-=normal,standby&quot; will permit any QOS except normal and standby to use the reservation. You can add or remove individual QOS from an existing reservation by using the update command and adding a '+' or '-' sign before the '=' sign. If QOS are denied access to a reservation (QOS name preceded by a '-'), then all other QOS are implicitly allowed to use the reservation and it is not possible to also explicitly specify allowed QOS. Root and the SlurmUser are given access to all reservations, regardless of the QOS set here.</dd>
</dl>
<dl> 
<dt><b>Skip</b></dt> 
<dd>Used on a reoccurring reservation, skip to the next reservation iteration. Requires the same permissions as deleting a reservation. <b>NOTE</b>: Only available for update.</dd>
</dl>
<dl> 
<dt><b>StartTime</b>=&lt;<i>time_spec</i>&gt;</dt> 
<dd>The start time for the reservation. A new reservation must specify a start time. It accepts times of the form <i>HH:MM:SS</i> for a specific time of day (seconds are optional). (If that time is already past, the next day is assumed.) You may also specify <i>midnight</i>, <i>noon</i>, <i>elevenses</i> (11 AM), <i>fika</i> (3 PM) or <i>teatime</i> (4 PM) and you can have a time-of-day suffixed with <i>AM</i> or <i>PM</i> for running in the morning or the evening. You can also say what day the reservation will start, by specifying a date of the form <i>MMDDYY</i> or <i>MM/DD/YY</i> or <i>MM.DD.YY</i>, or a date and time as <i>YYYY-MM-DD[THH:MM[:SS]]</i>. You can also give times like <i>now + count time-units</i>, where the time-units can be <i>seconds</i> (default), <i>minutes</i>, <i>hours</i>, <i>days</i>, or <i>weeks</i>. The keywords <i>today</i> and <i>tomorrow</i> may also be used. You cannot update the <i>StartTime</i> of a reservation in <i>ACTIVE</i> state.</dd>
</dl>
<dl> 
<dt><b>TRES</b>=&lt;<i>tres_spec</i>&gt;</dt> 
<dd>Comma-separated list of TRES required for the reservation. Current supported TRES types with reservations are: CPU, GRES, Node, License and BB. CPU and Node follow the same format as CoreCnt and NodeCnt parameters respectively. License names can be followed by an equal '=' and a count: <p>License/&lt;name1&gt;=&lt;count1&gt;[,License/&lt;name2&gt;=&lt;count2&gt;,...]</p> <p>BurstBuffer can be specified in a similar way as BurstBuffer parameter. The only difference is that colon symbol ':' should be replaced by an equal '=' in order to follow the TRES format.</p> <p>Some examples of TRES valid specifications:</p> <p>TRES=cpu=5,bb/cray=4,license/iop1=1,license/iop2=3</p> <p>TRES=node=5k,license/iop1=2</p> <p>TRES=gres/gpu:a100=2</p> <p>Please note that CPU, Node, License and BB can override CoreCnt, NodeCnt, Licenses and BurstBuffer parameters respectively. Also CPU represents CoreCnt, in a reservation and will be adjusted if you have threads per core on your nodes.</p> <p>Note that a reservation that contains nodes or cores is associated with one partition, and can't span resources over multiple partitions. The only exception from this is when the reservation is created with explicitly requested nodes.</p> <p>Note that if GRES is requested those GRES must be TRES listed in AccountingStorageTRES to be valid.</p> <p><b>NOTE</b>: Reservations will automatically attempt to enforce binding on GRES. Multiple GRES cannot be reserved across multiple sockets.</p> </dd>
</dl>
<dl> 
<dt><b>TRESPerNode</b>=&lt;<i>tres_spec</i>&gt;</dt> 
<dd>Comma-separated list of TRES required per node for the reservation. See <b>TRES</b> above for supported types. <p>TRESPerNode=gres/gpu:a100=2</p> <p>Above will allocate 2 gpu:a100 per node as specified in nodecnt.</p> </dd>
</dl>
<dl> 
<dt><b>Users</b>=&lt;<i>user list</i>&gt;</dt> 
<dd>List of users permitted to use the reserved nodes, for example &quot;User=jones1,smith2&quot;. Users can also be denied access to a reservation, indicated by having a '-' sign before their name, e.g. &quot;User=-jones1,-smith2&quot;. Refer to the start of this section for general details about access control fields. <p>Root and the SlurmUser are given access to all reservations, regardless of the users set here.</p> <p>Each user in the system may be in one of three states in a reservation: <br/> - Explicitly allowed <br/> - Unspecified <br/> - Explicitly denied</p> <p>If any users are explicitly allowed to use a reservation, all other users are implicitly denied access. If any users are explicitly denied access to a reservation, all other users are implicitly allowed access to the reservation.</p> <p>When updating existing reservations, you may use the '+=' and '-=' operators to move users up (+) or down (-) on the list of states. However, you cannot have a mix of explicitly allowed and explicitly denied users on the same reservation, and an update command that would result in that state will result in an error. The '+' or '-' sign can also be placed directly before the username. For example, the following are equivalent:</p> <pre>User-=jones1,smith2</pre> <pre>User=-jones1,-smith2</pre> <p>In these examples, if the users were explicitly allowed before, this assignment would remove their names from the allowed list and place them in the unspecified state. If the command was repeated again the users would be explicitly denied from the reservation.</p> <p>You can also unset the Users field (reverting all to a neutral/unspecified state) by updating the reservation with an empty string:</p> <pre>user=''</pre> <p>Prior to version 25.05, if a reservation used user- or group-based access controls and slurmctld ever failed to validate the user(s) or group(s), it would delete the reservation. Reservations are now resilient to temporary validation outages.</p>  </dd>
</dl> <h2>PERFORMANCE</h2>
<p>Executing <b>scontrol</b> sends a remote procedure call to <b>slurmctld</b>. If enough calls from <b>scontrol</b> or other Slurm client commands that send remote procedure calls to the <b>slurmctld</b> daemon come in at once, it can result in a degradation of performance of the <b>slurmctld</b> daemon, possibly resulting in a denial of service.</p>
<p>Do not run <b>scontrol</b> or other Slurm client commands that send remote procedure calls to <b>slurmctld</b> from loops in shell scripts or other programs. Ensure that programs limit calls to <b>scontrol</b> to the minimum necessary for the information you are trying to gather.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>Some <b>scontrol</b> options may be set via environment variables. These environment variables, along with their corresponding options, are listed below. (Note: Command line options will always override these settings.)</p>

<dl> 
<dt><b>SCONTROL_ALL</b></dt> 
<dd><b>-a, --all</b></dd>
</dl>
<dl> 
<dt><b>SCONTROL_FEDERATION</b></dt> 
<dd><b>--federation</b></dd>
</dl>
<dl> 
<dt><b>SCONTROL_FUTURE</b></dt> 
<dd><b>-F, --future</b></dd>
</dl>
<dl> 
<dt><b>SCONTROL_LOCAL</b></dt> 
<dd><b>--local</b></dd>
</dl>
<dl> 
<dt><b>SCONTROL_SIBLING</b></dt> 
<dd><b>--sibling</b></dd>
</dl>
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
<dt><b>SLURM_CONF_OUT</b></dt> 
<dd>When running 'write config', the location of the Slurm configuration file to be written.</dd>
</dl>
<dl> 
<dt><b>SLURM_DEBUG_FLAGS</b></dt> 
<dd>Specify debug flags for scontrol to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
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
<dt><b>SLURM_TOPO_LEN</b></dt> 
<dd>Specify the maximum size of the line when printing Topology. If not set, the default value is unlimited.</dd>
</dl>
<dl> 
<dt><b>SLURM_YAML</b></dt> 
<dd>Control YAML serialization:</dd>
</dl> <dl> 
<dt><b>compact</b> Output YAML as compact as possible.</dt> 

</dl>
<dl> 
<dt><b>pretty</b> Output YAML in pretty format to make it more readable.</dt> 

</dl> <h2>AUTHORIZATION</h2>
<p>Slurm generally classifies users into three authorization levels: <br/> - <b>Administrators</b> include root, SlurmUser, and any users with &quot;AdminLevel=Administrator&quot; <br/> - <b>Privileged Users</b> include all Administrators and any users with &quot;AdminLevel=Operator&quot; <br/> - <b>Effective Owners</b> of a job or step include the direct owner and all Coordinators of the corresponding account.</p>
<p>Note that configuring AdminLevels or Coordinators requires the use of SlurmDBD. The authorization levels required to execute various commands are defined in the following table.</p>
<p><b>scontrol update job: </b> Privileged or Effective Owner <br/> <b>scontrol requeue: </b> Privileged or Effective Owner <br/> <b>scontrol update step: </b> Privileged or Effective Owner <br/> <b>scontrol suspend: </b> Privileged or Coordinator <br/> <b>scontrol resume: </b> Privileged or Coordinator <br/> <b>scontrol notify: </b> Root, SlurmUser, or direct owner <br/> <b>scontrol write batch_script:</b> Privileged or direct owner</p>
<p><b>scontrol create node: </b> Admin <br/> <b>scontrol update node: </b> Admin <br/> <b>scontrol delete node: </b> Admin</p>
<p><b>scontrol create partition: </b> Admin <br/> <b>scontrol update partition: </b> Admin <br/> <b>scontrol delete partition: </b> Admin</p>
<p><b>scontrol create reservation:</b> Privileged <br/> <b>scontrol update reservation:</b> Privileged <br/> <b>scontrol delete reservation:</b> Privileged</p>
<p><b>scontrol reconfig: </b> Admin <br/> <b>scontrol shutdown: </b> Admin <br/> <b>scontrol takeover: </b> Admin</p>
<p>The <b>scontrol show</b> commands are available to all users by default. If any PrivateData restrictions are defined in the slurm.conf file, the listed authorization levels will be required to access the corresponding data.</p>
<p><b>scontrol show job(s): </b> Privileged or Effective Owner <br/> <b>scontrol show step(s): </b> Privileged or Effective Owner</p>
<p><b>scontrol show node: </b> Privileged <br/> <b>scontrol show host*: </b> Privileged</p>
<p><b>scontrol show partition: </b> Privileged <br/> <b>scontrol show reservation: </b> Privileged or Access</p>
<p><b>scontrol show assoc_mgr: </b> See assoc_mgr description for details</p>
 <h2>EXAMPLES</h2>
<pre>$ scontrol
scontrol: show part debug
PartitionName=debug
   AllowGroups=ALL AllowAccounts=ALL AllowQos=ALL
   AllocNodes=ALL Default=YES QoS=N/A
   DefaultTime=NONE DisableRootJobs=NO Exclusive=NO GraceTime=0 Hidden=NO
   MaxNodes=UNLIMITED MaxTime=UNLIMITED MinNodes=0 LLN=NO MaxCPUsPerNode=UNLIMITED MaxCPUsPerSocket=UNLIMITED
   NodeSets=ALL
   Nodes=snowflake[0-48]
   PriorityJobFactor=100 PriorityTier=100 RootOnly=NO ReqResv=NO OverSubscribe=NO
   OverTimeLimit=NONE PreemptMode=REQUEUE
   State=UP TotalCPUs=588 TotalNodes=49 SelectTypeParameters=NONE
   JobDefaults=(null)
   DefMemPerNode=UNLIMITED MaxMemPerNode=UNLIMITED
   TRES=cpu=588,mem=1204224M,node=49,billing=49
scontrol: update PartitionName=debug MaxTime=60:00 MaxNodes=4
scontrol: show job 71701
JobId=71701 Name=hostname
   UserId=da(1000) GroupId=da(1000)
   Priority=66264 Account=none QOS=normal WCKey=*123
   JobState=COMPLETED Reason=None Dependency=(null)
   TimeLimit=UNLIMITED Requeue=1 Restarts=0 BatchFlag=0 ExitCode=0:0
   SubmitTime=2010-01-05T10:58:40 EligibleTime=2010-01-05T10:58:40
   StartTime=2010-01-05T10:58:40 EndTime=2010-01-05T10:58:40
   SuspendTime=None SecsPreSuspend=0
   Partition=debug AllocNode:Sid=snowflake:4702
   ReqNodeList=(null) ExcNodeList=(null)
   NodeList=snowflake0
   NumNodes=1 NumCPUs=10 CPUs/Task=2 ReqS:C:T=1:1:1
   MinCPUsNode=2 MinMemoryNode=0 MinTmpDiskNode=0
   Features=(null) Reservation=(null)
   OverSubscribe=OK Exclusive=NO Contiguous=0 Licenses=(null) Network=(null)
scontrol: update JobId=71701 TimeLimit=30:00 Priority=500
scontrol: show hostnames tux[1-3]
tux1
tux2
tux3
scontrol: create res StartTime=2009-04-01T08:00:00 Duration=5:00:00 Users=dbremer NodeCnt=10
Reservation created: dbremer_1
scontrol: update Reservation=dbremer_1 Flags=Maint NodeCnt=20
scontrol: delete Reservation=dbremer_1
scontrol: quit</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2002-2007 The Regents of the University of California. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2008-2010 Lawrence Livermore National Security. <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>FILES</h2>
<p>/etc/slurm.conf</p> <h2>SEE ALSO</h2>
<p><b>scancel</b>(1), <b>sinfo</b>(1), <b>squeue</b>(1), <b>slurm_create_partition</b> (3), <b>slurm_delete_partition</b> (3), <b>slurm_load_ctl_conf</b> (3), <b>slurm_load_jobs</b> (3), <b>slurm_load_node</b> (3), <b>slurm_load_partitions</b> (3), <b>slurm_reconfigure</b> (3), <b>slurm_requeue</b> (3), <b>slurm_resume</b> (3), <b>slurm_shutdown</b> (3), <b>slurm_suspend</b> (3), <b>slurm_takeover</b> (3), <b>slurm_update_job</b> (3), <b>slurm_update_node</b> (3), <b>slurm_update_partition</b> (3), <b>slurm.conf</b>(5), <b>slurmctld</b>(8)</p>
