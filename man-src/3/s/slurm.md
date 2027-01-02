---
title: "Slurm(3)"
name: "slurm"
section: "3"
letter: "s"
url: "/docs/linux/man/3-slurm/"
description: "Slurm – Perl API for libslurm"
---

<p>Slurm – Perl API for libslurm</p> <h2>SYNOPSIS</h2>
<pre><code>    use Slurm;
    my $slurm = Slurm::new();
    $nodes = $slurm-&gt;load_node();
    unless($nodes) {
        die "failed to load node info: " . $slurm-&gt;strerror();
    }</code></pre><h2>DESCRIPTION</h2>
<p>The Slurm class provides Perl interface of the Slurm API functions in &quot;&lt;slurm/slurm.h&gt;&quot;, with some extra frequently used functions exported by libslurm.</p> <h3>METHODS</h3>
<p>To use the API, first create a Slurm object:</p>

<pre>    $slurm = Slurm::new($conf);
</pre>
<p>Then call the desired functions:</p>

<pre>    $resp = $slurm-&gt;load_jobs();
</pre>
<p>In the following &quot;METHODS&quot; section, if a parameter is omitted, it will be listed as &quot;param=val&quot; , where &quot;val&quot; is the default value of the parameter.</p> <h3>DATA STRUCTURES</h3>
<p>Typically, C structures are converted to (maybe blessed) Perl hash references, with field names as hash keys. Arrays in C are converted to arrays in Perl. For example, there is a structure &quot;job_info_msg_t&quot;:</p>

<pre>    typedef struct job_info_msg {
        time_t last_update;     /* time of latest info */
        uint32_t record_count;  /* number of records */
        job_info_t *job_array;  /* the job records */
    } job_info_msg_t;
</pre>
<p>This will be converted to a hash reference with the following structure:</p>

<pre>    {
        last_update =&gt; 1285847672,
        job_array =&gt; [ {account =&gt; 'test', alloc_node =&gt; 'ln0', alloc_sid =&gt; 1234, ...},
                       {account =&gt; 'debug', alloc_node =&gt; 'ln2', alloc_sid =&gt; 5678, ...},
                       ...
                     ]
    }
</pre>
<p>Note the missing of the &quot;record_count&quot; field in the hash. It can be derived from the number of elements in array &quot;job_array&quot;.</p>
<p>To pass parameters to the API functions, use the corresponding hash references, for example:</p>

<pre>    $rc = $slurm-&gt;update_node({node_names =&gt; 'node[0-7]', node_state =&gt; NODE_STATE_DRAIN});
</pre>
<p>Please see &quot;&lt;slurm/slurm.h&gt;&quot; for the definition of the structures.</p> <h3>CONSTANTS</h3>
<p>The enumerations and macro definitions are available in the Slurm package. If ':constant' is given when using the Slurm package, the constants will be exported to the calling package.</p>
<p>Please see Slurm::Constant for the available constants.</p> <h2>METHODS</h2> <h3>CONSTRUCTOR/DESTRUCTOR</h3>
<p><i>$slurm</i><i> = Slurm::new($conf_file=undef);</i></p>
<p>Create a Slurm object. For now the object is just a hash reference with no members.</p>
<ul> <li>IN $conf_file: the Slurm configuration file. If omitted, the default Slurm configuration file will be used (file specified by environment variable SLURM_CONF or the file slurm.conf under directory specified in compile time).</li> <li>RET: blessed opaque Slurm object. On error &quot;undef&quot; is returned.</li>
</ul> <h3>ERROR INFORMATION FUNCTIONS</h3>
<p><i>$errno</i><i> = </i><i>$slurm</i><i>-&gt;</i><b><i>get_errno()</i></b><i>;</i></p>
<p>Get the error number associated with last operation.</p>
<dl> 
<dt>•</dt> 
<dd>RET: error number associated with last operation.</dd>
</dl>
<p><i>$str</i><i> = </i><i>$slurm</i><i>-&gt;strerror($errno=0)</i></p>
<p>Get the string describing the specified error number.</p>
<ul> <li>IN $errno: error number. If omitted or 0, the error number returned by &quot;$slurm-&quot;<b>get_errno()</b>&gt; will be used.</li> <li>RET: error string.</li>
</ul> <h3>ENTITY STATE/REASON/FLAG/TYPE STRING FUNCTIONS</h3>
<p><i>$str</i><i> = </i><i>$slurm</i><i>-&gt;preempt_mode_string($mode_num);</i></p>
<p>Get the string describing the specified preemt mode number.</p>
<ul> <li>IN $mode_num: preempt mode number.</li> <li>RET: preempt mode string.</li>
</ul>
<p><i>$num</i><i> = </i><i>$slurm</i><i>-&gt;preempt_mode_num($mode_str);</i></p>
<p>Get the preempt mode number of the specified preempt mode string.</p>
<ul> <li>IN $mode_str: preempt mode string.</li> <li>RET: preempt mode number.</li>
</ul>
<p><i>$str</i><i> = </i><i>$slurm</i><i>-&gt;job_reason_string($num);</i></p>
<p>Get the string representation of the specified job state reason number.</p>
<ul> <li>IN $num: job reason number.</li> <li>RET: job reason string.</li>
</ul>
<p><i>$str</i><i> = </i><i>$slurm</i><i>-&gt;job_state_string($num);</i></p>
<p>Get the string representation of the specified job state number.</p>
<ul> <li>IN $num: job state number.</li> <li>RET: job state string.</li>
</ul>
<p><i>$str</i><i> = </i><i>$slurm</i><i>-&gt;job_state_string_compact($num);</i></p>
<p>Get the compact string representation of the specified job state number.</p>
<ul> <li>IN $num: job state number.</li> <li>RET: compact job state string.</li>
</ul>
<p><i>$num</i><i> = </i><i>$slurm</i><i>-&gt;job_state_num($str);</i></p>
<p>Get the job state number of the specified (compact) job state string.</p>
<ul> <li>IN $str: job state string.</li> <li>RET: job state number.</li>
</ul>
<p><i>$str</i><i> = </i><i>$slurm</i><i>-&gt;reservation_flags_string($flags);</i></p>
<p>Get the string representation of the specified reservation flags.</p>
<ul> <li>IN $num: reservation flags number.</li> <li>RET: reservation flags string.</li>
</ul>
<p><i>$str</i><i> = </i><i>$slurm</i><i>-&gt;node_state_string($num);</i></p>
<p>Get the string representation of the specified node state number.</p>
<ul> <li>IN $num: node state number.</li> <li>RET: node state string.</li>
</ul>
<p><i>$str</i><i> = </i><i>$slurm</i><i>-&gt;node_state_string_compact($num);</i></p>
<p>Get the compact string representation of the specified node state number.</p>
<ul> <li>IN $num: node state number.</li> <li>RET: compact node state string.</li>
</ul>
<p><i>$str</i><i> = </i><i>$slurm</i><i>-&gt;private_data_string($num);</i></p>
<p>Get the string representation of the specified private data type.</p>
<ul> <li>IN $num: private data type number.</li> <li>RET: private data type string.</li>
</ul>
<p><i>$str</i><i> = </i><i>$slurm</i><i>-&gt;accounting_enforce_string($num);</i></p>
<p>Get the string representation of the specified accounting enforce type.</p>
<ul> <li>IN $num: accounting enforce type number.</li> <li>RET: accounting enforce type string.</li>
</ul> <h3>RESOURCE ALLOCATION FUNCTIONS</h3>
<p><i>$resp</i><i> = </i><i>$slurm</i><i>-&gt;allocate_resources($job_desc);</i></p>
<p>Allocate resources for a job request. If the requested resources are not immediately available, the slurmctld will send the job_alloc_resp_msg to the specified node and port.</p>
<ul> <li>IN $job_desc: description of resource allocation request, with structure of &quot;job_desc_msg_t&quot;.</li> <li>RET: response to request, with structure of &quot;resource_allocation_response_msg_t&quot;. This only represents a job allocation if resources are immediately available. Otherwise it just contains the job id of the enqueued job request. On failure &quot;undef&quot; is returned.</li>
</ul>
<p><i>$resp</i><i> = </i><i>$slurm</i><i>-&gt;allocate_resources_blocking($job_desc, </i><i>$timeout</i><i>=0, </i><i>$pending_callbacks</i><i>=undef);</i></p>
<p>Allocate resources for a job request. This call will block until the allocation is granted, or the specified timeout limit is reached.</p>
<ul> <li>IN $job_desc: description of resource allocation request, with structure of &quot;job_desc_msg_t&quot;.</li> <li>IN $timeout: amount of time, in seconds, to wait for a response before giving up. A timeout of zero will wait indefinitely.</li> <li>IN $pending_callbacks: If the allocation cannot be granted immediately, the controller will put the job in the PENDING state. If pending callback is given, it will be called with the job id of the pending job as the sole parameter.</li> <li>RET: allocation response, with structure of &quot;resource_allocation_response_msg_t&quot;. On failure &quot;undef&quot; is returned, with errno set.</li>
</ul>
<p><i>$resp</i><i> = </i><i>$slurm</i><i>-&gt;allocatiion_lookup($job_id);</i></p>
<p>Retrieve info for an existing resource allocation.</p>
<ul> <li>IN $job_id: job allocation identifier.</li> <li>RET: job allocation info, with structure of &quot;resource_allocation_response_msg_t&quot;. On failure &quot;undef&quot; is returned with errno set.</li>
</ul>
<p><i>$str</i><i> = </i><i>$slurm</i><i>-&gt;read_hostfile($filename, </i><i>$n</i><i>);</i></p>
<p>Read a specified Slurm hostfile. The file must contain a list of Slurm NodeNames, one per line.</p>
<ul> <li>IN $filename: name of Slurm hostlist file to be read.</li> <li>IN $n: number of NodeNames required.</li> <li>RET: a string representing the hostlist. Returns NULL if there are fewer than $n hostnames in the file, or if an error occurs.</li>
</ul>
<p><i>$msg_thr</i><i> = </i><i>$slurm</i><i>-&gt;allocation_msg_thr_create($port, </i><i>$callbacks</i><i>);</i></p>
<p>Startup a message handler talking with the controller dealing with messages from the controller during an allocation.</p>
<ul> <li>OUT $port: port we are listening for messages on from the controller.</li> <li>IN $callbacks: callbacks for different types of messages, with structure of &quot;slurm_allocation_callbacks_t&quot;.</li> <li>RET: opaque object of &quot;allocation_msg_thread_t *&quot;, or NULL on failure.</li>
</ul>
<p><i>$slurm</i><i>-&gt;allocation_msg_thr_destroy($msg_thr);</i></p>
<p>Shutdown the message handler talking with the controller dealing with messages from the controller during an allocation.</p>
<dl> 
<dt>•</dt> 
<dd>IN $msg_thr: opaque object of &quot;allocation_msg_thread_t&quot; pointer.</dd>
</dl>
<p><i>$resp</i><i> = </i><i>$slurm</i><i>-&gt;submit_batch_job($job_desc_msg);</i></p>
<p>Issue RPC to submit a job for later execution.</p>
<ul> <li>IN $job_desc_msg: description of batch job request, with structure of &quot;job_desc_msg_t&quot;.</li> <li>RET: SLURM_SUCCESS on success, otherwise return SLURM_ERROR with errno set.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;job_will_run($job_desc_msg);</i></p>
<p>Determine if a job would execute immediately if submitted now.</p>
<ul> <li>IN $job_desc_msg: description of resource allocation request, with structure of &quot;job_desc_msg_t&quot;.</li> <li>RET: SLURM_SUCCESS on success, otherwise return SLURM_ERROR with errno set.</li>
</ul>
<p><i>$resp</i><i> = </i><i>$slurm</i><i>-&gt;sbcast_lookup($job_id);</i></p>
<p>Retrieve info for an existing resource allocation including a credential needed for sbcast.</p>
<ul> <li>IN $jobid: job allocation identifier.</li> <li>RET: job allocation information including a credential for sbcast, with structure of &quot;job_sbcast_cred_msg_t&quot;. On failure &quot;undef&quot; is returned with errno set.</li>
</ul> <h3>JOB/STEP SIGNALING FUNCTIONS</h3>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;kill_job($job_id, </i><i>$signal</i><i>, </i><i>$batch_flag</i><i>=0);</i></p>
<p>Send the specified signal to all steps of an existing job.</p>
<ul> <li>IN $job_id: the job's id.</li> <li>IN $signal: signal number.</li> <li>IN $batch_flag: 1 to signal batch shell only, otherwise 0.</li> <li>RET: SLURM_SUCCESS on success, otherwise return SLURM_ERROR with errno set.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;signal_job($job_id, </i><i>$signal</i><i>);</i></p>
<p>Send the specified signal to all steps of an existing job.</p>
<ul> <li>IN $job_id: the job's id.</li> <li>IN $signal: signal number.</li> <li>RET: SLURM_SUCCESS on success, otherwise return SLURM_ERROR with errno set.</li>
</ul> <h3>SLURM CONTROL CONFIGURATION READ/PRINT/UPDATE FUNCTIONS</h3>
<p><i>($major, </i><i>$minor</i><i>, </i><i>$micro</i><i>) = </i><i>$slurm</i><i>-&gt;</i><b><i>api_version()</i></b><i>;</i></p>
<p>Get the Slurm API's version number.</p>
<dl> 
<dt>•</dt> 
<dd>RET: a three element list of the major, minor, and micro version number.</dd>
</dl>
<p><i>$resp</i><i> = </i><i>$slurm</i><i>-&gt;load_ctl_conf($update_time=0);</i></p>
<p>Issue RPC to get Slurm control configuration information if changed.</p>
<ul> <li>IN $update_time: time of current configuration data.</li> <li>RET: Slurm configuration data, with structure of &quot;slurm_ctl_t&quot;. On failure &quot;undef&quot; is returned with errno set.</li>
</ul>
<p><i>$slurm</i><i>-&gt;print_ctl_conf($out, </i><i>$conf</i><i>);</i></p>
<p>Output the contents of Slurm control configuration message as loaded using load_ctl_conf().</p>
<ul> <li>IN $out: file to write to.</li> <li>IN $conf: Slurm control configuration, with structure of &quot;slurm_conf_t&quot;.</li>
</ul>
<p><i>$list</i><i> = </i><i>$slurm</i><i>-&gt;ctl_conf_2_key_pairs($conf);</i></p>
<p>Put the Slurm configuration data into a List of opaque data type &quot;config_key_pair_t&quot;.</p>
<ul> <li>IN $conf: Slurm control configuration, with structure of &quot;slurm_conf_t&quot;.</li> <li>RET: List of opaque data type &quot;config_key_pair_t&quot;.</li>
</ul>
<p><i>$resp</i><i> = </i><i>$slurm</i><i>-&gt;</i><b><i>load_slurmd_status()</i></b><i>;</i></p>
<p>Issue RPC to get the status of slurmd daemon on this machine.</p>
<dl> 
<dt>•</dt> 
<dd>RET: slurmd status info, with structure of &quot;slurmd_status_t&quot;. On failure &quot;undef&quot; is returned with errno set.</dd>
</dl>
<p><i>$slurm</i><i>-&gt;print_slurmd_status($out, </i><i>$slurmd_status</i><i>);</i></p>
<p>Output the contents of slurmd status message as loaded using load_slurmd_status().</p>
<ul> <li>IN $out: file to write to.</li> <li>IN $slurmd_status: slurmd status info, with structure of &quot;slurmd_status_t&quot;.</li>
</ul>
<p><i>$slurm</i><i>-&gt;print_key_pairs($out, </i><i>$key_pairs</i><i>, </i><i>$title</i><i>);</i></p>
<p>Output the contents of key_pairs which is a list of opaque data type &quot;config_key_pair_t&quot;.</p>
<ul> <li>IN $out: file to write to.</li> <li>IN $key_pairs: List containing key pairs to be printed.</li> <li>IN $title: title of key pair list.</li>
</ul> <h3>SLURM JOB RESOURCES READ/PRINT FUNCTIONS</h3>
<p><i>$num</i><i> = </i><i>$slurm</i><i>-&gt;job_cpus_allocated_on_node_id($job_res, </i><i>$node_id</i><i>);</i></p>
<p>Get the number of cpus allocated to a job on a node by node id.</p>
<ul> <li>IN $job_res: job resources data, with structure of &quot;job_resources_t&quot;.</li> <li>IN $node_id: zero-origin node id in allocation.</li> <li>RET: number of CPUs allocated to job on this node or -1 on error.</li>
</ul>
<p><i>$num</i><i> = </i><i>$slurm</i><i>-&gt;job_cpus_allocated_on_node($job_res, </i><i>$node_name</i><i>);</i></p>
<p>Get the number of cpus allocated to a job on a node by node name.</p>
<ul> <li>IN $job_res: job resources data, with structure of &quot;job_resources_t&quot;.</li> <li>IN $node_name: name of node.</li> <li>RET: number of CPUs allocated to job on this node or -1 on error.</li>
</ul> <h3>SLURM JOB CONFIGURATION READ/PRINT/UPDATE FUNCTIONS</h3>
<p><i>$time</i><i> = </i><i>$slurm</i><i>-&gt;get_end_time($job_id);</i></p>
<p>Get the expected end time for a given slurm job.</p>
<ul> <li>IN $jobid: Slurm job id.</li> <li>RET: scheduled end time for the job. On failure &quot;undef&quot; is returned with errno set.</li>
</ul>
<p><i>$secs</i><i> = </i><i>$slurm</i><i>-&gt;get_rem_time($job_id);</i></p>
<p>Get the expected time remaining for a given job.</p>
<ul> <li>IN $jobid: Slurm job id.</li> <li>RET: remaining time in seconds or -1 on error.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;job_node_ready($job_id);</i></p>
<p>Report if nodes are ready for job to execute now.</p>
<ul> <li>IN $job_id: Slurm job id.</li> <li>RET:</li>
</ul> <ul> <li>READY_JOB_FATAL: fatal error</li> <li>READY_JOB_ERROR: ordinary error</li> <li>READY_NODE_STATE: node is ready</li> <li>READY_JOB_STATE: job is ready to execute</li>
</ul> 
<p><i>$resp</i><i> = </i><i>$slurm</i><i>-&gt;load_job($job_id, </i><i>$show_flags</i><i>=0);</i></p>
<p>Issue RPC to get job information for one job ID.</p>
<ul> <li>IN $job_id: ID of job we want information about.</li> <li>IN $show_flags: job filtering options.</li> <li>RET: job information, with structure of &quot;job_info_msg_t&quot;. On failure &quot;undef&quot; is returned with errno set.</li>
</ul>
<p><i>$resp</i><i> = </i><i>$slurm</i><i>-&gt;load_jobs($update_time=0, </i><i>$show_flags</i><i>=0);</i></p>
<p>Issue RPC to get all Slurm job information if changed.</p>
<ul> <li>IN $update_time: time of current job information data.</li> <li>IN $show_flags: job filtering options.</li> <li>RET: job information, with structure of &quot;job_info_msg_t&quot;. On failure &quot;undef&quot; is returned with errno set.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;notify_job($job_id, </i><i>$message</i><i>);</i></p>
<p>Send message to the job's stdout, usable only by user root.</p>
<ul> <li>IN $job_id: Slurm job id or 0 for all jobs.</li> <li>IN $message: arbitrary message.</li> <li>RET: 0 or -1 on error.</li>
</ul>
<p><i>$job_id</i><i> = </i><i>$slurm</i><i>-&gt;pid2jobid($job_pid);</i></p>
<p>Issue RPC to get the Slurm job ID of a given process ID on this machine.</p>
<ul> <li>IN $job_pid: process ID of interest on this machine.</li> <li>RET: corresponding job ID. On failure &quot;undef&quot; is returned.</li>
</ul>
<p><i>$slurm</i><i>-&gt;print_job_info($out, </i><i>$job_info</i><i>, </i><i>$one_liner</i><i>=0);</i></p>
<p>Output information about a specific Slurm job based upon message as loaded using load_jobs().</p>
<ul> <li>IN $out: file to write to.</li> <li>IN $job_info: an individual job information record, with structure of &quot;job_info_t&quot;.</li> <li>IN $one_liner: print as a single line if true.</li>
</ul>
<p><i>$slurm</i><i>-&gt;print_job_info_msg($out, </i><i>$job_info_msg</i><i>, </i><i>$one_liner</i><i>=0);</i></p>
<p>Output information about all Slurm jobs based upon message as loaded using load_jobs().</p>
<ul> <li>IN $out: file to write to.</li> <li>IN $job_info_msg: job information message, with structure of &quot;job_info_msg_t&quot;.</li> <li>IN $one_liner: print as a single line if true.</li>
</ul>
<p><i>$str</i><i> = </i><i>$slurm</i><i>-&gt;sprint_job_info($job_info, </i><i>$one_liner</i><i>=0);</i></p>
<p>Output information about a specific Slurm job based upon message as loaded using load_jobs().</p>
<ul> <li>IN $job_info: an individual job information record, with structure of &quot;job_info_t&quot;.</li> <li>IN $one_liner: print as a single line if true.</li> <li>RET: string containing formatted output.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;update_job($job_info);</i></p>
<p>Issue RPC to a job's configuration per request only usable by user root or (for some parameters) the job's owner.</p>
<ul> <li>IN $job_info: description of job updates, with structure of &quot;job_desc_msg_t&quot;.</li> <li>RET: SLURM_SUCCESS on success, otherwise return SLURM_ERROR with errno set.</li>
</ul> <h3>SLURM NODE CONFIGURATION READ/PRINT/UPDATE FUNCTIONS</h3>
<p><i>$resp</i><i> = </i><i>$slurm</i><i>-&gt;load_node($update_time=0, </i><i>$show_flags</i><i>=0);</i></p>
<p>Issue RPC to get all node configuration information if changed.</p>
<ul> <li>IN $update_time: time of current configuration data.</li> <li>IN $show_flags: node filtering options.</li> <li>RET: response hash reference with structure of &quot;node_info_msg_t&quot;. On failure &quot;undef&quot; is returned with errno set.</li>
</ul>
<p><i>$slurm</i><i>-&gt;print_node_info_msg($out, </i><i>$node_info_msg</i><i>, </i><i>$one_liner</i><i>=0);</i></p>
<p>Output information about all Slurm nodes based upon message as loaded using load_node().</p>
<ul> <li>IN $out: FILE handle to write to.</li> <li>IN $node_info_msg: node information message to print, with structure of &quot;node_info_msg_t&quot;.</li> <li>IN $one_liner: if true, each node info will be printed as a single line.</li>
</ul>
<p><i>$slurm</i><i>-&gt;print_node_table($out, </i><i>$node_info</i><i>, </i><i>$one_liner</i><i>=0);</i></p>
<p>Output information about a specific Slurm node based upon message as loaded using load_node().</p>
<ul> <li>IN $out: FILE handle to write to.</li> <li>IN $node_info: an individual node information record with structure of &quot;node_info_t&quot;.</li> <li>IN $one_liner: whether to print as a single line.</li>
</ul>
<p><i>$str</i><i> = </i><i>$slurm</i><i>-&gt;sprint_node_table($node_info, </i><i>$one_liner</i><i>=0);</i></p>
<p>Output information about a specific Slurm node based upon message as loaded using &quot;load_node&quot;.</p>
<ul> <li>IN $node_info: an individual node information record with structure of &quot;node_info_t&quot;.</li> <li>IN $one_liner: whether to print as a single line.</li> <li>RET: string containing formatted output on success, &quot;undef&quot; on failure.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;update_node($node_info);</i></p>
<p>Issue RPC to modify a node's configuration per request, only usable by user root.</p>
<ul> <li>IN $node_info: description of node updates, with structure of &quot;update_node_msg_t&quot;.</li> <li>RET: 0 on success, -1 on failure with errno set.</li>
</ul> <h3>SLURM PARTITION CONFIGURATION READ/PRINT/UPDATE FUNCTIONS</h3>
<p><i>$resp</i><i> = </i><i>$slurm</i><i>-&gt;load_partitions($update_time=0, </i><i>$show_flags</i><i>=0);</i></p>
<p>Issue RPC to get all Slurm partition configuration information if changed.</p>
<ul> <li>IN $update_time: time of current configuration data.</li> <li>IN $show_flags: partitions filtering options.</li> <li>RET: response hash reference with structure of &quot;partition_info_msg_t&quot;.</li>
</ul>
<p><i>$slurm</i><i>-&gt;print_partition_info_msg($out, </i><i>$part_info_msg</i><i>, </i><i>$one_liner</i><i>=0);</i></p>
<p>Output information about all Slurm partitions based upon message as loaded using load_partitions().</p>
<ul> <li>IN $out: FILE handle to write to.</li> <li>IN $part_info_msg: partitions information message, with structure of &quot;partition_info_msg_t&quot;.</li> <li>IN $one_liner: print as a single line if true.</li>
</ul>
<p><i>$slurm</i><i>-&gt;print_partition_info($out, </i><i>$part_info</i><i>, </i><i>$one_liner</i><i>=0);</i></p>
<p>Output information about a specific Slurm partition based upon message as loaded using load_partitions().</p>
<ul> <li>IN $out: FILE handle to write to.</li> <li>IN $part_info: an individual partition information record, with structure of &quot;partition_info_t&quot;.</li> <li>IN $one_liner: print as a single ine if true.</li>
</ul>
<p><i>$str</i><i> = </i><i>$slurm</i><i>-&gt;sprint_partition_info($part_info, </i><i>$one_liner</i><i>=0);</i></p>
<p>Output information about a specific Slurm partition based upon message as loaded using load_reservations().</p>
<ul> <li>IN $part_info: an individual partition information record, with structure of &quot;partition_info_t&quot;.</li> <li>IN $one_liner: print as a single line if true.</li> <li>RET: string containing formatted output. On failure &quot;undef&quot; is returned.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;create_partition($part_info);</i></p>
<p>Create a new partition, only usable by user root.</p>
<ul> <li>IN $part_info: description of partition configuration with structure of &quot;update_part_msg_t&quot;.</li> <li>RET: 0 on success, -1 on failure with errno set.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;update_partition($part_info);</i></p>
<p>Issue RPC to update a partition's configuration per request, only usable by user root.</p>
<ul> <li>IN $part_info: description of partition updates with structure of &quot;update_part_msg_t&quot;.</li> <li>RET: 0 on success, -1 on failure with errno set.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;delete_partition($part_info)</i></p>
<p>Issue RPC to delete a partition, only usable by user root.</p>
<ul> <li>IN $part_info: description of partition to delete, with structure of &quot;delete_part_msg_t&quot;.</li> <li>RET: 0 on success, -1 on failure with errno set.</li>
</ul> <h3>SLURM RESERVATION CONFIGURATION READ/PRINT/UPDATE FUNCTIONS</h3>
<p><i>$name</i><i> = </i><i>$slurm</i><i>-&gt;create_reservation($resv_info);</i></p>
<p>Create a new reservation, only usable by user root.</p>
<ul> <li>IN $resv_info: description of reservation, with structure of &quot;resv_desc_msg_t&quot;.</li> <li>RET: name of reservation created. On failure &quot;undef&quot; is returned with errno set.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;update_reservation($resv_info);</i></p>
<p>Modify an existing reservation, only usable by user root.</p>
<ul> <li>IN $resv_info: description of reservation, with structure of &quot;resv_desc_msg_t&quot;.</li> <li>RET: error code.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;delete_reservation($resv_info);</i></p>
<p>Issue RPC to delete a reservation, only usable by user root.</p>
<ul> <li>IN $resv_info: description of reservation to delete, with structure of &quot;reservation_name_msg_t&quot;.</li> <li>RET: error code</li>
</ul>
<p><i>$resp</i><i> = </i><i>$slurm</i><i>-&gt;load_reservations($update_time=0);</i></p>
<p>Issue RPC to get all Slurm reservation configuration information if changed.</p>
<ul> <li>IN $update_time: time of current configuration data.</li> <li>RET: response of reservation information, with structure of &quot;reserve_info_msg_t&quot;. On failure &quot;undef&quot; is returned with errno set.</li>
</ul>
<p><i>$slurm</i><i>-&gt;print_reservation_info_msg($out, </i><i>$resv_info_msg</i><i>, </i><i>$one_liner</i><i>=0);</i></p>
<p>Output information about all Slurm reservations based upon message as loaded using load_reservation().</p>
<ul> <li>IN $out: FILE handle to write to.</li> <li>IN $resv_info_msg: reservation information message, with structure of &quot;reserve_info_msg_t&quot;.</li> <li>IN $one_liner: print as a single line if true.</li>
</ul>
<p><i>$slurm</i><i>-&gt;print_reservation_info($out, </i><i>$resv_info</i><i>, </i><i>$one_liner</i><i>=0);</i></p>
<p>Output information about a specific Slurm reservation based upon message as loaded using load_reservation().</p>
<ul> <li>IN $out: FILE handle to write to.</li> <li>IN $resv_info: an individual reservation information record, with structure of &quot;reserve_info_t&quot;.</li> <li>IN $one_liner: print as a single line if true.</li>
</ul>
<p><i>$str</i><i> = </i><i>$slurm</i><i>-&gt;sprint_reservation_info($resv_info, </i><i>$one_liner</i><i>=0);</i></p>
<p>Output information about a specific Slurm reservation based upon message as loaded using load_reservations().</p>
<ul> <li>IN $resv_info: an individual reservation information record, with structure of &quot;reserve_info_t&quot;.</li> <li>IN $one_liner: print as a single line if true.</li> <li>RET: string containing formatted output. On failure &quot;undef&quot; is returned.</li>
</ul> <h3>SLURM PING/RECONFIGURE/SHUTDOWN FUNCTIONS</h3>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;ping($primary);</i></p>
<p>Issue RPC to ping Slurm controller (slurmctld).</p>
<ul> <li>IN primary: 1 for primary controller, 2 for secondary controller.</li> <li>RET: error code.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;</i><b><i>reconfigure()</i></b><i></i></p>
<p>Issue RPC to have Slurm controller (slurmctld) reload its configuration file.</p>
<dl> 
<dt>•</dt> 
<dd>RET: error code.</dd>
</dl>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;shutdown($options);</i></p>
<p>Issue RPC to have Slurm controller (slurmctld) cease operations, both the primary and backup controller are shutdown.</p>
<dl> 
<dt>•</dt> 
<dd>IN $options:</dd>
</dl> <ul> <li>0: all slurm daemons are shutdown.</li> <li>1: slurmctld generates a core file.</li> <li>2: only the slurmctld is shutdown (no core file).</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>RET: error code.</dd>
</dl>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;</i><b><i>takeover()</i></b><i>;</i></p>
<p>Issue RPC to have Slurm backup controller take over the primary controller. REQUEST_CONTROL is sent by the backup to the primary controller to take control.</p>
<dl> 
<dt>•</dt> 
<dd>RET: error code.</dd>
</dl>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;set_debug_level($debug_level)</i></p>
<p>Issue RPC to set slurm controller debug level.</p>
<ul> <li>IN $debug_level: requested debug level.</li> <li>RET: 0 on success, -1 on error with errno set.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;set_schedlog_level($schedlog_level);</i></p>
<p>Issue RPC to set slurm scheduler log level.</p>
<ul> <li>schedlog_level: requested scheduler log level.</li> <li>RET: 0 on success, -1 on error with errno set.</li>
</ul> <h3>SLURM JOB SUSPEND FUNCTIONS</h3>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;suspend($job_id);</i></p>
<p>Suspend execution of a job.</p>
<ul> <li>IN $job_id: job on which top perform operation.</li> <li>RET: error code.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;resume($job_id);</i></p>
<p>Resume execution of a previously suspended job.</p>
<ul> <li>IN $job_id: job on which to perform operation.</li> <li>RET: error code.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;requeue($job_id);</i></p>
<p>Re-queue a batch job, if already running then terminate it first.</p>
<ul> <li>IN $job_id: job on which to perform operation.</li> <li>RET: error code.</li>
</ul> <h3>SLURM TRIGGER FUNCTIONS</h3>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;set_trigger($trigger_info);</i></p>
<p>Set an event trigger.</p>
<ul> <li>IN $trigger_info: hash reference of specification of trigger to create, with structure of &quot;trigger_info_t&quot;.</li> <li>RET: error code.</li>
</ul>
<p><i>$rc</i><i> = </i><i>$slurm</i><i>-&gt;clear_trigger($trigger_info);</i></p>
<p>Clear an existing event trigger.</p>
<ul> <li>IN $trigger_info: hash reference of specification of trigger to remove, with structure of &quot;trigger_info_t&quot;.</li> <li>RET: error code.</li>
</ul>
<p><i>$resp</i><i> = </i><i>$slurm</i><i>-&gt;</i><b><i>get_triggers()</i></b><i>;</i></p>
<p>Get all event trigger information.</p>
<dl> 
<dt>•</dt> 
<dd>RET: hash reference with structure of &quot;trigger_info_msg_t&quot;. On failure &quot;undef&quot; is returned with errno set.</dd>
</dl> <h3>JOB/NODE STATE TESTING FUNCTIONS</h3>
<p>The following are functions to test job/node state, based on the macros defined in <i>src/common/slurm_protocol_defs.h</i>. The functions take a parameter of a hash reference of a job/node, and return a boolean value. For job, $job-&gt;{job_state} is tested. For node, $node-&gt;{node_state} is tested.</p>
<p><i>$cond</i><i> = IS_JOB_PENDING($job);</i></p>
<p><i>$cond</i><i> = IS_JOB_RUNNING($job);</i></p>
<p><i>$cond</i><i> = IS_JOB_SUSPENDED($job);</i></p>
<p><i>$cond</i><i> = IS_JOB_COMPLETE($job);</i></p>
<p><i>$cond</i><i> = IS_JOB_CANCELLED($job);</i></p>
<p><i>$cond</i><i> = IS_JOB_FAILED($job);</i></p>
<p><i>$cond</i><i> = IS_JOB_TIMEOUT($job);</i></p>
<p><i>$cond</i><i> = IS_JOB_NODE_FAILED($job);</i></p>
<p><i>$cond</i><i> = IS_JOB_COMPLETING($job);</i></p>
<p><i>$cond</i><i> = IS_JOB_CONFIGURING($job);</i></p>
<p><i>$cond</i><i> = IS_JOB_STARTED($job);</i></p>
<p><i>$cond</i><i> = IS_JOB_FINISHED($job);</i></p>
<p><i>$cond</i><i> = IS_JOB_COMPLETED($job);</i></p>
<p><i>$cond</i><i> = IS_JOB_RESIZING($job);</i></p>
<p><i>$cond</i><i> = IS_NODE_UNKNOWN($node);</i></p>
<p><i>$cond</i><i> = IS_NODE_DOWN($node);</i></p>
<p><i>$cond</i><i> = IS_NODE_IDLE($node);</i></p>
<p><i>$cond</i><i> = IS_NODE_ALLOCATED($node);</i></p>
<p><i>$cond</i><i> = IS_NODE_ERROR($node);</i></p>
<p><i>$cond</i><i> = IS_NODE_MIXED($node);</i></p>
<p><i>$cond</i><i> = IS_NODE_FUTURE($node);</i></p>
<p><i>$cond</i><i> = IS_NODE_DRAIN($node);</i></p>
<p><i>$cond</i><i> = IS_NODE_DRAINING($node);</i></p>
<p><i>$cond</i><i> = IS_NODE_DRAINED($node);</i></p>
<p><i>$cond</i><i> = IS_NODE_COMPLETING($node);</i></p>
<p><i>$cond</i><i> = IS_NODE_NO_RESPOND($node);</i></p>
<p><i>$cond</i><i> = IS_NODE_POWERED_DOWN($node);</i></p>
<p><i>$cond</i><i> = IS_NODE_POWER_UP($node);</i></p>
<p><i>$cond</i><i> = IS_NODE_FAIL($node);</i></p>
<p><i>$cond</i><i> = IS_NODE_MAINT($node);</i></p> <h2>EXPORT</h2>
<p>The job/node state testing functions are exported by default.</p>
<p>If ':constant' if specified, all constants are exported.</p> <h2>SEE ALSO</h2>
<p>Slurm::Constant, Slurm::Hostlist, Slurm::Bitstr</p>
<p>&lt;slurm/slurm.h&gt; for various hash reference structures.</p>
<p>Home page of Slurm: &lt;http://slurm.schedmd.com&gt;.</p> <h2>AUTHOR</h2>
<p>This library is created by Hongjia Cao, &lt;hjcao(AT)nudt.edu.cn&gt; and Danny Auble, &lt;da(AT)llnl.gov&gt;. It is distributed with Slurm.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
