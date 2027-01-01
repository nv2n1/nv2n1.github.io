---
title: "htcondor(1)"
name: "htcondor"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htcondor/"
description: "htcondor – HTCondor Manual"
---

<p>htcondor – HTCondor Manual</p>
<p>Manage HTCondor jobs, job sets, dags, event logs, and resources</p>
 <h2>SYNOPSIS</h2>
<p>htcondor [ -h | --help ] [ -v | -q ]</p><pre><code>htcondor job submit [--resource resource-type] [--runtime time-seconds] [--email email-address] submit_file
htcondor job status [--resource resource-type] [--skip-history] job_id
htcondor job out [--resource resource-type] [--skip-history] job_id
htcondor job error [--resource resource-type] [--skip-history] job_id
htcondor job log [--resource resource-type] [--skip-history] job_id
htcondor job resources [--resource resource-type] [--skip-history] job_id
htcondor jobset submit description-file
htcondor jobset list [--allusers]
htcondor jobset status job-set-name [--owner user-name] [--nobatch] [--skip-history]
htcondor jobset remove job-set-name [--owner user-name]
htcondor dag submit dag-file
htcondor dag status dagman-job-id
htcondor dag halt [-r/--reason message] dagman-job-id
htcondor dag resume dagman-job-id
htcondor dag histogram [-i/--instant | -c/--cumulative] dagman-job-id
htcondor dag throttle [--nodes N] [--idle N] [--pre N] [--hold N] [--post N] [--submissions N] dagman-job-id
htcondor dag resources [-history] dagman-job-id
htcondor eventlog read [-csv | -json] [--groupby attribute] eventlog [eventlog2 [eventlog3 ...]]
htcondor eventlog follow [-csv | -json] [--groupby attribute] eventlog
htcondor eventlog histogram [-i/--instant | -c/--cumulative] eventlog
htcondor annex create [description-options] annex-name queue@system
htcondor annex add [description-options] annex-name queue@system
htcondor annex status annex-name
htcondor annex shutdown annex-name
htcondor annex systems
htcondor annex login system-name
htcondor credential list
htcondor credential add password|kerberos|oauth2 credential-file [--service service] [--handle handle]
htcondor credential remove password|kerberos|oauth2 [--service service] [--handle handle]
htcondor credential listall
htcondor credential get oauth2 --service service [--handle handle]
htcondor server status
htcondor ap status [hostname ...]
htcondor ap claims [--name ap-name]
htcondor ep rehome [--schedd-pool pool] [--cancel] [--timeout seconds] [--reboot] ep-name schedd-name
htcondor ep status ep-name
htcondor cm status</code></pre><h2>DESCRIPTION</h2>
<p><i>htcondor</i> is a tool for managing HTCondor jobs, job sets, resources, event logs, DAGs, and annexes. It can replace <i>condor_submit</i>, <i>condor_submit_dag</i>, <i>condor_q</i>, <i>condor_status</i>, and <i>condor_userlog</i>, and adds new functionality and features. The user interface is more consistent than its predecessor tools.</p>
<p>The first argument of the <i>htcondor</i> command (ignoring any global options) is the <i>noun</i> representing an object in the HTCondor system to be operated on. The nouns include an individual <i>job</i>, <i>jobset</i>, <i>eventlog</i>, <i>dag</i>, or <i>annex</i>. Each noun is then followed by a noun-specific <i>verb</i> that describes the operation on that noun.</p>
<p>One of the following optional global option may appear before the noun:</p> <h2>GLOBAL OPTIONS</h2> <dl> 
<dt><b>htcondor -h</b>, <b>htcondor --help</b></dt> 
<dd>Display the help message. Can also be specified after any noun or verb to display the options available for each noun or verb.</dd> 
<dt><b>htcondor -q ...</b></dt> 
<dd>Reduce verbosity of log messages.</dd> 
<dt><b>htcondor -v ...</b></dt> 
<dd>Increase verbosity of log messages.</dd>
</dl>
<p>A noun-specific verb appears after each noun; the verbs are sorted by noun in the list, which includes with their individual option flags.</p> <h2>JOB VERBS</h2> <dl> 
<dt><b>htcondor job submit</b> <i>submit_file</i></dt> 
<dd>Takes as an argument a submit file in the <i>condor_submit</i> job submit description language, and places a new job in an Access Point <p><b>htcondor job submit options</b></p> </dd>
</dl> <dl> 
<dt><b>htcondor job submit --resource</b> <i>resource_type submit_file</i></dt> 
<dd>Resource type used to run this job. Currently supports <b>Slurm</b> and <b>EC2</b>. Assumes the necessary setup is complete and security tokens available.</dd> 
<dt><b>htcondor job submit --runtime</b> <i>runtime_in_seconds submit_file</i></dt> 
<dd>Amount of time in seconds to allocate resources. Used in conjunction with the <i>--resource</i> flag.</dd> 
<dt><b>htcondor job submit --email</b> <i>address submit_file</i></dt> 
<dd>Email address to receive notification messages. Used in conjunction with the <i>--resource</i> flag.</dd>
</dl>
<dl> 
<dt><b>htcondor job status</b></dt> 
<dd>Takes as an argument a job id in the form of clusterid.procid, and returns a human readable presentation of the status of that job. <p><b>job status option</b></p> </dd>
</dl> <p><b>htcondor job status --skip-history</b> <i>job.id</i></p>
<p>Passed to the <i>status</i> verb to skip checking history if job not found in the active job queue.</p><dl> 
<dt><b>htcondor job out</b></dt> 
<dd>Takes as an argument a job id in the form of clusterid.procid, and prints out the contents of that job's standard output file, assuming that it exists on the AP.</dd> 
<dt><b>htcondor job err</b></dt> 
<dd>Takes as an argument a job id in the form of clusterid.procid, and prints out the contents of that job's standard error file, assuming that it exists on the AP.</dd> 
<dt><b>htcondor job log</b></dt> 
<dd>Takes as an argument a job id in the form of clusterid.procid, and prints out the contents of that job's event log file. If the job shared an event log file with other jobs, the complete event log file will be printed, which may contain events for other jobs.</dd> 
<dt><b>htcondor job resources</b></dt> 
<dd>Takes as an argument a job id in the form of clusterid.procid, and returns a human readable presentation the machine resource used by this job.</dd>
</dl>
<h2>JOBSET VERBS</h2> <dl> 
<dt><b>htcondor jobset submit</b> <i>submit_file</i></dt> 
<dd>Takes as an argument a submit file in the <i>condor_submit</i> job submit description language, and places a new job set in an Access Point</dd> 
<dt><b>htcondor jobset list</b></dt> 
<dd>Succinctly lists all the jobsets in the queue which are owned by the current user.</dd>
</dl> <p><b>htcondor jobset list options</b></p> <dl> 
<dt><b>htcondor jobset list --allusers</b></dt> 
<dd>Shows jobs from all users, not just those owned by the current user.</dd>
</dl>
<dl> 
<dt><b>htcondor jobset status</b> <i>submit_file</i></dt> 
<dd>Takes as an argument a job set name, and shows detailed information about that job set. <p><b>htcondor jobset status options</b></p> </dd>
</dl> <dl> 
<dt><b>htcondor jobset status --nobatch</b></dt> 
<dd>Shows jobs in a more detailed view, one line per job</dd> 
<dt><b>htcondor jobset status --owner</b> <i>ownername</i></dt> 
<dd>Shows jobs from the specified job owner.</dd> 
<dt><b>htcondor jobset status --skiphistory</b></dt> 
<dd>Shows detailed information only about active jobs in the queue, and ignore historical jobs which have left the queue. This runs much faster.</dd>
</dl>
<dl> 
<dt><b>htcondor jobset remove</b> <i>job_name</i></dt> 
<dd>Takes as an argument a <i>job_name</i> in the queue, and removes it from the Access Point. <p><b>htcondor jobsets remove options</b></p> </dd>
</dl> <p><b>htcondor jobset remove --owner=owner_name</b> Removes all jobs owned by the given owner.</p><h2>EVENTLOG VERBS</h2> <dl> 
<dt><b>htcondor eventlog read</b> <i>logfile</i> <i>optional-other-logfile</i></dt> 
<dd>Takes one or more arguments, which are event log files to process. It may be the per-job or per-jobset eventlog, which was specified by the <i>log = some_file</i> in the submit description language. For a dag, it may also be the <i>nodes.log</i> file that all dags generate. Or, if the global event log is enabled by an administrator with the <i>EVENT_LOG</i> configuration knob, it may be the global event log, containing information about all jobs on the Access point. <p>Given this, <i>htcondor eventlog read</i> returns information about all the contained jobs, and their status. It runs much faster than <i>condor_history</i>, because these logs are more concise than the history files. Unlike <i>condor_history</i>, it will also show information about jobs that have not yet left the queue.</p> </dd> 
<dt><b>htcondor eventlog follow</b> <i>logfile</i></dt> 
<dd>Takes as an argument an event log to process, as above, but instead of processing that file to completion, it does the equivalent of <i>tail -f</i>, and runs until interruption, emitting information about jobs as it appears in the file. <p><b>Eventlog Options</b></p> </dd>
</dl> <dl> 
<dt><b>--csv</b></dt> 
<dd>By default, <i>htcondor eventlog read</i> emits a table of information in human readable format. With this option, the output is in a command separated value format, suitable for injestion by a spreadsheet or database.</dd> 
<dt><b>--json</b></dt> 
<dd>Emits output in the json format. Only one of <b>-csv</b> or <b>-json</b> should be given.</dd>
</dl>

<dl> 
<dt><b>--group-by attributeName</b></dt> 
<dd>With a job ad attribute name, instead of one line per job, emit one line summarizing all jobs that share the same value for the attribute name given. In the OSG, the GLIDEIN_SITE attribute is injected into all jobs, so one can quickly get a count of all jobs running, idle and exitted per site by using this option.</dd>
</dl>
<dl> 
<dt><b>htcondor eventlog histogram</b> <i>logfile</i></dt> 
<dd>Display a histogram of job states over time for all jobs present in the provided <i>logfile</i>.</dd>
</dl> <dl> 
<dt><b>-i/--instant</b></dt> 
<dd>Show state transitions per time bucket.</dd> 
<dt><b>-c/--cumulative</b></dt> 
<dd>Show cumulative job states over time. This is the default.</dd>
</dl>
<h2>ANNEX VERBS</h2>
<p>An <i>annex</i> is a named set of leased resources. If the AP's administrator has enabled this command, any submitter who can run jobs on one of the supported systems can use resources from that system to run jobs placed at that AP.</p> <pre><b>htcondor annex create</b> [<i>description-options</i>] <i>annex-name</i> <i>queue@system</i>
<b>htcondor annex add</b> [<i>description-options</i>] <i>annex-name</i> <i>queue@system</i></pre>
 <p>Create new annex with a given <i>annex-name</i> using resources from the specified <i>queue</i> at the specific <i>system</i>. The description options are the same for creating a new annex and for adding more resources to the same annex. You will be prompted to login to the system.</p><p><b>Description Options</b></p> <dl> 
<dt><b>--nodes</b> <i>nodes</i></dt> 
<dd>Number of nodes to request. Defaults to 1.</dd> 
<dt><b>--lifetime</b> <i>lifetime</i></dt> 
<dd>Annex lifetime (in seconds). Defaults to 3600. After this length of time, the annex terminates even if jobs are running.</dd> 
<dt><b>--cpus</b> <i>cpus</i></dt> 
<dd>Number of CPUs to request (shared queues only). Unset by default.</dd> 
<dt><b>--mem_mb</b> <i>memory</i></dt> 
<dd>Memory (in MB) to request (shared queues only). Unset by default.</dd> 
<dt><b>--gpus</b> <i>gpu-count</i></dt> 
<dd>Number of GPUs to request (GPU queues only). Unset by default.</dd> 
<dt><b>--gpu-type</b> <i>type</i></dt> 
<dd>Type of GPU to request (GPU queues only). Unset by default.</dd> 
<dt><b>--idle-time</b> <i>seconds</i></dt> 
<dd>The number of seconds to remain idle (not running any jobs) before shutting down. Default and suggested minimum is 300 seconds.</dd> 
<dt><b>--login-name</b> <i>login</i></dt> 
<dd>The (SSH) login name to use for this capacity request. Uses SSH's default.</dd> 
<dt><b>--login-host</b> <i>host</i></dt> 
<dd>The (SSH) login name to use for this capacity request. The default is system-specific.</dd>
</dl>
<p><b>htcondor annex status</b> <i>annex-name</i></p> <p>Prints human-readable information about the state of the named annex.</p><p><b>htcondor annex shutdown</b> <i>annex-name</i></p> <p>Shuts the named annex down, releasing its resources.</p><p><b>htcondor annex systems</b></p> <p>Displays the list of supported systems and their queues.</p><p><b>htcondor annex login</b> <i>system-name</i></p> <p>Open a shared SSH connection to the named system; if one doesn't exist, create one (requiring you to login) and share it.</p><h2>CREDENTIAL VERBS</h2>
<p>A <i>credential</i> is (part of) the authentication data necessary to verify identity (or capability). This noun refers to three different types of credentials: <b>password</b>, <b>kerberos</b>, and <b>oauth2</b>. For this tool, <b>password</b> credentials are only useful on Windows, where they are required to run a job as its submitter. Likewise, <b>kerberos</b> credentials are only useful on APs which use Kerberos; HTCondor can run jobs with the Kerberos credentials of their submitters, usually to allow them to access files of AFS. Finally, <b>oauth2</b> credentials refer to a number of different kinds of credentials usually (but not always) obtained via the OAuth2 protocol, but which HTCondor knows how to refresh and distribute to jobs which request them.</p> <p><b>htcondor credential list</b></p>
<p>Lists the credentials associated with the current user. (To be precise, the identifier the current user authenticates as to HTCondor when they run this command.) Windows passwords and Kerberos credentials are unique for each such identity, and only their presence (and last-refresh time) is reported. A user may have multiple OAuth2 credentials, one or more from one or more different services, distinguished by their handles. The service name, handle name, and file name in the <b>$CONDOR_CREDS</b> directory are listed, in addition to the last-refresh time, for each OAuth2 credential.</p><p><b>htcondor credential add</b> <b>password|kerberos|oauth2</b> <i>credential-file</i> [<b>--service service</b>] [<b>--handle handle</b>]</p> <p>Sets the stored Windows password, Kerberos credential, or OAuth2 credential to the contents of the named file. For OAuth2 credentials, the service and handle will be derived from the file name unless specified with the corresponding flags.</p><p><b>htcondor credential remove</b> <b>password|kerberos|oauth2</b> [<b>--service service</b>] [<b>--handle handle</b>]</p> <p>Unsets the stored Windows password, Kerberos credential, or OAuth2 credential(s). If you specify a service, the credential from that service without a handle will be removed. To remove a specific credential, you must specify both its service and its handle. If you specify neither service nor handle, all OAuth2 tokens are removed.</p><p><b>htcondor credential listall</b></p> <p>Lists the OAuth2 credentials stored by the local HTCondor installation. Credentials are listed by their corresponding user. The service name, handle name, and file name in the <b>$CONDOR_CREDS</b> directory are listed, in addition to the last-refresh time, for each OAuth2 credential. Each credential also lists the job or jobs currently in the queue which require it.</p><p>This command must be run with permission to access the credentials directory (SEC_CREDENTIAL_DIRECTORY_OAUTH &lt;href=&quot;../admin-manual/configuration/security.html#SEC_CREDENTIAL_DIRECTORY_OAUTH&quot;&gt;); in most cases, this means as <b>root</b>.</p>
<p><b>htcondor credential get oauth2</b> <b>--service</b> <i>service</i> [<b>--handle handle</b>]</p> <p>Gets the stored OAuth2 credential specified by <i>service</i> (and optionally <i>handle</i>) and print it to standard out.</p><h2>DAG VERBS</h2> <p><b>htcondor dag submit</b> <b>dag-file</b></p>
<p>Submit a DAGMan job to the local AP.</p><p><b>htcondor dag status</b> <b>dagman-job-id</b></p> <p>Display current status/progress of a submitted DAG.</p><p><b>htcondor dag halt</b> [<b>-r/--reason</b> <i>message</i>] <b>dagman-job-id</b></p> <p>Inform specific running DAGMan process to not start new work and exit once current work is complete.</p>
<dl> 
<dt><b>-r/--reason</b> <i>message</i></dt> 
<dd>Reason for halting DAGMan progress to be written into the DAGMan debug file (<b>*.dagman.out</b>).</dd>
</dl>

<dl> 
<dt><b>htcondor dag resume</b> <b>dagman-job-id</b></dt> 
<dd>Inform specific halted DAGMan process to continue making progress.</dd> 
<dt><b>htcondor dag histogram</b> <b>dagman-job-id</b></dt> 
<dd>Display a histogram of job states over time for all jobs managed by an active DAG.</dd>
</dl> <dl> 
<dt><b>-i/--instant</b></dt> 
<dd>Show state transitions per time bucket.</dd> 
<dt><b>-c/--cumulative</b></dt> 
<dd>Show cumulative job states over time. This is the default.</dd>
</dl>
<dl> 
<dt><b>htcondor dag throttle</b> [<b>--nodes</b> <i>N</i>] [<b>--idle</b> <i>N</i>] [<b>--pre</b> <i>N</i>] [<b>--hold</b> <i>N</i>] [<b>--post</b> <i>N</i>] [<b>--submissions</b> <i>N</i>] <b>dagman-job-id</b></dt> 
<dd>Change various throttles applied to an active DAG. At least one throttle option must be provided. <p><b>Note:</b></p> </dd>
</dl> <p>This tool returns the throttle values that DAGMan will use after applying the specified values. These numbers may be limited by administrator set values if DAGMAN_DISABLE_ADMIN_THROTTLE_LIMITING &lt;href=&quot;../admin-manual/configuration/dagman.html#DAGMAN_DISABLE_ADMIN_THROTTLE_LIMITING&quot;&gt; is <b>False</b>.</p>
<dl> 
<dt><b>--nodes</b> <i>N</i></dt> 
<dd>Set the maximum number of nodes with jobs submitted to the local <i>condor_schedd</i></dd> 
<dt><b>--idle</b> <i>N</i></dt> 
<dd>Set the maximum number of idle jobs associated with this DAG within the local <i>condor_schedd</i>s queue.</dd> 
<dt><b>--pre</b> <i>N</i></dt> 
<dd>Set the maximum number of executing pre-scripts.</dd> 
<dt><b>--hold</b> <i>N</i></dt> 
<dd>Set the maximum number of executing hold-scripts.</dd> 
<dt><b>--post</b> <i>N</i></dt> 
<dd>Set the maximum number of executing post-scripts.</dd> 
<dt><b>--submissions</b> <i>N</i></dt> 
<dd>Set the maximum number of job list submissions per submit interval.</dd>
</dl>
<dl> 
<dt><b>htcondor dag resources</b> [<b>-history</b>] <b>dagman-job-id</b></dt> 
<dd>Display resource usage for all jobs managed by a DAG. For each job, shows the node name, job ID, status, current memory usage, requested memory, number of starts, and remote host. A summary line shows the total number of running jobs, idle jobs, and the average memory utilization (the ratio of current memory usage to requested memory) across all jobs that have defined memory usage.</dd>
</dl> <dl> 
<dt><b>-history</b></dt> 
<dd>Show jobs from the history file instead of the active queue.</dd>
</dl>
<h3>HTCondor CLI System Nouns</h3>
<p>The server, access-point, and central-manager nouns refer to different parts of an HTCondor pool:</p> <ul> <li>The <i>server</i> noun represents all the HTCondor daemons on the local server.</li> <li>The <i>access-point</i> (<b>ap</b>) noun represents every access point known to a pool. This list will be looked up in the pool's collector(s).</li> <li>The <i>central-manager</i> (<b>cm</b>) noun refers to every collector to which the local host reports as set in COLLECTOR_HOST &lt;href=&quot;../admin-manual/configuration/global.html#COLLECTOR_HOST&quot;&gt;. Although an HTCondor pool is normally defined by a single collector, a pool may have more than one when utilizing High Availability.</li>
</ul><h2>SERVER VERBS</h2> <p><b>htcondor server status</b></p>
<p>Return the status and health of each HTCondor daemon running on the current host, and the overall health of the local <i>server</i>.</p><h2>ACCESS POINT VERBS</h2> <p><b>htcondor ap status</b> <b>[hostname ...]</b></p>
<p>Returns the health status of all Access Points in a given pool. Specific hostnames can be provided to target which Access Points to get the status of.</p><p><b>htcondor ap claims</b> [<b>--name</b> <i>ap-name</i>]</p> <p>Displays active claims held by an access point. For each claim, shows the slot name, current activity, the source of the claim (Negotiator, DirectAttach, or OCU), and the number of job activations on that claim.</p>
<dl> 
<dt><b>--name</b> <i>ap-name</i></dt> 
<dd>Name or address of the access point to query. If not specified, the local access point is queried.</dd>
</dl>
<h2>EXECUTION POINT VERBS</h2> <p><b>htcondor ep rehome</b> [<b>--schedd-pool</b> <i>pool</i>] [<b>--cancel</b>] [<b>--timeout</b> <i>seconds</i>] [<b>--reboot</b>] <i>ep-name</i> <i>schedd-name</i></p>
<p>Directs the <i>condor_startd</i> on <i>ep-name</i> to evict all running jobs and direct-attach to the <i>condor_schedd</i> identified by <i>schedd-name</i>. The direct-attach configuration is persisted via the runtime persistent config so it survives a restart of the <i>condor_startd</i>.</p>
<dl> 
<dt><b>--schedd-pool</b> <i>pool</i></dt> 
<dd>Collector pool to use when locating <i>schedd-name</i>. Defaults to COLLECTOR_HOST &lt;href=&quot;../admin-manual/configuration/global.html#COLLECTOR_HOST&quot;&gt;.</dd> 
<dt><b>--cancel</b></dt> 
<dd>Cancel a prior rehome by unsetting STARTD_DIRECT_ATTACH_SCHEDD_NAME &lt;href=&quot;../admin-manual/configuration/startd.html#STARTD_DIRECT_ATTACH_SCHEDD_NAME&quot;&gt; from the persistent config. No jobs are evicted.</dd> 
<dt><b>--timeout</b> <i>seconds</i></dt> 
<dd>Timeout in seconds for the rehome operation. <b>0</b> (the default) means no timeout.</dd> 
<dt><b>--reboot</b></dt> 
<dd>After evicting all running jobs, reboot the execution point host. The persisted direct-attach configuration causes the host to re-attach to <i>schedd-name</i> when it comes back up. This option is only honored if STARTD_REHOME_ALLOW_REBOOT &lt;href=&quot;../admin-manual/configuration/startd.html#STARTD_REHOME_ALLOW_REBOOT&quot;&gt; is set to an expression that evaluates to <b>True</b> on every slot of the EP; otherwise the request is refused and no jobs are evicted. The reboot itself is performed by STARTD_REBOOT_COMMAND &lt;href=&quot;../admin-manual/configuration/startd.html#STARTD_REBOOT_COMMAND&quot;&gt; (default <b>/sbin/reboot</b>).</dd>
</dl>
<p><b>htcondor ep status</b> <i>ep-name</i></p> <p>Lists every slot on the execution point <i>ep-name</i> together with its slot type, state, activity, CPUs, and memory, followed by the total slot count.</p><h2>CENTRAL MANAGER VERBS</h2> <p><b>htcondor cm status</b></p>
<p>Returns the health status of all Central Managers the current host communicates with.</p><h2>EXAMPLES</h2> 
<pre>$ htcondor eventlog read logfile
Job       Host            Start Time   Evict Time   Evictions   Wall Time     Good Time     CPU Usage
19989.0   slot1_1@speedy  5/18 12:34   5/18 12:54   0           0+00:20:00    0+00:20:00    0+00:00:00
19990.0   slot1_1@lumpy   5/22 18:51   5/22 18:51   1           0+00:02:00    0+00:00:00    0+00:00:43
20003.0   slot1_1@chtc    8/9 23:33    8/9 23:37    1           0+00:04:00    0+00:00:00    0+00:00:00
20004.0   slot1_1@wisc    8/9 23:38    8/9 23:58    0           0+00:20:00    0+00:20:00    0+00:00:00
</pre>
<h2>EXIT STATUS</h2>
<p><i>htcondor</i> will exit with a non-zero status value if it fails and zero status if it succeeds.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
