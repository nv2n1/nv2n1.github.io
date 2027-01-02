---
title: "sbatch(1)"
name: "sbatch"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbatch/"
description: "sbatch – Submit a batch script to Slurm."
---

<p>sbatch – Submit a batch script to Slurm.</p>
 <h2>SYNOPSIS</h2>
<p>sbatch [OPTIONS(0)...] [ : [OPTIONS(N)...]] script(0) [args(0)...]</p><p>Option(s) define multiple jobs in a co-scheduled heterogeneous job. For more details about heterogeneous jobs see the document https://slurm.schedmd.com/heterogeneous_jobs.html</p><h2>DESCRIPTION</h2>
<p>sbatch submits a batch script to Slurm. The batch script may be given to sbatch through a file name on the command line, or if no file name is specified, sbatch will read in a script from standard input.</p>
<p>The batch script may contain one or more lines beginning with &quot;#SBATCH&quot; followed by any of the CLI options documented on this page. #SBATCH directives are read directly by Slurm, so shell-specific syntax including variable names will be read as literal text. Once the first non-comment, non-whitespace line has been reached in the script, no more #SBATCH directives will be processed. See example below.</p>
<p>sbatch exits immediately after the script is successfully transferred to the Slurm controller and assigned a Slurm job ID. The batch script is not necessarily granted resources immediately, it may sit in the queue of pending jobs for some time before its required resources become available.</p>
<p>By default both standard output and standard error are directed to a file of the name &quot;slurm-%j.out&quot;, where the &quot;%j&quot; is replaced with the job allocation number. The file will be generated on the first node of the job allocation. Other than the batch script itself, Slurm does no movement of user files.</p>
<p>When the job allocation is granted for the batch job, Slurm runs a single copy of the batch script on one of the allocated nodes. The batch host is typically the first node in the allocation, but may be placed elsewhere due to the <b>--batch</b> option.</p>
<p>The following document describes the influence of various options on the allocation of cpus to jobs and tasks. <br/> https://slurm.schedmd.com/cpu_management.html</p>
 <h2>RETURN VALUE</h2>
<p>sbatch will return 0 on success or error code on failure.</p>
 <h2>SCRIPT PATH RESOLUTION</h2>
<p>The batch script is resolved in the following order:</p>
<p>1. If script starts with &quot;.&quot;, then path is constructed as: current working directory / script <br/> 2. If script starts with a &quot;/&quot;, then path is considered absolute. <br/> 3. If script is in current working directory. <br/> 4. If script can be resolved through PATH. See <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7). <br/>
</p>
<p>Current working directory is the calling process working directory unless the <b>--chdir</b> argument is passed, which will override the current working directory.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--account</b>=&lt;<i>account</i>&gt;</dt> 
<dd>Charge resources used by this job to specified account. The <i>account</i> is an arbitrary string. The account name may be changed after job submission using the <b>scontrol</b> command.</dd>
</dl>
<dl> 
<dt><b>--acctg-freq</b>=&lt;<i>datatype</i>&gt;=&lt;<i>interval</i>&gt;[,&lt;<i>datatype</i>&gt;=&lt;<i>interval</i>&gt;...]</dt> 
<dd>Define the job accounting and profiling sampling intervals in seconds. This can be used to override the <i>JobAcctGatherFrequency</i> parameter in the slurm.conf file. &lt;<i>datatype</i>&gt;=&lt;<i>interval</i>&gt; specifies the task sampling interval for the jobacct_gather plugin or a sampling interval for a profiling type by the acct_gather_profile plugin. Multiple comma-separated &lt;<i>datatype</i>&gt;=&lt;<i>interval</i>&gt; pairs may be specified. Supported <i>datatype</i> values are:</dd>
</dl> <dl> 
<dt><b>task</b></dt> 
<dd>Sampling interval for the jobacct_gather plugins and for task profiling by the acct_gather_profile plugin. <br/> <b>NOTE</b>: This frequency is used to monitor memory usage. If memory limits are enforced, the highest frequency a user can request is what is configured in the slurm.conf file. It can not be disabled.</dd>
</dl>
<dl> 
<dt><b>energy</b></dt> 
<dd>Sampling interval for energy profiling using the acct_gather_energy plugin.</dd>
</dl>
<dl> 
<dt><b>network</b></dt> 
<dd>Sampling interval for infiniband profiling using the acct_gather_interconnect plugin.</dd>
</dl>
<dl> 
<dt><b>filesystem</b></dt> 
<dd>Sampling interval for filesystem profiling using the acct_gather_filesystem plugin.</dd>
</dl>
<p>The default value for the task sampling interval is 30 seconds. The default value for all other intervals is 0. An interval of 0 disables sampling of the specified type. If the task sampling interval is 0, accounting information is collected only at job termination (reducing Slurm interference with the job). <br/> Smaller (non-zero) values have a greater impact upon job performance, but a value of 30 seconds is not likely to be noticeable for applications having less than 10,000 tasks.</p> <dl> 
 

</dl>
<dl> 
<dt><b>-a</b>, <b>--array</b>=&lt;<i>indexes</i>&gt;</dt> 
<dd>Submit a job array, multiple jobs to be executed with identical parameters. The <i>indexes</i> specification identifies what array index values should be used. Multiple values may be specified using a comma separated list and/or a range of values with a &quot;-&quot; separator. For example, &quot;--array=0-15&quot; or &quot;--array=0,6,16-32&quot;. A step function can also be specified with a suffix containing a colon and number. For example, &quot;--array=0-15:4&quot; is equivalent to &quot;--array=0,4,8,12&quot;. A maximum number of simultaneously running tasks from the job array may be specified using a &quot;%&quot; separator. For example &quot;--array=0-15%4&quot; will limit the number of simultaneously running tasks from this job array to 4. The minimum index value is 0. the maximum value is one less than the configuration parameter MaxArraySize. <b>NOTE</b>: Currently, federated job arrays only run on the local cluster.</dd>
</dl>
<dl> 
<dt><b>--batch</b>=&lt;<i>list</i>&gt;</dt> 
<dd>Nodes can have <b>features</b> assigned to them by the Slurm administrator. Users can specify which of these <b>features</b> are required by their batch script using this options. For example a job's allocation may include both Intel Haswell and KNL nodes with features &quot;haswell&quot; and &quot;knl&quot; respectively. On such a configuration the batch script would normally benefit by executing on a faster Haswell node. This would be specified using the option &quot;--batch=haswell&quot;. The specification can include AND and OR operators using the ampersand and vertical bar separators. For example: &quot;--batch=haswell|broadwell&quot; or &quot;--batch=haswell|big_memory&quot;. The --batch argument must be a subset of the job's <b>--constraint</b>=&lt;<i>list</i>&gt; argument (i.e. the job can not request only KNL nodes, but require the script to execute on a Haswell node). If the request can not be satisfied from the resources allocated to the job, the batch script will execute on the first node of the job allocation.</dd>
</dl>
<dl> 
<dt><b>--bb</b>=&lt;<i>spec</i>&gt;</dt> 
<dd>Burst buffer specification. The form of the specification is system dependent. Also see <b>--bbf</b>. When the <b>--bb</b> option is used, Slurm parses this option and creates a temporary burst buffer script file that is used internally by the burst buffer plugins. See Slurm's burst buffer guide for more information and examples: <br/> https://slurm.schedmd.com/burst_buffer.html</dd>
</dl>
<dl> 
<dt><b>--bbf</b>=&lt;<i>file_name</i>&gt;</dt> 
<dd>Path of file containing burst buffer specification. The form of the specification is system dependent. These burst buffer directives will be inserted into the submitted batch script. See Slurm's burst buffer guide for more information and examples: <br/> https://slurm.schedmd.com/burst_buffer.html</dd>
</dl>
<dl> 
<dt><b>-b</b>, <b>--begin</b>=&lt;<i>time</i>&gt;</dt> 
<dd>Submit the batch script to the Slurm controller immediately, like normal, but tell the controller to defer the allocation of the job until the specified time. <p>Time may be of the form <i>HH:MM:SS</i> to run a job at a specific time of day (seconds are optional). (If that time is already past, the next day is assumed.) You may also specify <i>midnight</i>, <i>noon</i>, <i>elevenses</i> (11 AM), <i>fika</i> (3 PM) or <i>teatime</i> (4 PM) and you can have a time-of-day suffixed with <i>AM</i> or <i>PM</i> for running in the morning or the evening. You can also say what day the job will be run, by specifying a date of the form <i>MMDDYY</i> or <i>MM/DD/YY</i> <i>YYYY-MM-DD</i>. Combine date and time using the following format <i>YYYY-MM-DD[THH:MM[:SS]]</i>. You can also give times like <i>now + count time-units</i>, where the time-units can be <i>seconds</i> (default), <i>minutes</i>, <i>hours</i>, <i>days</i>, or <i>weeks</i>. The keywords <i>today</i> and <i>tomorrow</i> may also be used. The value may be changed after job submission using the <b>scontrol</b> command. For example:</p> </dd>
<dd> <pre>   --begin=16:00
   --begin=now+1hour
   --begin=now+60           (seconds by default)
   --begin=2010-01-20T12:34:00</pre>  </dd></dl> <p>Notes on date/time specifications: <br/> - Although the 'seconds' field of the HH:MM:SS time specification is allowed by the code, note that the poll time of the Slurm scheduler is not precise enough to guarantee dispatch of the job on the exact second. The job will be eligible to start on the next poll following the specified time. The exact poll interval depends on the Slurm scheduler (e.g., 60 seconds with the default sched/builtin). <br/> - If no time (HH:MM:SS) is specified, the default is (00:00:00). <br/> - If a date is specified without a year (e.g., MM/DD) then the current year is assumed, unless the combination of MM/DD and HH:MM:SS has already passed for that year, in which case the next year is used.</p> <dl> 
 

</dl>
<dl> 
<dt><b>-D</b>, <b>--chdir</b>=&lt;<i>directory</i>&gt;</dt> 
<dd>Set the working directory of the batch script to <i>directory</i> before it is executed. The path can be specified as full path or relative path to the directory where the command is executed.</dd>
</dl>
<dl> 
<dt><b>--cluster-constraint</b>=[!]&lt;<i>list</i>&gt;</dt> 
<dd>Specifies features that a federated cluster must have to have a sibling job submitted to it. Slurm will attempt to submit a sibling job to a cluster if it has at least one of the specified features. If the &quot;!&quot; option is included, Slurm will attempt to submit a sibling job to a cluster that has none of the specified features.</dd>
</dl>
<dl> 
<dt><b>-M</b>, <b>--clusters</b>=&lt;<i>string</i>&gt;</dt> 
<dd>Clusters to issue commands to. Multiple cluster names may be comma separated. The job will be submitted to the one cluster providing the earliest expected job initiation time. The default value is the current cluster. A value of '<i>all</i>' will query to run on all clusters. Note the <b>--export</b> option to control environment variables exported between clusters. Note that the <b>slurmdbd</b> must be up for this option to work properly, unless running in a federation with <b>FederationParameters=fed_display</b> configured.</dd>
</dl>
<dl> 
<dt><b>--comment</b>=&lt;<i>string</i>&gt;</dt> 
<dd>An arbitrary comment enclosed in double quotes if using spaces or some special characters.</dd>
</dl>
<dl> 
<dt><b>--consolidate-segments</b></dt> 
<dd>Ensure that all segments from the allocation will be consolidated into one higher-level aggregated block. <p><b>NOTE</b>: This option will only work with the <b>topology/block</b> plugin.</p> </dd>
</dl>
<dl> 
<dt><b>-C</b>, <b>--constraint</b>=&lt;<i>list</i>&gt;</dt> 
<dd>Nodes can have <b>features</b> assigned to them by the Slurm administrator. Users can specify which of these <b>features</b> are required by their job using the constraint option. If you are looking for 'soft' constraints please see <b>--prefer</b> for more information. Only nodes having features matching the job constraints will be used to satisfy the request. Multiple constraints may be specified with AND, OR, matching OR, resource counts, etc. (some operators are not supported on all system types). <p><b>NOTE</b>: Changeable features are features defined by a NodeFeatures plugin.</p> <p>Supported <b>--constraint</b> options include:</p> </dd>
</dl> <dl> 
<dt><b>Single Name</b></dt> 
<dd>Only nodes which have the specified feature will be used. For example, <b>--constraint=&quot;intel&quot;</b></dd>
</dl>
<dl> 
<dt><b>Node Count</b></dt> 
<dd>A request can specify the number of nodes needed with some feature by appending an asterisk and count after the feature name. For example, <b>--nodes=16 --constraint=&quot;graphics*4&quot;</b> indicates that the job requires 16 nodes and that at least four of those nodes must have the feature &quot;graphics.&quot; If requesting more than one feature and using node counts, the request must have square brackets surrounding it. <p><b>NOTE</b>: This option is not supported by the helpers NodeFeatures plugin. Heterogeneous jobs can be used instead.</p> </dd>
</dl>
<dl> 
<dt><b>AND</b></dt> 
<dd>Only nodes with all of specified features will be used. The ampersand is used for an AND operator. For example, <b>--constraint=&quot;intel&amp;gpu&quot;</b></dd>
</dl>
<dl> 
<dt><b>OR</b></dt> 
<dd>Only nodes with at least one of specified features will be used. The vertical bar is used for an OR operator. If changeable features are not requested, nodes in the allocation can have different features. For example, <b>salloc -N2 --constraint=&quot;intel|amd&quot;</b> can result in a job allocation where one node has the intel feature and the other node has the amd feature. However, if the expression contains a changeable feature, then all OR operators are automatically treated as Matching OR so that all nodes in the job allocation have the same set of features. For example, <b>salloc -N2 --constraint=&quot;foo|bar&amp;baz&quot;</b> The job is allocated two nodes where both nodes have foo, or bar and baz (one or both nodes could have foo, bar, and baz). The helpers NodeFeatures plugin will find the first set of node features that matches all nodes in the job allocation; these features are set as active features on the node and passed to RebootProgram (see <b>slurm.conf</b>(5)) and the helper script (see <b>helpers.conf</b>(5)). In this case, the helpers plugin uses the first of &quot;foo&quot; or &quot;bar,baz&quot; that match the two nodes in the job allocation.</dd>
</dl>
<dl> 
<dt><b>Matching OR</b></dt> 
<dd>If only one of a set of possible options should be used for all allocated nodes, then use the OR operator and enclose the options within square brackets. For example, <b>--constraint=&quot;[rack1|rack2|rack3|rack4]&quot;</b> might be used to specify that all nodes must be allocated on a single rack of the cluster, but any of those four racks can be used.</dd>
</dl>
<dl> 
<dt><b>Multiple Counts</b></dt> 
<dd>Specific counts of multiple resources may be specified by using the AND operator and enclosing the options within square brackets. For example, <b>--constraint=&quot;[rack1*2&amp;rack2*4]&quot;</b> might be used to specify that two nodes must be allocated from nodes with the feature of &quot;rack1&quot; and four nodes must be allocated from nodes with the feature &quot;rack2&quot;. <p><b>NOTE</b>: This option is not supported by the helpers NodeFeatures plugin.</p> <p><b>NOTE</b>: Multiple Counts can cause jobs to be allocated with a non-optimal network layout.</p> </dd>
</dl>
<dl> 
<dt><b>Brackets</b></dt> 
<dd>Brackets can be used to indicate that you are looking for a set of nodes with the different requirements contained within the brackets. For example, <b>--constraint=&quot;[(rack1|rack2)*1&amp;(rack3)*2]&quot;</b> will get you one node with either the &quot;rack1&quot; or &quot;rack2&quot; features and two nodes with the &quot;rack3&quot; feature. If requesting more than one feature and using node counts, the request must have square brackets surrounding it. <p><b>NOTE</b>: Brackets are only reserved for <b>Multiple Counts</b> and <b>Matching OR</b> syntax. AND operators require a count for each feature inside square brackets (i.e. &quot;[quad*2&amp;hemi*1]&quot;). Slurm will only allow a single set of bracketed constraints per job.</p> <p><b>NOTE</b>: Square brackets are not supported by the helpers NodeFeatures plugin. Matching OR can be requested without square brackets by using the vertical bar character with at least one changeable feature.</p> </dd>
</dl>
<dl> 
<dt><b>Parentheses</b></dt> 
<dd>Parentheses can be used to group like node features together. For example, <b>--constraint=&quot;[(knl&amp;snc4&amp;flat)*4&amp;haswell*1]&quot;</b> might be used to specify that four nodes with the features &quot;knl&quot;, &quot;snc4&quot; and &quot;flat&quot; plus one node with the feature &quot;haswell&quot; are required. Parentheses can also be used to group operations. Without parentheses, node features are parsed strictly from left to right. For example, <b>--constraint=&quot;foo&amp;bar|baz&quot;</b> requests nodes with foo and bar, or baz. <b>--constraint=&quot;foo|bar&amp;baz&quot;</b> requests nodes with foo and baz, or bar and baz (note how baz was AND'd with everything). <b>--constraint=&quot;foo&amp;(bar|baz)&quot;</b> requests nodes with foo and at least one of bar or baz. <b>NOTE</b>: OR within parentheses should not be used with a KNL NodeFeatures plugin but is supported by the helpers NodeFeatures plugin.</dd>
</dl>
<dl> 
<dt><b>--container</b>=&lt;<i>path_to_container</i>&gt;</dt> 
<dd>Absolute path to OCI container bundle.</dd>
</dl>
<dl> 
<dt><b>--container-id</b>=&lt;<i>container_id</i>&gt;</dt> 
<dd>Unique name for OCI container.</dd>
</dl>
<dl> 
<dt><b>--container-type</b>=&lt;<i>container_type</i>&gt;</dt> 
<dd>Job container type to use for job.</dd>
</dl>
<dl> 
<dt><b>--contiguous</b></dt> 
<dd>If set, then the allocated nodes must form a contiguous set. <p><b>NOTE</b>: This option will only work with the <b>topology/flat</b> plugin. Other topology plugins modify the node ordering and prevent this option from taking effect.</p> </dd>
</dl>
<dl> 
<dt><b>-S</b>, <b>--core-spec</b>=&lt;<i>num</i>&gt;</dt> 
<dd>Count of Specialized Cores per node reserved by the job for system operations and not used by the application. If AllowSpecResourcesUsage is enabled a job can override the CoreSpecCount of all its allocated nodes with this option. The overridden Specialized Cores will still be reserved for system processes. The job will get an implicit <b>--exclusive</b> allocation for the rest of the Cores on the nodes, resulting in the job's processes being able to use (and being charged for) all the Cores on the nodes except for the overridden Specialized Cores. This option can not be used with the <b>--thread-spec</b> option. <p><b>NOTE</b>: Explicitly setting a job's specialized core value implicitly sets the --exclusive option.</p> </dd>
</dl>
<dl> 
<dt><b>--cores-per-socket</b>=&lt;<i>cores</i>&gt;</dt> 
<dd>Restrict node selection to nodes with at least the specified number of cores per socket. See additional information under <b>-B</b> option above when task/affinity plugin is enabled. <br/> <b>NOTE</b>: This option may implicitly set the number of tasks (if <b>-n</b> was not specified) as one task per requested thread.</dd>
</dl>
<dl> 
<dt><b>--cpu-freq</b>=&lt;<i>p1</i>&gt;[-<i>p2</i>][:<i>p3</i>]</dt> 
<dd> <p>Request that job steps initiated by srun commands inside this sbatch script be run at some requested frequency if possible, on the CPUs selected for the step on the compute node(s).</p> <p><b>p1</b> can be [#### | low | medium | high | highm1] which will set the frequency scaling_speed to the corresponding value, and set the frequency scaling_governor to UserSpace. See below for definition of the values.</p> <p><b>p1</b> can be [Conservative | OnDemand | Performance | PowerSave] which will set the scaling_governor to the corresponding value. The governor has to be in the list set by the slurm.conf option CpuFreqGovernors.</p> <p>When <b>p2</b> is present, <b>p1</b> will be the minimum scaling frequency and <b>p2</b> will be the maximum scaling frequency. In that case the governor <b>p3</b> or CpuFreqDef cannot be UserSpace since it doesn't support a range.</p> <p><b>p2</b> can be [#### | medium | high | highm1]. p2 must be greater than p1 and is incompatible with UserSpace governor.</p> <p><b>p3</b> can be [Conservative | OnDemand | Performance | PowerSave | SchedUtil | UserSpace] which will set the governor to the corresponding value.</p> <p>If <b>p3</b> is UserSpace, the frequency scaling_speed, scaling_max_freq and scaling_min_freq will be statically set to the value defined by <b>p1</b>.</p> <p>Any requested frequency below the minimum available frequency will be rounded to the minimum available frequency. In the same way, any requested frequency above the maximum available frequency will be rounded to the maximum available frequency.</p> <p>The <b>CpuFreqDef</b> parameter in slurm.conf will be used to set the governor in absence of <b>p3</b>. If there's no <b>CpuFreqDef</b>, the default governor will be to use the system current governor set in each cpu. Specifying a range without <b>CpuFreqDef</b> or a specific governor is therefore not allowed.</p> <p>Acceptable values at present include:</p> </dd>
</dl> <dl> 
<dt><b>####</b></dt> 
<dd>frequency in kilohertz</dd>
</dl>
<dl> 
<dt><b>Low</b></dt> 
<dd>the lowest available frequency</dd>
</dl>
<dl> 
<dt><b>High</b></dt> 
<dd>the highest available frequency</dd>
</dl>
<dl> 
<dt><b>HighM1</b></dt> 
<dd>(high minus one) will select the next highest available frequency</dd>
</dl>
<dl> 
<dt><b>Medium</b></dt> 
<dd>attempts to set a frequency in the middle of the available range</dd>
</dl>
<dl> 
<dt><b>Conservative</b></dt> 
<dd>attempts to use the Conservative CPU governor</dd>
</dl>
<dl> 
<dt><b>OnDemand</b></dt> 
<dd>attempts to use the OnDemand CPU governor (the default value)</dd>
</dl>
<dl> 
<dt><b>Performance</b></dt> 
<dd>attempts to use the Performance CPU governor</dd>
</dl>
<dl> 
<dt><b>PowerSave</b></dt> 
<dd>attempts to use the PowerSave CPU governor</dd>
</dl>
<dl> 
<dt><b>UserSpace</b></dt> 
<dd>attempts to use the UserSpace CPU governor</dd>
<dd> <p>The following informational environment variable is set in the job step when <b>--cpu-freq</b> option is requested.</p> <pre>        SLURM_CPU_FREQ_REQ</pre> <p>This environment variable can also be used to supply the value for the CPU frequency request if it is set when the 'srun' command is issued. The <b>--cpu-freq</b> on the command line will override the environment variable value. The form on the environment variable is the same as the command line. See the <b>ENVIRONMENT VARIABLES</b> section for a description of the SLURM_CPU_FREQ_REQ variable.</p> <p><b>NOTE</b>: This parameter is treated as a request, not a requirement. If the job step's node does not support setting the CPU frequency, or the requested value is outside the bounds of the legal frequencies, an error is logged, but the job step is allowed to continue.</p> <p><b>NOTE</b>: Setting the frequency for just the CPUs of the job step implies that the tasks are confined to those CPUs. If task confinement (i.e. the task/affinity TaskPlugin is enabled, or the task/cgroup TaskPlugin is enabled with &quot;ConstrainCores=yes&quot; set in cgroup.conf) is not configured, this parameter is ignored.</p> <p><b>NOTE</b>: When the step completes, the frequency and governor of each selected CPU is reset to the previous values.</p> <p><b>NOTE</b>: When submitting jobs with the <b>--cpu-freq</b> option with linuxproc as the ProctrackType can cause jobs to run too quickly before Accounting is able to poll for job information. As a result not all of accounting information will be present.</p> </dd></dl>
<dl> 
<dt><b>--cpus-per-gpu</b>=&lt;<i>ncpus</i>&gt;</dt> 
<dd>Request that <i>ncpus</i> processors be allocated per allocated GPU. Steps inheriting this value will imply --exact. Not compatible with the <b>--cpus-per-task</b> option.</dd>
</dl>
<dl> 
<dt><b>-c</b>, <b>--cpus-per-task</b>=&lt;<i>ncpus</i>&gt;</dt> 
<dd>Advise the Slurm controller that ensuing job steps will require <i>ncpus</i> number of processors per task. Without this option, the controller will just try to allocate one processor per task. <p>For instance, consider an application that has 4 tasks, each requiring 3 processors. If our cluster is comprised of quad-processors nodes and we simply ask for 12 processors, the controller might give us only 3 nodes. However, by using the --cpus-per-task=3 options, the controller knows that each task requires 3 processors on the same node, and the controller will grant an allocation of 4 nodes, one for each of the 4 tasks.</p>  </dd> 
<dt><b>--deadline</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Remove the job if no ending is possible before this deadline (start &gt; (deadline - time[-min])). Default is no deadline. Note that if neither <b>DefaultTime</b> nor <b>MaxTime</b> are configured on the partition the job is in, the job will need to specify some form of time limit (--time[-min]) if a deadline is to be used. <p>Valid time formats are: <br/> HH:MM[:SS] [AM|PM] <br/> MMDD[YY] or MM/DD[/YY] or MM.DD[.YY] <br/> MM/DD[/YY]-HH:MM[:SS] <br/> YYYY-MM-DD[THH:MM[:SS]] <br/> now[+<i>count</i>[seconds(default)|minutes|hours|days|weeks]] <br/> midnight, elevenses (11 AM), noon, fika (3 PM), teatime (4 PM), or tomorrow</p> <p>One or more time strings may be specified (e.g., 'tomorrow18:00'). If there is a conflict between them, the last one will silently take precedence.</p> </dd>
</dl>
<dl> 
<dt><b>--delay-boot</b>=&lt;<i>minutes</i>&gt;</dt> 
<dd>Do not reboot nodes in order to satisfied this job's feature specification if the job has been eligible to run for less than this time period. If the job has waited for less than the specified period, it will use only nodes which already have the specified features. The argument is in units of minutes. A default value may be set by a system administrator using the <b>delay_boot</b> option of the <b>SchedulerParameters</b> configuration parameter in the slurm.conf file, otherwise the default value is zero (no delay).</dd>
</dl>
<dl> 
<dt><b>-d</b>, <b>--dependency</b>=&lt;<i>dependency_list</i>&gt;</dt> 
<dd>Defer the start of this job until the specified dependencies have been satisfied. Once a dependency is satisfied, it is removed from the job. &lt;<i>dependency_list</i>&gt; is of the form &lt;<i>type:job_id[:job_id][,type:job_id[:job_id]]</i>&gt; or &lt;<i>type:job_id[:job_id][?type:job_id[:job_id]]</i>&gt;. All dependencies must be satisfied if the &quot;,&quot; separator is used. Any dependency may be satisfied if the &quot;?&quot; separator is used. Only one separator may be used. For instance: <pre>-d afterok:20:21,afterany:23</pre> </dd>
<dd>means that the job can run only after a 0 return code of jobs 20 and 21 AND the completion of job 23. However: <pre>-d afterok:20:21?afterany:23</pre> means that any of the conditions (afterok:20 OR afterok:21 OR afterany:23) will be enough to release the job. Many jobs can share the same dependency and these jobs may even belong to different users. The value may be changed after job submission using the scontrol command. Dependencies on remote jobs are allowed in a federation. Once a job dependency fails due to the termination state of a preceding job, the dependent job will never be run, even if the preceding job is requeued and has a different termination state in a subsequent execution.</dd></dl> <dl> 
<dt><b>after:job_id[[+time][:jobid[+time]...]]</b></dt> 
<dd>After the specified jobs start or are cancelled and 'time' in minutes from job start or cancellation happens, this job can begin execution. If no 'time' is given then there is no delay after start or cancellation.</dd>
</dl>
<dl> 
<dt><b>afterany:job_id[:jobid...]</b></dt> 
<dd>This job can begin execution after the specified jobs have terminated. This is the default dependency type.</dd>
</dl>
<dl> 
<dt><b>afterburstbuffer:job_id[:jobid...]</b></dt> 
<dd>This job can begin execution after the specified jobs have terminated and any associated burst buffer stage out operations have completed.</dd>
</dl>
<dl> 
<dt><b>aftercorr:job_id[:jobid...]</b></dt> 
<dd>A task of this job array can begin execution after the corresponding task ID in the specified job has completed successfully (ran to completion with an exit code of zero). If the specified job is not an array, this is treated the same as afterok.</dd>
</dl>
<dl> 
<dt><b>afternotok:job_id[:jobid...]</b></dt> 
<dd>This job can begin execution after the specified jobs have terminated in some failed state (non-zero exit code, node failure, timed out, etc). This job must be submitted while the specified job is still active or within <b>MinJobAge</b> seconds after the specified job has ended. If the dependent job ID is not found and is on the same cluster as the job submission, the job is rejected. If the dependent job ID is not found and is on a different cluster from the job submission, the dependency is marked as failed.</dd>
</dl>
<dl> 
<dt><b>afterok:job_id[:jobid...]</b></dt> 
<dd>This job can begin execution after the specified jobs have successfully executed (ran to completion with an exit code of zero). This job must be submitted while the specified job is still active or within <b>MinJobAge</b> seconds after the specified job has ended. If the dependent job ID is not found and is on the same cluster as the job submission, the job is rejected. If the dependent job ID is not found and is on a different cluster from the job submission, the dependency is marked as failed.</dd>
</dl>
<dl> 
<dt><b>singleton</b></dt> 
<dd>This job can begin execution after any previously launched jobs sharing the same job name and user have terminated. In other words, only one job by that name and owned by that user can be running or suspended at any point in time. In a federation, a singleton dependency must be fulfilled on all clusters unless DependencyParameters=disable_remote_singleton is used in slurm.conf.</dd>
</dl>
<dl> 
<dt><b>-m</b>, <b>--distribution</b>={*|block|cyclic|arbitrary|plane=&lt;<i>size</i>&gt;}[:{*|block|cyclic|fcyclic}[:{*|block|cyclic|fcyclic}]][,{Pack|NoPack}]</dt> 
<dd> <p>Specify alternate distribution methods for remote processes. For job allocation, this sets environment variables that will be used by subsequent srun requests and also affects which cores will be selected for job allocation.</p> <p>This option controls the distribution of tasks to the nodes on which resources have been allocated, and the distribution of those resources to tasks for binding (task affinity). The first distribution method (before the first &quot;:&quot;) controls the distribution of tasks to nodes. The second distribution method (after the first &quot;:&quot;) controls the distribution of allocated CPUs across sockets for binding to tasks. The third distribution method (after the second &quot;:&quot;) controls the distribution of allocated CPUs across cores for binding to tasks. The second and third distributions apply only if task affinity is enabled. The third distribution is supported only if the task/cgroup plugin is configured. The default value for each distribution type is specified by *.</p> <p>Note that with select/cons_tres, the number of CPUs allocated to each socket and node may be different. Refer to https://slurm.schedmd.com/mc_support.html for more information on resource allocation, distribution of tasks to nodes, and binding of tasks to CPUs.</p> </dd>
</dl>
<p>First distribution method (distribution of tasks across nodes):</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Use the default method for distributing tasks to nodes (block). If a topology plugin is configured and the user does not specify a distribution method, tasks are distributed following topology order rather than node index order. See <b>CR_NO_DIST_TOPO_BLOCK</b> in <b>SelectTypeParameters</b> to disable this behavior.</dd>
</dl>
<dl> 
<dt><b>block</b></dt> 
<dd>The block distribution method will distribute tasks to a node such that consecutive tasks share a node. For example, consider an allocation of three nodes each with two cpus. A four-task block distribution request will distribute those tasks to the nodes with tasks one and two on the first node, task three on the second node, and task four on the third node. Block distribution is the default behavior if the number of tasks exceeds the number of allocated nodes.</dd>
</dl>
<dl> 
<dt><b>cyclic</b></dt> 
<dd>The cyclic distribution method will distribute tasks to a node such that consecutive tasks are distributed over consecutive nodes (in a round-robin fashion). For example, consider an allocation of three nodes each with two cpus. A four-task cyclic distribution request will distribute those tasks to the nodes with tasks one and four on the first node, task two on the second node, and task three on the third node. Note that when SelectType is select/cons_tres, the same number of CPUs may not be allocated on each node. Task distribution will be round-robin among all the nodes with CPUs yet to be assigned to tasks. Cyclic distribution is the default behavior if the number of tasks is no larger than the number of allocated nodes.</dd>
</dl>
<dl> 
<dt><b>plane</b></dt> 
<dd>The tasks are distributed in blocks of size &lt;<i>size</i>&gt;. The size must be given or SLURM_DIST_PLANESIZE must be set. The number of tasks distributed to each node is the same as for cyclic distribution, but the taskids assigned to each node depend on the plane size. Additional distribution specifications cannot be combined with this option. For more details (including examples and diagrams), please see https://slurm.schedmd.com/mc_support.html and https://slurm.schedmd.com/dist_plane.html</dd>
</dl>
<dl> 
<dt><b>arbitrary</b></dt> 
<dd>The arbitrary method of distribution will allocate processes in-order as listed in file designated by the environment variable SLURM_HOSTFILE. If this variable is listed it will override any other method specified. If not set the method will default to block. Inside the hostfile must contain at minimum the number of hosts requested and be one per line or comma separated. If specifying a task count (<b>-n</b>, <b>--ntasks</b>=&lt;<i>number</i>&gt;), your tasks will be laid out on the nodes in the order of the file. <br/> <b>NOTE</b>: The arbitrary distribution option is supported only with the generic allocation method and cannot be used with features such as topology, CR_LLN, CR_Pack_Nodes, or pack_serial_at_end. This option is meant primarily to control a job step's task layout in an existing job allocation for the srun command. <br/> <b>NOTE</b>: If the number of tasks is given and a list of requested nodes is also given, the number of nodes used from that list will be reduced to match that of the number of tasks if the number of nodes in the list is greater than the number of tasks.</dd>
</dl>
<p>Second distribution method (distribution of CPUs across sockets for binding):</p>

<dl> 
<dt><b>*</b></dt> 
<dd>Use the default method for distributing CPUs across sockets (cyclic).</dd>
</dl>
<dl> 
<dt><b>block</b></dt> 
<dd>The block distribution method will distribute allocated CPUs consecutively from the same socket for binding to tasks, before using the next consecutive socket.</dd>
</dl>
<dl> 
<dt><b>cyclic</b></dt> 
<dd>The cyclic distribution method will distribute allocated CPUs for binding to a given task consecutively from the same socket, and from the next consecutive socket for the next task, in a round-robin fashion across sockets. Tasks requiring more than one CPU will have all of those CPUs allocated on a single socket if possible. <br/> <b>NOTE</b>: In nodes with hyper-threading enabled, a task not requesting full cores may be distributed across sockets. This can be avoided by specifying <b>--ntasks-per-core=1</b>, which forces tasks to allocate full cores.</dd>
</dl>
<dl> 
<dt><b>fcyclic</b></dt> 
<dd>The fcyclic distribution method will distribute allocated CPUs for binding to tasks from consecutive sockets in a round-robin fashion across the sockets. Tasks requiring more than one CPU will have each CPUs allocated in a cyclic fashion across sockets.</dd>
</dl>
<p>Third distribution method (distribution of CPUs across cores for binding):</p>

<dl> 
<dt><b>*</b></dt> 
<dd>Use the default method for distributing CPUs across cores (inherited from second distribution method).</dd>
</dl>
<dl> 
<dt><b>block</b></dt> 
<dd>The block distribution method will distribute allocated CPUs consecutively from the same core for binding to tasks, before using the next consecutive core.</dd>
</dl>
<dl> 
<dt><b>cyclic</b></dt> 
<dd>The cyclic distribution method will distribute allocated CPUs for binding to a given task consecutively from the same core, and from the next consecutive core for the next task, in a round-robin fashion across cores.</dd>
</dl>
<dl> 
<dt><b>fcyclic</b></dt> 
<dd>The fcyclic distribution method will distribute allocated CPUs for binding to tasks from consecutive cores in a round-robin fashion across the cores.</dd>
</dl>
<p>Optional control for task distribution over nodes:</p>

<dl> 
<dt><b>Pack</b></dt> 
<dd>Rather than evenly distributing a job step's tasks evenly across its allocated nodes, pack them as tightly as possible on the nodes. This only applies when the &quot;block&quot; task distribution method is used.</dd>
</dl>
<dl> 
<dt><b>NoPack</b></dt> 
<dd>Rather than packing a job step's tasks as tightly as possible on the nodes, distribute them evenly. This user option will supersede the SelectTypeParameters CR_Pack_Nodes configuration parameter.</dd>
</dl>
<dl> 
<dt><b>-e</b>, <b>--error</b>=&lt;<i>filename_pattern</i>&gt;</dt> 
<dd>Instruct Slurm to connect the batch script's standard error directly to the file name specified in the &quot;<i>filename pattern</i>&quot;. By default both standard output and standard error are directed to the same file. For job arrays, the default file name is &quot;slurm-%A_%a.out&quot;, &quot;%A&quot; is replaced by the job ID and &quot;%a&quot; with the array index. For other jobs, the default file name is &quot;slurm-%j.out&quot;, where the &quot;%j&quot; is replaced by the job ID. See the <b>filename pattern</b> section below for filename specification options.</dd>
</dl>
<dl> 
<dt><b>-x</b>, <b>--exclude</b>=&lt;<i>node_name_list</i>&gt;</dt> 
<dd>Explicitly exclude certain nodes from the resources granted to the job.</dd>
</dl>
<dl> 
<dt><b>--exclusive</b>[={user|mcs|topo}]</dt> 
<dd>The job allocation can not share nodes (or topology segment with the &quot;=topo&quot;) with other running jobs (or just other users with the &quot;=user&quot; option or with the &quot;=mcs&quot; option). If user/mcs/topo are not specified (i.e. the job allocation can not share nodes with other running jobs), the job is allocated all CPUs and GRES on all nodes in the allocation, but is only allocated as much memory as it requested. This is by design to support gang scheduling, because suspended jobs still reside in memory. To request all the memory on a node, use <b>--mem=0</b>. The default shared/exclusive behavior depends on system configuration and the partition's <b>OverSubscribe</b> option takes precedence over the job's option. <b>NOTE</b>: Since shared GRES (MPS) cannot be allocated at the same time as a sharing GRES (GPU) this option only allocates all sharing GRES and no underlying shared GRES. <p><b>NOTE</b>: This option is mutually exclusive with <b>--oversubscribe</b>.</p> </dd>
</dl>
<dl> 
<dt><b>--export</b>={[ALL,]&lt;<i>environment_variables</i>&gt;|ALL|NIL|NONE}</dt> 
<dd>Identify which environment variables from the submission environment are propagated to the launched application. Note that SLURM_* variables are always propagated.</dd>
</dl> <dl> 
<dt><b>--export</b>=ALL</dt> 
<dd>Default mode if <b>--export</b> is not specified. All of the user's environment will be loaded (either from the caller's environment or from a clean environment if <i>--get-user-env</i> is specified).</dd>
</dl>
<dl> 
<dt><b>--export</b>=NIL</dt> 
<dd>Only SLURM_* and SPANK option variables from the user environment will be defined. User must use absolute path to the binary to be executed that will define the environment. User can not specify explicit environment variables with &quot;NIL&quot;. <p>Unlike NONE, NIL will not automatically create a user's environment using the <i>--get-user-env</i> mechanism.</p> </dd>
</dl>
<dl> 
<dt><b>--export</b>=NONE</dt> 
<dd>Only SLURM_* and SPANK option variables from the user environment will be defined. User must use absolute path to the binary to be executed that will define the environment. User can not specify explicit environment variables with &quot;NONE&quot;. However, Slurm will then implicitly attempt to load the user's environment on the node where the script is being executed, as if <i>--get-user-env</i> was specified. <p>This option is particularly important for jobs that are submitted on one cluster and execute on a different cluster (e.g. with different paths). To avoid steps inheriting environment export settings (e.g. &quot;NONE&quot;) from sbatch command, the environment variable SLURM_EXPORT_ENV should be set to &quot;ALL&quot; in the job script.</p> </dd>
</dl>
<dl> 
<dt><b>--export</b>=[<i>ALL</i>,]&lt;<i>environment_variables</i>&gt;</dt> 
<dd>Exports all SLURM_* and SPANK option environment variables along with explicitly defined variables. Multiple environment variable names should be comma separated. Environment variable names may be specified to propagate the current value (e.g. &quot;--export=EDITOR&quot;) or specific values may be exported (e.g. &quot;--export=EDITOR=/bin/emacs&quot;). If &quot;ALL&quot; is specified, then all user environment variables will be loaded and will take precedence over any explicitly given environment variables.</dd>
</dl> <dl> 
<dt>Example: <b>--export</b>=EDITOR,ARG1=test</dt> 
<dd>In this example, the propagated environment will only contain the variable <i>EDITOR</i> from the user's environment, <i>SLURM_*</i> environment variables, and <i>ARG1</i>=test.</dd>
</dl>
<dl> 
<dt>Example: <b>--export</b>=ALL,EDITOR=/bin/emacs</dt> 
<dd>There are two possible outcomes for this example. If the caller has the <i>EDITOR</i> environment variable defined, then the job's environment will inherit the variable from the caller's environment. If the caller doesn't have an environment variable defined for <i>EDITOR</i>, then the job's environment will use the value given by <b>--export</b>.</dd>
</dl> <p><b>NOTE</b>: NONE and [<i>ALL</i>,]&lt;<i>environment_variables</i>&gt; implicitly work as if <b>--get-user-env</b> was defined. Please see the implications of this in its respective section.</p>
 <dl> 
 

</dl>
<dl> 
<dt><b>--export-file</b>={&lt;<i>filename</i>&gt;|&lt;<i>fd</i>&gt;}</dt> 
<dd>If a number between 3 and OPEN_MAX is specified as the argument to this option, a readable file descriptor will be assumed (STDIN and STDOUT are not supported as valid arguments). Otherwise a filename is assumed. Export environment variables defined in &lt;<i>filename</i>&gt; or read from &lt;<i>fd</i>&gt; to the job's execution environment. The content is one or more environment variable definitions of the form NAME=value, each separated by a null character. This allows the use of special characters in environment definitions.</dd>
</dl>
<dl> 
<dt><b>--extra</b>=&lt;<i>string</i>&gt;</dt> 
<dd>An arbitrary string enclosed in single or double quotes if using spaces or some special characters. <p>If <b>SchedulerParameters=extra_constraints</b> is enabled, this string is used for node filtering based on the <i>Extra</i> field in each node.</p> </dd>
</dl>
<dl> 
<dt><b>-B</b>, <b>--extra-node-info</b>=&lt;<i>sockets</i>&gt;[:<i>cores</i>[:<i>threads</i>]]</dt> 
<dd>Restrict node selection to nodes with at least the specified number of sockets, cores per socket and/or threads per core. <br/> <b>NOTE</b>: These options do not specify the resource allocation size. Each value specified is considered a minimum. An asterisk (*) can be used as a placeholder without restricting node selection for that type. The individual levels can also be specified in separate options if desired: <pre>    <b>--sockets-per-node</b>=&lt;<i>sockets</i>&gt;
    <b>--cores-per-socket</b>=&lt;<i>cores</i>&gt;
    <b>--threads-per-core</b>=&lt;<i>threads</i>&gt;</pre> If task/affinity plugin is enabled, then specifying an allocation in this manner also results in subsequently launched tasks being bound to threads if the <b>-B</b> option specifies a thread count, otherwise an option of <i>cores</i> if a core count is specified, otherwise an option of <i>sockets</i>. If SelectType is configured to select/cons_tres, it must have a parameter of CR_Core, CR_Core_Memory, CR_Socket, or CR_Socket_Memory for this option to be honored. If not specified, the scontrol show job will display 'ReqS:C:T=*:*:*'. <br/> <b>NOTE</b>: This option is mutually exclusive with <b>--hint</b>, <b>--threads-per-core</b> and <b>--ntasks-per-core</b>. <br/> <b>NOTE</b>: This option may implicitly set the number of tasks (if <b>-n</b> was not specified) as one task per requested thread.</dd>
</dl>
<dl> 
<dt><b>--get-user-env</b></dt> 
<dd>This option will tell sbatch to retrieve the login environment variables for the user specified in the <b>--uid</b> option. The environment variables are retrieved by running something of this sort &quot;su - &lt;username&gt; -c /usr/bin/env&quot; and parsing the output. Be aware that any environment variables already set in sbatch's environment will take precedence over any environment variables in the user's login environment. Clear any environment variables before calling sbatch that you do not want propagated to the spawned program. If the user environment retrieval fails or times out, the job will be aborted, requeued and held. <p><b>NOTE</b>: The explicit or implicit use of <b>--get-user-env</b> relies in the capability of being able to create PID and mount namespaces. It is very advisable to ensure that PID and mount namespace creation is available and not limited (check that <b>/proc/sys/user/max_[pid|mnt]_namespaces</b> is not 0). Although they are not strictly mandatory for <b>--get-user-env</b> to work, they ensure that there are no orphan processes left after the environment is retrieved.</p> </dd>
</dl>
<dl> 
<dt><b>--gid</b>=&lt;<i>group</i>&gt;</dt> 
<dd>If <b>sbatch</b> is run as root, and the <b>--gid</b> option is used, submit the job with <i>group</i>'s group access permissions. <i>group</i> may be the group name or the numerical group ID. <br/> <b>NOTE</b>: The <b>--gid</b> argument is deprecated and will be removed in a future release.</dd>
</dl>
<dl> 
<dt><b>--gpu-bind</b>=[verbose,]&lt;<i>type</i>&gt;</dt> 
<dd>Equivalent to --tres-bind=gres/gpu:[verbose,]&lt;<i>type</i>&gt; See <b>--tres-bind</b> for all options and documentation.</dd>
</dl>
<dl> 
<dt><b>--gpu-freq</b>=[&lt;<i>type</i>]=<i>value</i>&gt;[,&lt;<i>type</i>=<i>value</i>&gt;][,verbose]</dt> 
<dd>Request that GPUs allocated to the job are configured with specific frequency values. This option can be used to independently configure the GPU and its memory frequencies. After the job is completed, the frequencies of all affected GPUs will be reset to the highest possible values. In some cases, system power caps may override the requested values. The field <i>type</i> can be &quot;memory&quot;. If <i>type</i> is not specified, the GPU frequency is implied. The <i>value</i> field can either be &quot;low&quot;, &quot;medium&quot;, &quot;high&quot;, &quot;highm1&quot; or a numeric value in megahertz (MHz). If the specified numeric value is not possible, a value as close as possible will be used. See below for definition of the values. The <i>verbose</i> option causes current GPU frequency information to be logged. Examples of use include &quot;--gpu-freq=medium,memory=high&quot; and &quot;--gpu-freq=450&quot;. <p>Supported <i>value</i> definitions:</p> </dd>
</dl> <dl> 
<dt><b>low</b></dt> 
<dd>the lowest available frequency.</dd>
</dl>
<dl> 
<dt><b>medium</b></dt> 
<dd>attempts to set a frequency in the middle of the available range.</dd>
</dl>
<dl> 
<dt><b>high</b></dt> 
<dd>the highest available frequency.</dd>
</dl>
<dl> 
<dt><b>highm1</b></dt> 
<dd>(high minus one) will select the next highest available frequency.</dd>
</dl>
<dl> 
<dt><b>-G</b>, <b>--gpus</b>=[<i>type</i>:]&lt;<i>number</i>&gt;</dt> 
<dd>Specify the total number of GPUs required for the job. An optional GPU type specification can be supplied. For example &quot;--gpus=volta:3&quot;. See also the <b>--gpus-per-node</b>, <b>--gpus-per-socket</b> and <b>--gpus-per-task</b> options. <br/> <b>NOTE</b>: The allocation has to contain at least one GPU per node, or one of each GPU type per node if types are used. Use heterogeneous jobs if different nodes need different GPU types.</dd>
</dl>
<dl> 
<dt><b>--gpus-per-node</b>=[<i>type</i>:]&lt;<i>number</i>&gt;</dt> 
<dd>Specify the number of GPUs required for the job on each node included in the job's resource allocation. An optional GPU type specification can be supplied. For example &quot;--gpus-per-node=volta:3&quot;. Multiple options can be requested in a comma separated list, for example: &quot;--gpus-per-node=volta:3,kepler:1&quot;. See also the <b>--gpus</b>, <b>--gpus-per-socket</b> and <b>--gpus-per-task</b> options. <p><b>NOTE</b>: This option is mutually exclusive with <b>--gres=gpu</b>.</p> </dd>
</dl>
<dl> 
<dt><b>--gpus-per-socket</b>=[<i>type</i>:]&lt;<i>number</i>&gt;</dt> 
<dd>Specify the number of GPUs required for the job on each socket included in the job's resource allocation. An optional GPU type specification can be supplied. For example &quot;--gpus-per-socket=volta:3&quot;. Multiple options can be requested in a comma separated list, for example: &quot;--gpus-per-socket=volta:3,kepler:1&quot;. Requires job to specify a sockets per node count ( --sockets-per-node). See also the <b>--gpus</b>, <b>--gpus-per-node</b> and <b>--gpus-per-task</b> options.</dd>
</dl>
<dl> 
<dt><b>--gpus-per-task</b>=[<i>type</i>:]&lt;<i>number</i>&gt;</dt> 
<dd>Specify the number of GPUs required for the job on each task to be spawned in the job's resource allocation. An optional GPU type specification can be supplied. For example &quot;--gpus-per-task=volta:1&quot;. Multiple options can be requested in a comma separated list, for example: &quot;--gpus-per-task=volta:3,kepler:1&quot;. See also the <b>--gpus</b>, <b>--gpus-per-socket</b> and <b>--gpus-per-node</b> options. This option requires an explicit task count, e.g. -n, --ntasks or &quot;--gpus=X --gpus-per-task=Y&quot; rather than an ambiguous range of nodes with -N, --nodes. This option will implicitly set --tres-bind=gres/gpu:per_task:&lt;gpus_per_task&gt;, or if multiple gpu types are specified --tres-bind=gres/gpu:per_task:&lt;gpus_per_task_type_sum&gt;. However, that can be overridden with an explicit --tres-bind=gres/gpu specification.</dd>
</dl>
<dl> 
<dt><b>--gres</b>=&lt;<i>list</i>&gt;</dt> 
<dd>Specifies a comma-delimited list of generic consumable resources requested per node. The format for each entry in the list is &quot;name[[:type]:count]&quot;. The <i>name</i> is the type of consumable resource (e.g. gpu). The <i>type</i> is an optional classification for the resource (e.g. a100). The <i>count</i> is the number of those resources with a default value of 1. The count can have a suffix of &quot;k&quot; or &quot;K&quot; (multiple of 1024), &quot;m&quot; or &quot;M&quot; (multiple of 1024 x 1024), &quot;g&quot; or &quot;G&quot; (multiple of 1024 x 1024 x 1024), &quot;t&quot; or &quot;T&quot; (multiple of 1024 x 1024 x 1024 x 1024), &quot;p&quot; or &quot;P&quot; (multiple of 1024 x 1024 x 1024 x 1024 x 1024). The specified resources will be allocated to the job on each node. The available generic consumable resources is configurable by the system administrator. A list of available generic consumable resources will be printed and the command will exit if the option argument is &quot;help&quot;. Examples of use include &quot;--gres=gpu:2&quot;, &quot;--gres=gpu:kepler:2&quot;, and &quot;--gres=help&quot;. <p><b>NOTE</b>: This option is mutually exclusive with <b>--gpus-per-node</b>.</p> </dd>
</dl>
<dl> 
<dt><b>--gres-flags</b>=&lt;<i>type</i>&gt;</dt> 
<dd>Specify generic resource task binding options.</dd>
</dl> 
<dl> 
<dt><b>multiple-tasks-per-sharing</b></dt> 
<dd>Negate <b>one-task-per-sharing</b>. This is useful if it is set by default in <b>SelectTypeParameters</b>.</dd>
</dl>
<dl> 
<dt><b>disable-binding</b></dt> 
<dd>Negate <b>enforce-binding</b>. This is useful if it is set by default in <b>SelectTypeParameters</b>.</dd>
</dl>
<dl> 
<dt><b>enforce-binding</b></dt> 
<dd>The only CPUs available to the job will be those bound to the selected GRES (i.e. the CPUs identified in the gres.conf file will be strictly enforced). This option may result in delayed initiation of a job. For example a job requiring two GPUs and one CPU will be delayed until both GPUs on a single socket are available rather than using GPUs bound to separate sockets, however, the application performance may be improved due to improved communication speed. Requires the node to be configured with more than one socket and resource filtering will be performed on a per-socket basis. <br/> <b>NOTE</b>: This option can be set by default in <b>SelectTypeParameters</b>. <br/> <b>NOTE</b>: This option is specific to <b>SelectType=cons_tres</b>. <br/> <b>NOTE</b>: This option can give undefined results if attempting to enforce binding on multiple gres on multiple sockets.</dd>
</dl>
<dl> 
<dt><b>one-task-per-sharing</b></dt> 
<dd>Do not allow different tasks in to be allocated shared gres from the same sharing gres. <br/> <b>NOTE</b>: This flag is only enforced if shared gres are requested with --tres-per-task. <br/> <b>NOTE</b>: This option can be set by default with <b>SelectTypeParameters=ONE_TASK_PER_SHARING_GRES</b>. <br/> <b>NOTE</b>: This option is specific to <b>SelectTypeParameters=MULTIPLE_SHARING_GRES_PJ</b></dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help information and exit.</dd>
</dl>
<dl> 
<dt><b>--hint</b>=&lt;<i>type</i>&gt;</dt> 
<dd>Bind tasks according to application hints. <br/> <b>NOTE</b>: This option implies specific values for certain related options, which prevents its use with any user-specified values for <b>--ntasks-per-core</b>, <b>--cores-per-socket</b>, <b>--sockets-per-node</b>, <b>--threads-per-core</b> or <b>-B</b>. These conflicting options will override <b>--hint</b> when specified as command line arguments. If a conflicting option is specified as an environment variable, --hint as a command line argument will take precedence.</dd>
</dl> <dl> 
<dt><b>compute_bound</b></dt> 
<dd>Select settings for compute bound applications: use all cores in each socket, one thread per core.</dd>
</dl>
<dl> 
<dt><b>memory_bound</b></dt> 
<dd>Select settings for memory bound applications: use only one core in each socket, one thread per core.</dd>
</dl>
<dl> 
<dt><b>multithread</b></dt> 
<dd>Use extra threads with in-core multi-threading which can benefit communication intensive applications. Only supported with the task/affinity plugin.</dd>
</dl>
<dl> 
<dt><b>nomultithread</b></dt> 
<dd>Don't use extra threads with in-core multi-threading; restricts tasks to one thread per core. Only supported with the task/affinity plugin.</dd>
</dl>
<dl> 
<dt><b>help</b></dt> 
<dd>show this help message</dd>
</dl>
<dl> 
<dt><b>-H, --hold</b></dt> 
<dd>Specify the job is to be submitted in a held state (priority of zero). A held job can now be released using scontrol to reset its priority (e.g. &quot;<i>scontrol release &lt;job_id&gt;</i>&quot;).</dd>
</dl>
<dl> 
<dt><b>--ignore-pbs</b></dt> 
<dd>Ignore all &quot;#PBS&quot; and &quot;#BSUB&quot; options specified in the batch script.</dd>
</dl>
<dl> 
<dt><b>-i</b>, <b>--input</b>=&lt;<i>filename_pattern</i>&gt;</dt> 
<dd>Instruct Slurm to connect the batch script's standard input directly to the file name specified in the &quot;<i>filename pattern</i>&quot;. <p>By default, &quot;/dev/null&quot; is open on the batch script's standard input and both standard output and standard error are directed to a file of the name &quot;slurm-%j.out&quot;, where the &quot;%j&quot; is replaced with the job allocation number, as described below in the <b>filename pattern</b> section.</p> </dd>
</dl>
<dl> 
<dt><b>-J</b>, <b>--job-name</b>=&lt;<i>jobname</i>&gt;</dt> 
<dd>Specify a name for the job allocation. The specified name will appear along with the job ID number when querying running jobs on the system. The default is the name of the batch script, or just &quot;sbatch&quot; if the script is read on sbatch's standard input.</dd>
</dl>
<dl> 
<dt><b>--kill-on-invalid-dep</b>=&lt;yes|no&gt;</dt> 
<dd>If a job has an invalid dependency and it can never run this parameter tells Slurm to terminate it or not. A terminated job state will be JOB_CANCELLED. If this option is not specified the system wide behavior applies. By default the job stays pending with reason DependencyNeverSatisfied or if the kill_invalid_depend is specified in slurm.conf the job is terminated.</dd>
</dl>
<dl> 
<dt><b>-L</b>, <b>--licenses</b>=&lt;<i>license</i>&gt;[@<i>db</i>][:<i>count</i>][,<i>license</i>[@<i>db</i>][:<i>count</i>]...]</dt> 
<dd>Specification of licenses (or other resources available on all nodes of the cluster) which must be allocated to this job. License names can be followed by a colon and count (the default count is one). Multiple licenses can be requested. If they are separated by a comma (',' meaning AND), then all requested licenses are required for the job. For example, &quot;--licenses=foo:4,bar&quot;. If they are separated by a pipe ('|' meaning OR), then only one of the license requests are required for the job. For example, &quot;--licenses=foo:4|bar&quot;. AND and OR cannot both be used. To submit jobs using remote licenses (those served by slurmdbd), specify the name of the server providing the licenses. For example, &quot;--license=nastran@slurmdb:12&quot;. If <b>LicenseParameters=RemoteFuzzyMatch</b> is set in slurm.conf, it is possible to omit the server name.  <p><b>NOTE</b>: When submitting heterogeneous jobs, license requests may only be made on the first component job. For example &quot;sbatch -L ansys:2 : script.sh&quot;.</p> <p><b>NOTE</b>: If licenses are tracked in AccountingStorageTres and OR is used, ReqTRES will display all requested tres separated by commas. AllocTRES will display only the license that was allocated to the job.</p> <p><b>NOTE</b>: When a job requests OR'd licenses, Slurm will attempt to allocate the licenses in the order in which they are requested. This specified order will take precedence even if the rest of requested licenses could be satisfied on a requested reservation. This also applies to backfill planning when <b>SchedulerParameters=bf_licenses</b> is configured.</p> </dd>
</dl>
<dl> 
<dt><b>--mail-type</b>=&lt;<i>type</i>&gt;</dt> 
<dd>Notify user by email when certain event types occur. Valid <i>type</i> values are NONE, BEGIN, END, FAIL, REQUEUE, ALL (equivalent to BEGIN, END, FAIL, INVALID_DEPEND, REQUEUE, and STAGE_OUT), INVALID_DEPEND (dependency never satisfied), STAGE_OUT (burst buffer stage out and teardown completed), TIME_LIMIT, TIME_LIMIT_90 (reached 90 percent of time limit), TIME_LIMIT_80 (reached 80 percent of time limit), TIME_LIMIT_50 (reached 50 percent of time limit) and ARRAY_TASKS (send emails for each array task). Multiple <i>type</i> values may be specified in a comma separated list. NONE will suppress all event notifications, ignoring any other values specified. By default no email notifications are sent. The user to be notified is indicated with <b>--mail-user</b>. <p>Unless the ARRAY_TASKS option is specified, mail notifications on job BEGIN, END, FAIL and REQUEUE apply to a job array as a whole rather than generating individual email messages for each task in the job array.</p> </dd>
</dl>
<dl> 
<dt><b>--mail-user</b>=&lt;<i>user</i>&gt;</dt> 
<dd>User to receive email notification of state changes as defined by <b>--mail-type</b>. This may be a full email address or a username. If a username is specified, the value from <b>MailDomain</b> in slurm.conf will be appended to create an email address. The default value is the submitting user.</dd>
</dl>
<dl> 
<dt><b>--mcs-label</b>=&lt;<i>mcs</i>&gt;</dt> 
<dd>Used only when a compatible <b>MCSPlugin</b> is enabled. This parameter is a group that the user belongs to (<b>mcs/group</b>) or an arbitrary label string (<b>mcs/label</b>). In both cases, no label will be assigned by default. Refer to the MCS documentation for more details: &lt;https://slurm.schedmd.com/mcs.html&gt;</dd>
</dl>
<dl> 
<dt><b>--mem</b>=&lt;<i>size</i>&gt;[<i>units</i>]</dt> 
<dd>Specify the real memory required per node. Default units are mebibytes. Different units can be specified using the suffix [K|M|G|T]. Default value is <b>DefMemPerNode</b> and the maximum value is <b>MaxMemPerNode</b>. If configured, both parameters can be seen using the <b>scontrol show config</b> command. This parameter would generally be used if whole nodes are allocated to jobs (<b>SelectType=select/linear</b>). Also see <b>--mem-per-cpu</b> and <b>--mem-per-gpu</b>. The <b>--mem</b>, <b>--mem-per-cpu</b> and <b>--mem-per-gpu</b> options are mutually exclusive. If <b>--mem</b>, <b>--mem-per-cpu</b> or <b>--mem-per-gpu</b> are specified as command line arguments, then they will take precedence over the environment. <p><b>NOTE</b>: A memory size specification of zero is treated as a special case and grants the job access to all of the memory on each node.</p> <p><b>NOTE</b>: The memory used by each slurmstepd process is included in the job's total memory usage. It typically consumes between 20MiB and 200MiB, though this can vary depending on system configuration and any loaded plugins.</p> <p><b>NOTE</b>: Memory requests will not be strictly enforced unless Slurm is configured to use an enforcement mechanism. See <b>ConstrainRAMSpace</b> in the <b>cgroup.conf</b>(5) man page and <b>OverMemoryKill</b> in the <b>slurm.conf</b>(5) man page for more details.</p> </dd>
</dl>
<dl> 
<dt><b>--mem-bind</b>=[{quiet|verbose},]&lt;<i>type</i>&gt;</dt> 
<dd>Bind tasks to memory. Used only when the task/affinity plugin is enabled and the NUMA memory functions are available. <b>Note that the resolution of CPU and memory binding</b> <b>may differ on some architectures.</b> For example, CPU binding may be performed at the level of the cores within a processor while memory binding will be performed at the level of nodes, where the definition of &quot;nodes&quot; may differ from system to system. By default no memory binding is performed; any task using any CPU can use any memory. This option is typically used to ensure that each task is bound to the memory closest to its assigned CPU. <b>The use of any type other than</b> <b>&quot;none&quot; or &quot;local&quot; is not recommended.</b> <p><b>NOTE</b>: To have Slurm always report on the selected memory binding for all commands executed in a shell, you can enable verbose mode by setting the SLURM_MEM_BIND environment variable value to &quot;verbose&quot;.</p> <p>The following informational environment variables are set when <b>--mem-bind</b> is in use:</p> </dd>
<dd> <pre>   SLURM_MEM_BIND_LIST
   SLURM_MEM_BIND_PREFER
   SLURM_MEM_BIND_TYPE
   SLURM_MEM_BIND_VERBOSE</pre> <p>See the <b>ENVIRONMENT VARIABLES</b> section for a more detailed description of the individual SLURM_MEM_BIND* variables.</p> <p>Supported options include:</p> </dd></dl> <dl> 
<dt><b>help</b></dt> 
<dd>show this help message</dd>
</dl>
<dl> 
<dt><b>local</b></dt> 
<dd>Use memory local to the processor in use</dd>
</dl>
<dl> 
<dt><b>map_mem:&lt;list&gt;</b></dt> 
<dd>Bind by setting memory masks on tasks (or ranks) as specified where &lt;list&gt; is &lt;numa_id_for_task_0&gt;,&lt;numa_id_for_task_1&gt;,... The mapping is specified for a node and identical mapping is applied to the tasks on every node (i.e. the lowest task ID on each node is mapped to the first ID specified in the list, etc.). NUMA IDs are interpreted as decimal values unless they are preceded with '0x' in which case they interpreted as hexadecimal values. If the number of tasks (or ranks) exceeds the number of elements in this list, elements in the list will be reused as needed starting from the beginning of the list. To simplify support for large task counts, the lists may follow a map with an asterisk and repetition count. For example &quot;map_mem:0x0f*4,0xf0*4&quot;. For predictable binding results, all CPUs for each node in the job should be allocated to the job.</dd>
</dl>
<dl> 
<dt><b>mask_mem:&lt;list&gt;</b></dt> 
<dd>Bind by setting memory masks on tasks (or ranks) as specified where &lt;list&gt; is &lt;numa_mask_for_task_0&gt;,&lt;numa_mask_for_task_1&gt;,... The mapping is specified for a node and identical mapping is applied to the tasks on every node (i.e. the lowest task ID on each node is mapped to the first mask specified in the list, etc.). NUMA masks are <b>always</b> interpreted as hexadecimal values. Note that masks must be preceded with a '0x' if they don't begin with [0-9] so they are seen as numerical values. If the number of tasks (or ranks) exceeds the number of elements in this list, elements in the list will be reused as needed starting from the beginning of the list. To simplify support for large task counts, the lists may follow a mask with an asterisk and repetition count. For example &quot;mask_mem:0*4,1*4&quot;. For predictable binding results, all CPUs for each node in the job should be allocated to the job.</dd>
</dl>
<dl> 
<dt><b>no[ne]</b></dt> 
<dd>don't bind tasks to memory (default)</dd>
</dl>
<dl> 
<dt><b>p[refer]</b></dt> 
<dd>Prefer use of first specified NUMA node, but permit <br/> use of other available NUMA nodes.</dd>
</dl>
<dl> 
<dt><b>q[uiet]</b></dt> 
<dd>quietly bind before task runs (default)</dd>
</dl>
<dl> 
<dt><b>rank</b></dt> 
<dd>bind by task rank (not recommended)</dd>
</dl>
<dl> 
<dt><b>v[erbose]</b></dt> 
<dd>verbosely report binding before task runs</dd>
</dl>
<dl> 
<dt><b>--mem-per-cpu</b>=&lt;<i>size</i>&gt;[<i>units</i>]</dt> 
<dd>Minimum memory required per usable allocated CPU. Default units are mebibytes. The default value is <b>DefMemPerCPU</b> and the maximum value is <b>MaxMemPerCPU</b> (see exception below). If configured, both parameters can be seen using the <b>scontrol show config</b> command. Note that if the job's <b>--mem-per-cpu</b> value exceeds the configured <b>MaxMemPerCPU</b>, then the user's limit will be treated as a memory limit per task; <b>--mem-per-cpu</b> will be reduced to a value no larger than <b>MaxMemPerCPU</b>; <b>--cpus-per-task</b> will be set and the value of <b>--cpus-per-task</b> multiplied by the new <b>--mem-per-cpu</b> value will equal the original <b>--mem-per-cpu</b> value specified by the user. This parameter would generally be used if individual processors are allocated to jobs (<b>SelectType=select/cons_tres</b>). If resources are allocated by core, socket, or whole nodes, then the number of CPUs allocated to a job may be higher than the task count and the value of <b>--mem-per-cpu</b> should be adjusted accordingly. Also see <b>--mem</b> and <b>--mem-per-gpu</b>. The <b>--mem</b>, <b>--mem-per-cpu</b> and <b>--mem-per-gpu</b> options are mutually exclusive. <p><b>NOTE</b>: If the final amount of memory requested by a job can't be satisfied by any of the nodes configured in the partition, the job will be rejected. This could happen if <b>--mem-per-cpu</b> is used with the <b>--exclusive</b> option for a job allocation and <b>--mem-per-cpu</b> times the number of CPUs on a node is greater than the total memory of that node.</p> <p><b>NOTE</b>: This applies to <b>usable</b> allocated CPUs in a job allocation. This is important when more than one thread per core is configured. If a job requests --threads-per-core with fewer threads on a core than exist on the core (or --hint=nomultithread which implies --threads-per-core=1), the job will be unable to use those extra threads on the core and those threads will not be included in the memory per CPU calculation. But if the job has access to all threads on the core, those threads will be included in the memory per CPU calculation even if the job did not explicitly request those threads.</p> <p>In the following examples, each core has two threads.</p> <p>In this first example, two tasks can run on separate hyperthreads in the same core because --threads-per-core is not used. The third task uses both threads of the second core. The allocated memory per cpu includes all threads:</p>  <pre><b>$ salloc -n3 --mem-per-cpu=100</b>
<b>salloc: Granted job allocation 17199</b>
<b>$ sacct -j $SLURM_JOB_ID -X -o jobid%7,reqtres%35,alloctres%35</b>
<b>  JobID                             ReqTRES                           AllocTRES</b>
<b>------- ----------------------------------- -----------------------------------</b>
<b>  17199     billing=3,cpu=3,mem=300M,node=1     billing=4,cpu=4,mem=400M,node=1</b>
    </pre> <p>In this second example, because of --threads-per-core=1, each task is allocated an entire core but is only able to use one thread per core. Allocated CPUs includes all threads on each core. However, allocated memory per cpu includes only the usable thread in each core.</p>  <pre><b>$ salloc -n3 --mem-per-cpu=100 --threads-per-core=1</b>
<b>salloc: Granted job allocation 17200</b>
<b>$ sacct -j $SLURM_JOB_ID -X -o jobid%7,reqtres%35,alloctres%35</b>
<b>  JobID                             ReqTRES                           AllocTRES</b>
<b>------- ----------------------------------- -----------------------------------</b>
<b>  17200     billing=3,cpu=3,mem=300M,node=1     billing=6,cpu=6,mem=300M,node=1</b>
    </pre> </dd>
</dl>
<dl> 
<dt><b>--mem-per-gpu</b>=&lt;<i>size</i>&gt;[<i>units</i>]</dt> 
<dd>Minimum memory required per allocated GPU. Default units are mebibytes. Different units can be specified using the suffix [K|M|G|T]. Default value is <b>DefMemPerGPU</b> and is available on both a global and per partition basis. If configured, the parameters can be seen using the <b>scontrol show config</b> and <b>scontrol show partition</b> commands. Also see <b>--mem</b>. The <b>--mem</b>, <b>--mem-per-cpu</b> and <b>--mem-per-gpu</b> options are mutually exclusive.</dd>
</dl>
<dl> 
<dt><b>--mem-update</b>=&lt;<i>margin</i>&gt;@&lt;<i>delay</i>&gt;</dt> 
<dd>Automatically reduce the job's memory limit after it has been running for the time specified by <i>delay</i>. The new limit is set to the job's current memory usage plus <i>margin</i> percent. The <i>margin</i> value is a percentage (e.g. 20 means 20% above current usage). The <i>delay</i> specifies how long after job start to sample memory usage and apply the reduction. Acceptable time formats for <i>delay</i> include &quot;minutes&quot;, &quot;minutes:seconds&quot;, &quot;hours:minutes:seconds&quot;, &quot;days-hours&quot;, &quot;days-hours:minutes&quot; and &quot;days-hours:minutes:seconds&quot;. The memory limit can only be reduced, never increased. If the calculated new limit is not lower than the current limit, no change is made. A floor of 10% of the original memory request is enforced to prevent reducing the limit to an unreasonably small value. The memory usage is measured as RSS (resident physical memory) only; swap usage is not included. When <b>ConstrainSwapSpace</b> is configured, the swap limit is also reduced proportionally with the memory limit. This option works with both <b>--mem</b> and <b>--mem-per-cpu</b> jobs. For <b>--mem-per-cpu</b> jobs, the new limit is applied as a per-node value, compared against the highest per-node allocation across all nodes. This is a one-shot operation: the reduction is applied at most once per job run. On job requeue, the auto-reduction may trigger again. This option requires <b>SlurmctldParameters=enable_stepmgr</b> and <b>JobAcctGatherType=jobacct_gather/cgroup</b> to be configured.</dd>
</dl>
<dl> 
<dt><b>--mincpus</b>=&lt;<i>n</i>&gt;</dt> 
<dd>Specify a minimum number of logical cpus/processors per node.</dd>
</dl>
<dl> 
<dt><b>--network</b>=&lt;<i>type</i>&gt;</dt> 
<dd>Specify information pertaining to the switch or network. The interpretation of <i>type</i> is system dependent. <p>The <b>network</b> option is available on systems with HPE Slingshot networks. It can be used to request a job VNI (to be used for communication between job steps in a job). It also can be used to override the default network resources allocated for the job step. Multiple values may be specified in a comma-separated list.</p> </dd>
</dl> <dl> 
<dt><b>tcs</b>=&lt;<i>class1</i>&gt;[:&lt;<i>class2</i>&gt;]...</dt> 
<dd>Set of traffic classes to configure for applications. Supported traffic classes are DEDICATED_ACCESS, LOW_LATENCY, BULK_DATA, and BEST_EFFORT. The traffic classes may also be specified as TC_DEDICATED_ACCESS, TC_LOW_LATENCY, TC_BULK_DATA, and TC_BEST_EFFORT.</dd>
</dl>
<dl> 
<dt><b>no_vni</b></dt> 
<dd>Don't allocate any VNIs for this job (even if multi-node).</dd>
</dl>
<dl> 
<dt><b>job_vni</b></dt> 
<dd>Allocate a job VNI for this job.</dd>
</dl>
<dl> 
<dt><b>single_node_vni</b></dt> 
<dd>Allocate a job VNI for this job, even if it is a single-node job.</dd>
</dl>
<dl> 
<dt><b>adjust_limits</b></dt> 
<dd>If set, slurmd will set an upper bound on network resource reservations by taking the per-NIC maximum resource quantity and subtracting the reserved or used values (whichever is higher) for any system network services; this is the default.</dd>
</dl>
<dl> 
<dt><b>no_adjust_limits</b></dt> 
<dd>If set, slurmd will calculate network resource reservations based only upon the per-resource configuration default and number of tasks in the application; it will not set an upper bound on those reservation requests based on resource usage of already-existing system network services. Setting this will mean more application launches could fail based on network resource exhaustion, but if the application absolutely needs a certain amount of resources to function, this option will ensure that.</dd>
</dl>
<dl> 
<dt><b>disable_rdzv_get</b></dt> 
<dd>Disable rendezvous gets in Slingshot NICs, which can improve performance for certain applications.</dd>
</dl>
<dl> 
<dt><b>nic_distribution_count</b>=&lt;<i>val</i>&gt;</dt> 
<dd>The number of NICs the user will evenly distribute their tasks over. Defaults to the number of NICs on each node.</dd>
</dl>
<dl> 
<dt><b>def_&lt;rsrc&gt;</b>=&lt;<i>val</i>&gt;</dt> 
<dd>Per-CPU reserved allocation for this resource.</dd>
</dl>
<dl> 
<dt><b>res_&lt;rsrc&gt;</b>=&lt;<i>val</i>&gt;</dt> 
<dd>Per-node reserved allocation for this resource. If set, overrides the per-CPU allocation.</dd>
</dl>
<dl> 
<dt><b>max_&lt;rsrc&gt;</b>=&lt;<i>val</i>&gt;</dt> 
<dd>Maximum per-node limit for this resource.</dd>
</dl>
<dl> 
<dt><b>depth</b>=&lt;<i>depth</i>&gt;</dt> 
<dd>Multiplier for per-CPU resource allocation. Default is the number of reserved CPUs on the node.</dd>
<dd> <p>The resources that may be requested are:</p> </dd></dl> <dl> 
<dt><b>txqs</b></dt> 
<dd>Transmit command queues. The default is 2 per-CPU, maximum 1024 per-node.</dd>
</dl>
<dl> 
<dt><b>tgqs</b></dt> 
<dd>Target command queues. The default is 1 per-CPU, maximum 512 per-node.</dd>
</dl>
<dl> 
<dt><b>eqs</b></dt> 
<dd>Event queues. The default is 2 per-CPU, maximum 2047 per-node.</dd>
</dl>
<dl> 
<dt><b>cts</b></dt> 
<dd>Counters. The default is 1 per-CPU, maximum 2047 per-node.</dd>
</dl>
<dl> 
<dt><b>tles</b></dt> 
<dd>Trigger list entries. The default is 1 per-CPU, maximum 2048 per-node.</dd>
</dl>
<dl> 
<dt><b>ptes</b></dt> 
<dd>Portable table entries. The default is 6 per-CPU, maximum 2048 per-node.</dd>
</dl>
<dl> 
<dt><b>les</b></dt> 
<dd>List entries. The default is 16 per-CPU, maximum 16384 per-node.</dd>
</dl>
<dl> 
<dt><b>acs</b></dt> 
<dd>Addressing contexts. The default is 2 per-CPU, maximum 1022 per-node.</dd>
<dd> <p>On systems configured with <b>SwitchType=switch/nvidia_imex</b>, the following options are supported:</p> </dd></dl> <dl> 
<dt><b>unique-channel-per-segment</b></dt> 
<dd>Instead of one channel for the entire job, allocate one channel per segment in the job. This only takes effect when <b>topology/block</b> is configured.</dd>
</dl>
<dl> 
<dt><b>--nice</b>[=<i>adjustment</i>]</dt> 
<dd>Run the job with an adjusted scheduling priority within Slurm. With no adjustment value the scheduling priority is decreased by 100. A negative nice value increases the priority, otherwise decreases it. The adjustment range is +/- 2147483645. Only privileged users can specify a negative adjustment.</dd>
</dl>
<dl> 
<dt><b>-k</b>, <b>--no-kill</b>[=off]</dt> 
<dd>Do not automatically terminate a job if one of the nodes it has been allocated fails. The user will assume the responsibilities for fault-tolerance should a node fail. The job allocation will not be revoked so the user may launch new job steps on the remaining nodes in their allocation. This option does not set the <b>SLURM_NO_KILL</b> environment variable. Therefore, when a node fails, steps running on that node will be killed unless the <b>SLURM_NO_KILL</b> environment variable was explicitly set or srun calls within the job allocation explicitly requested --no-kill. <p>Specify an optional argument of &quot;off&quot; to disable the effect of the <b>SBATCH_NO_KILL</b> environment variable.</p> <p>By default Slurm terminates the entire job allocation if any node fails in its range of allocated nodes.</p> </dd>
</dl>
<dl> 
<dt><b>--no-requeue</b></dt> 
<dd>Specifies that the batch job should never be requeued under any circumstances (see note below). Setting this option will prevent system administrators from being able to restart the job (for example, after a scheduled downtime), recover from a node failure, or be requeued upon preemption by a higher priority job. When a job is requeued, the batch script is initiated from its beginning. Also see the <b>--requeue</b> option. The <i>JobRequeue</i> configuration parameter controls the default behavior on the cluster. <p><b>NOTE</b>: <b>ForceRequeueOnFail</b> if set as an option to the PrologFlags parameter in slurm.conf can override this setting.</p> </dd>
</dl>
<dl> 
<dt><b>-F</b>, <b>--nodefile</b>=&lt;<i>node_file</i>&gt;</dt> 
<dd>Much like <b>--nodelist</b>, but the list is contained in a file of name <i>node file</i>. The node names of the list may also span multiple lines in the file. Duplicate node names in the file will be ignored. The order of the node names in the list is not important; the node names will be sorted by Slurm.</dd>
</dl>
<dl> 
<dt><b>-w</b>, <b>--nodelist</b>=&lt;<i>node_name_list</i>&gt;</dt> 
<dd>Request a specific list of nodes. The job will contain as many of these nodes as possible based on the resource requirements, delaying execution as needed to wait for resources to become available. <p>If you specify a minimum node or processor count larger than can be satisfied by the supplied node list, additional resources will be allocated on other nodes as needed (unless <b>--segment</b> is also used). Conversely, a lower node or processor count may only require a subset of the supplied node list.</p> <p>The list may be specified as a comma-separated list of nodes, a range of nodes (e.g. node[1-5,7,...]), or a filename. The nodes list will be assumed to be a filename if it contains a &quot;/&quot; character. Duplicate node names in the list will be ignored. The order of the node names in the list is not important; the node names will be sorted by Slurm.</p> </dd>
</dl>
<dl> 
<dt><b>-N</b>, <b>--nodes</b>=&lt;<i>minnodes</i>&gt;[-<i>maxnodes</i>]|&lt;<i>size_string</i>&gt;</dt> 
<dd>Request that a minimum of <i>minnodes</i> nodes be allocated to this job. A maximum node count may also be specified with <i>maxnodes</i>. If only one number is specified, this is used as both the minimum and maximum node count. Node count can be also specified as size_string. The size_string specification identifies what nodes values should be used. Multiple values may be specified using a comma separated list or with a step function by suffix containing a colon and number values with a &quot;-&quot; separator. For example, &quot;--nodes=1-15:4&quot; is equivalent to &quot;--nodes=1,5,9,13&quot;. The partition's node limits supersede those of the job. If a job's node limits are outside of the range permitted for its associated partition, the job will be left in a PENDING state. This permits possible execution at a later time, when the partition limit is changed. If a job node limit exceeds the number of nodes configured in the partition, the job will be rejected. Note that the environment variable <b>SLURM_JOB_NUM_NODES</b> will be set to the count of nodes actually allocated to the job. See the <b>ENVIRONMENT VARIABLES </b> section for more information. If <b>-N</b> is not specified, the default behavior is to allocate enough nodes to satisfy the requested resources as expressed by per-job specification options, e.g. <b>-n</b>, <b>-c</b> and <b>--gpus</b>. The job will be allocated as many nodes as possible within the range specified and without delaying the initiation of the job. The node count specification may include a numeric value followed by a suffix of &quot;k&quot; (multiplies numeric value by 1,024) or &quot;m&quot; (multiplies numeric value by 1,048,576). <p><b>NOTE</b>: This option cannot be used in with arbitrary distribution.</p> </dd>
</dl>
<dl> 
<dt><b>-n</b>, <b>--ntasks</b>=&lt;<i>number</i>&gt;</dt> 
<dd>sbatch does not launch tasks, it requests an allocation of resources and submits a batch script. This option advises the Slurm controller that job steps run within the allocation will launch a maximum of <i>number</i> tasks and to provide for sufficient resources. The default is one task per node, but note that the <b>--cpus-per-task</b> option will change this default.</dd>
</dl>
<dl> 
<dt><b>--ntasks-per-core</b>=&lt;<i>ntasks</i>&gt;</dt> 
<dd>Request the maximum <i>ntasks</i> be invoked on each core. Meant to be used with the <b>--ntasks</b> option. Related to <b>--ntasks-per-node</b> except at the core level instead of the node level. This option will be inherited by srun. Slurm may allocate more cpus than what was requested in order to respect this option. <br/> <b>NOTE</b>: This option is not supported when using <i>SelectType=select/linear</i>. This value can not be greater than <b>--threads-per-core</b>.</dd>
</dl>
<dl> 
<dt><b>--ntasks-per-gpu</b>=&lt;<i>ntasks</i>&gt;</dt> 
<dd>Request that there are <i>ntasks</i> tasks invoked for every GPU. This option can work in two ways: 1) either specify <b>--ntasks</b> in addition, in which case a type-less GPU specification will be automatically determined to satisfy <b>--ntasks-per-gpu</b>, or 2) specify the GPUs wanted (e.g. via <b>--gpus</b> or <b>--gres</b>) without specifying <b>--ntasks</b>, and the total task count will be automatically determined. The number of CPUs needed will be automatically increased if necessary to allow for any calculated task count. This option will implicitly set <b>--tres-bind=gres/gpu:single:&lt;ntasks&gt;</b>, but that can be overridden with an explicit <b>--tres-bind=gres/gpu</b> specification. This option is not compatible with a node range (i.e. -N&lt;<i>minnodes</i>-<i>maxnodes</i>&gt;). This option is not compatible with <b>--gpus-per-task</b>, <b>--gpus-per-socket</b>, or <b>--ntasks-per-node</b>. This option is not supported unless <i>SelectType=cons_tres</i> is configured (either directly or indirectly on Cray systems).</dd>
</dl>
<dl> 
<dt><b>--ntasks-per-node</b>=&lt;<i>ntasks</i>&gt;</dt> 
<dd>Request that <i>ntasks</i> be invoked on each node. If used with the <b>--ntasks</b> option, the <b>--ntasks</b> option will take precedence and the <b>--ntasks-per-node</b> will be treated as a <i>maximum</i> count of tasks per node. Meant to be used with the <b>--nodes</b> option. This is related to <b>--cpus-per-task</b>=<i>ncpus</i>, but does not require knowledge of the actual number of cpus on each node. In some cases, it is more convenient to be able to request that no more than a specific number of tasks be invoked on each node. Examples of this include submitting a hybrid MPI/OpenMP app where only one MPI &quot;task/rank&quot; should be assigned to each node while allowing the OpenMP portion to utilize all of the parallelism present in the node, or submitting a single setup/cleanup/monitoring job to each node of a pre-existing allocation as one step in a larger job script.</dd>
</dl>
<dl> 
<dt><b>--ntasks-per-socket</b>=&lt;<i>ntasks</i>&gt;</dt> 
<dd>Request the maximum <i>ntasks</i> be invoked on each socket. Meant to be used with the <b>--ntasks</b> option. Related to <b>--ntasks-per-node</b> except at the socket level instead of the node level. <b>NOTE</b>: This option is not supported when using <i>SelectType=select/linear</i>.</dd>
</dl>
<dl> 
<dt><b>--oom-kill-step</b>[={0|1}]</dt> 
<dd>Whether to kill the entire step if an OOM event is detected in any task of a step. This overwrites the &quot;OOMKillStep&quot; setting in TaskPluginParam from slurm.conf. When unset it will use the setting in slurm.conf. When set, a value of &quot;0&quot; will disable killing the entire step, while a value of &quot;1&quot; will enable it. This applies to the entire allocation except for the external step. Default is &quot;1&quot; (enabled) when the option is found with no value.</dd>
</dl>
<dl> 
<dt><b>--open-mode</b>={append|truncate}</dt> 
<dd>Open the output and error files using append or truncate mode as specified. The default value is specified by the system configuration parameter <i>JobFileAppend</i>.</dd>
</dl>
<dl> 
<dt><b>-o</b>, <b>--output</b>=&lt;<i>filename_pattern</i>&gt;</dt> 
<dd>Instruct Slurm to connect the batch script's standard output directly to the file name specified in the &quot;<i>filename pattern</i>&quot;. By default both standard output and standard error are directed to the same file. For job arrays, the default file name is &quot;slurm-%A_%a.out&quot;, &quot;%A&quot; is replaced by the job ID and &quot;%a&quot; with the array index. For other jobs, the default file name is &quot;slurm-%j.out&quot;, where the &quot;%j&quot; is replaced by the job ID. See the <b>filename pattern</b> section below for filename specification options.</dd>
</dl>
<dl> 
<dt><b>-O</b>, <b>--overcommit</b></dt> 
<dd>Overcommit resources. <p>When applied to a job allocation (not including jobs requesting exclusive access to the nodes) the resources are allocated as if only one task per node is requested. This means that the requested number of cpus per task (<b>-c</b>, <b>--cpus-per-task</b>) are allocated per node rather than being multiplied by the number of tasks. Options used to specify the number of tasks per node, socket, core, etc. are ignored.</p> <p>When applied to job step allocations (the <b>srun</b> command when executed within an existing job allocation), this option can be used to launch more than one task per CPU. Normally, <b>srun</b> will not allocate more than one process per CPU. By specifying <b>--overcommit</b> you are explicitly allowing more than one process per CPU. However no more than <b>MAX_TASKS_PER_NODE</b> tasks are permitted to execute per node. <b>NOTE</b>: <b>MAX_TASKS_PER_NODE</b> is defined in the file <i>slurm.h</i> and is not a variable, it is set at Slurm build time.</p> </dd>
</dl>
<dl> 
<dt><b>-s</b>, <b>--oversubscribe</b></dt> 
<dd>The job allocation can over-subscribe resources with other running jobs. The resources to be over-subscribed can be nodes, sockets, cores, and/or hyperthreads depending upon configuration. The default over-subscribe behavior depends on system configuration and the partition's <b>OverSubscribe</b> option takes precedence over the job's option. This option may result in the allocation being granted sooner than if the --oversubscribe option was not set and allow higher system utilization, but application performance will likely suffer due to competition for resources. Also see the --exclusive option. <p><b>NOTE</b>: This option is mutually exclusive with <b>--exclusive</b>.</p> </dd>
</dl>
<dl> 
<dt><b>--parsable</b></dt> 
<dd>Outputs only the job ID number and the cluster name if present. The values are separated by a semicolon. Errors will still be displayed. Note that <b>--quiet</b> suppresses the job ID along with the other informational messages.</dd>
</dl>
<dl> 
<dt><b>-p</b>, <b>--partition</b>=&lt;<i>partition_names</i>&gt;</dt> 
<dd>Request a specific partition for the resource allocation. If not specified, the default behavior is to allow the slurm controller to select the default partition as designated by the system administrator. If the job can use more than one partition, specify their names in a comma separate list and the one offering earliest initiation will be used with no regard given to the partition name ordering (although higher priority partitions will be considered first). When the job is initiated, the name of the partition used will be placed first in the job record partition string.</dd>
</dl>
<dl> 
<dt><b>--prefer</b>=&lt;<i>list</i>&gt;</dt> 
<dd>Nodes can have <b>features</b> assigned to them by the Slurm administrator. Users can specify which of these <b>features</b> are desired but not required by their job using the prefer option. This option operates independently from <b>--constraint</b> and will override whatever is set there if possible. When scheduling, the features in <b>--prefer</b> are tried first. If a node set isn't available with those features then <b>--constraint</b> is attempted. See <b>--constraint</b> for more information, this option behaves the same way.  </dd> 
<dt><b>--priority</b>=&lt;<i>value</i>&gt;</dt> 
<dd>Request a specific job priority. May be subject to configuration specific constraints. <i>value</i> should either be a numeric value or &quot;TOP&quot; (for highest possible value). Only Slurm operators and administrators can set the priority of a job.</dd>
</dl>
<dl> 
<dt><b>--profile</b>={all|none|&lt;<i>type</i>&gt;[,&lt;<i>type</i>&gt;...]}</dt> 
<dd>Enables detailed data collection by the acct_gather_profile plugin. Detailed data are typically time-series that are stored in an HDF5 file for the job or an InfluxDB database depending on the configured plugin.</dd>
</dl> <dl> 
<dt><b>All</b></dt> 
<dd>All data types are collected. (Cannot be combined with other values.)</dd>
</dl>
<dl> 
<dt><b>None</b></dt> 
<dd>No data types are collected. This is the default. <br/> (Cannot be combined with other values.)</dd>
<dd> <p>Valid <i>type</i> values are:</p> </dd></dl> <dl> 
<dt><b>Energy</b></dt> 
<dd>Energy data is collected.</dd>
</dl>
<dl> 
<dt><b>Task</b></dt> 
<dd>Task (I/O, Memory, ...) data is collected.</dd>
</dl>
<dl> 
<dt><b>Lustre</b></dt> 
<dd>Lustre data is collected.</dd>
</dl>
<dl> 
<dt><b>Network</b></dt> 
<dd>Network (InfiniBand) data is collected.</dd>
</dl>
<dl> 
<dt><b>--propagate</b>[=<i>rlimit</i>[,<i>rlimit</i>...]]</dt> 
<dd>Allows users to specify which of the modifiable (soft) resource limits to propagate to the compute nodes and apply to their jobs. If no <i>rlimit</i> is specified, then all resource limits will be propagated. The following rlimit names are supported by Slurm (although some options may not be supported on some systems):</dd>
</dl> <dl> 
<dt><b>ALL</b></dt> 
<dd>All limits listed below (default)</dd>
</dl>
<dl> 
<dt><b>NONE</b></dt> 
<dd>No limits listed below</dd>
</dl>
<dl> 
<dt><b>AS</b></dt> 
<dd>The maximum address space (virtual memory) for a process.</dd>
</dl>
<dl> 
<dt><b>CORE</b></dt> 
<dd>The maximum size of core file</dd>
</dl>
<dl> 
<dt><b>CPU</b></dt> 
<dd>The maximum amount of CPU time</dd>
</dl>
<dl> 
<dt><b>DATA</b></dt> 
<dd>The maximum size of a process's data segment</dd>
</dl>
<dl> 
<dt><b>FSIZE</b></dt> 
<dd>The maximum size of files created. Note that if the user sets FSIZE to less than the current size of the slurmd.log, job launches will fail with a 'File size limit exceeded' error.</dd>
</dl>
<dl> 
<dt><b>MEMLOCK</b></dt> 
<dd>The maximum size that may be locked into memory</dd>
</dl>
<dl> 
<dt><b>NOFILE</b></dt> 
<dd>The maximum number of open files</dd>
</dl>
<dl> 
<dt><b>NPROC</b></dt> 
<dd>The maximum number of processes available</dd>
</dl>
<dl> 
<dt><b>RSS</b></dt> 
<dd>The maximum resident set size. Note that this only has effect with Linux kernels 2.4.30 or older or BSD.</dd>
</dl>
<dl> 
<dt><b>STACK</b></dt> 
<dd>The maximum stack size</dd>
</dl>
<dl> 
<dt><b>-q</b>, <b>--qos</b>=&lt;<i>qos</i>&gt;</dt> 
<dd>Request a quality of service for the job, or comma separated list of QOS. If requesting a list it will be ordered based on the priority of the QOS given with the first being the highest priority. QOS values can be defined for each user/cluster/account association in the Slurm database. Users will be limited to their association's defined set of qos's when the Slurm configuration parameter, AccountingStorageEnforce, includes &quot;qos&quot; in its definition.</dd>
</dl>
<dl> 
<dt><b>-Q</b>, <b>--quiet</b></dt> 
<dd>Suppress informational messages from sbatch such as Job ID. Only errors will still be displayed.</dd>
</dl>
<dl> 
<dt><b>--reboot</b></dt> 
<dd>Force the allocated nodes to reboot before starting the job. This is only supported with some system configurations and will otherwise be silently ignored. Only root, <i>SlurmUser</i> or admins can reboot nodes.</dd>
</dl>
<dl> 
<dt><b>--requeue</b>[=<i>expedite</i>]</dt> 
<dd>Specifies that the batch job should be eligible for requeuing. The job may be requeued explicitly by a system administrator, after node failure, or upon preemption by a higher priority job. When a job is requeued, the batch script is initiated from its beginning with the same job ID. Also see the <b>--no-requeue</b> option. The <i>JobRequeue</i> configuration parameter controls the default behavior on the cluster. <p>The optional <b>expedite</b> parameter will request that the job be immediately eligible to start again, and be scheduled with the highest possible priority. This will only happen if expedited requeues are allowed globally with the <b>SlurmctldParameters=enable_expedited_requeue</b> in <i>slurm.conf</i>.</p> </dd>
</dl>
<dl> 
<dt><b>--reservation</b>=&lt;<i>reservation_names</i>&gt;</dt> 
<dd>Allocate resources for the job from the named reservation. If the job can use more than one reservation, specify their names in a comma separate list and the one offering earliest initiation. Each reservation will be considered in the order it was requested. All reservations will be listed in scontrol/squeue through the life of the job. In accounting the first reservation will be seen and after the job starts the reservation used will replace it.</dd>
</dl>
<dl> 
<dt><b>--resources</b>=&lt;<i>resource_names</i>&gt;</dt> 
<dd>Specification of hierarchical resources which must be allocated to this job. Resources names can be followed by a colon and count (the default count is one). Multiple resources in Mode 1 and Mode 2 can be requested in a comma separated list but only one of Mode 3 can be requested. For example, &quot;--resources=flat:2,natural:1&quot;. <p>See <i>https://slurm.schedmd.com/hres.html</i> for more information on use of Hierarchical Resource with Slurm.</p> </dd>
</dl>
<dl> 
<dt><b>--resv-ports</b>[=<i>count</i>]</dt> 
<dd>Reserve communication ports for this job. Users can specify the number of port they want to reserve. The parameter MpiParams=ports=12000-12999 must be specified in <i>slurm.conf</i>. If the number of reserved ports is zero then no ports are reserved. Used for native Cray's PMI only. This option can only be used if the slurmstepd step management is enabled. See <b>--stepmgr</b>.</dd>
</dl>
<dl> 
<dt><b>--segment</b>=&lt;<i>segment_size</i>&gt;</dt> 
<dd>When a block or ring topology is used, this defines the size of the segments that will be used to create the job allocation. No requirement would be placed on all segments for a job needing to be placed within the same higher-level block. <p><b>NOTE</b>: If the requested node count (<b>--nodes</b>) is larger than the requested segment size, it must also be evenly divisible by the segment size. If all nodes fit within a single segment, this option has no effect.</p> <p><b>NOTE</b>: When used in conjunction with <b>--nodelist=&lt;node_list&gt;</b>: The requested node count must be less than or equal to the total number of unique nodes specified in the <b>--nodelist</b> argument. Requesting more nodes than available unique nodes in the provided <b>--nodelist</b> will result in the job being rejected by slurmctld.</p> </dd>
</dl>
<dl> 
<dt><b>--signal</b>=[{R|B}:]&lt;<i>sig_num</i>&gt;[@<i>sig_time</i>]</dt> 
<dd>When a job is within <i>sig_time</i> seconds of its end time, send it the signal <i>sig_num</i>. Due to the resolution of event handling by Slurm, the signal may be sent up to 60 seconds earlier than specified. <i>sig_num</i> may either be a signal number or name (e.g. &quot;10&quot; or &quot;USR1&quot;). <i>sig_time</i> must have an integer value between 0 and 65535. By default, no signal is sent before the job's end time. If a <i>sig_num</i> is specified without any <i>sig_time</i>, the default time will be 60 seconds. Use the &quot;B:&quot; option to signal only the batch shell, none of the other processes will be signaled. By default all job steps will be signaled, but not the batch shell itself. Use the &quot;R:&quot; option to allow this job to overlap with a reservation with MaxStartDelay set. If the &quot;R:&quot; option is used, preemption must be enabled on the system, and if the job is preempted it will be requeued if allowed otherwise the job will be canceled. To have the signal sent at preemption time see the <b>send_user_signal</b> <b>PreemptParameter</b>.</dd>
</dl>
<dl> 
<dt><b>--sockets-per-node</b>=&lt;<i>sockets</i>&gt;</dt> 
<dd>Restrict node selection to nodes with at least the specified number of sockets. See additional information under <b>-B</b> option above when task/affinity plugin is enabled. <br/> <b>NOTE</b>: This option may implicitly set the number of tasks (if <b>-n</b> was not specified) as one task per requested thread.</dd>
</dl>
<dl> 
<dt><b>--spread-job</b></dt> 
<dd>Spread the job allocation over as many nodes as possible and attempt to evenly distribute tasks across the allocated nodes. This option disables the topology/tree plugin.</dd>
</dl>
<dl> 
<dt><b>--spread-segments</b></dt> 
<dd>Prevent nodes within the same base block from being allocated to separate segments within the same block. <p><b>NOTE</b>: This option will only work with the <b>topology/block</b> plugin.</p> </dd>
</dl>
<dl> 
<dt><b>--stepmgr</b></dt> 
<dd>Enable slurmstepd step management per-job if it isn't enabled system wide. This enables job steps to be managed by a single extern slurmstepd associated with the job to manage steps. This is beneficial for jobs that submit many steps inside their allocations. <b>PrologFlags=contain</b> must be set.</dd>
</dl>
<dl> 
<dt><b>--switches</b>=&lt;<i>count</i>&gt;[@<i>max-time</i>]</dt> 
<dd>When a tree topology is used, this defines the maximum count of leaf switches desired for the job allocation and optionally the maximum time to wait for that number of switches. If Slurm finds an allocation containing more switches than the count specified, the job remains pending until it either finds an allocation with desired switch count or the time limit expires. It there is no switch count limit, there is no delay in starting the job. Acceptable time formats include &quot;minutes&quot;, &quot;minutes:seconds&quot;, &quot;hours:minutes:seconds&quot;, &quot;days-hours&quot;, &quot;days-hours:minutes&quot; and &quot;days-hours:minutes:seconds&quot;. The job's maximum time delay may be limited by the system administrator using the <b>SchedulerParameters</b> configuration parameter with the <b>max_switch_wait</b> parameter option. On a dragonfly network the only switch count supported is 1 since communication performance will be highest when a job is allocate resources on one leaf switch or more than 2 leaf switches. The default max-time is the max_switch_wait SchedulerParameters.</dd>
</dl>
<dl> 
<dt><b>--test-only</b></dt> 
<dd>Validate the batch script and return an estimate of when a job would be scheduled to run given the current job queue and all the other arguments specifying the job requirements. No job is actually submitted.</dd>
</dl>
<dl> 
<dt><b>--thread-spec</b>=&lt;<i>num</i>&gt;</dt> 
<dd>Count of specialized threads per node reserved by the job for system operations and not used by the application. The application will not use these threads, but will be charged for their allocation. This option can not be used with the <b>--core-spec</b> option. <p><b>NOTE</b>: Explicitly setting a job's specialized thread value implicitly sets its --exclusive option, reserving entire nodes for the job.</p> </dd>
</dl>
<dl> 
<dt><b>--threads-per-core</b>=&lt;<i>threads</i>&gt;</dt> 
<dd>Restrict node selection to nodes with at least the specified number of threads per core. In task layout, use the specified maximum number of threads per core. <b>NOTE</b>: &quot;Threads&quot; refers to the number of processing units on each core rather than the number of application tasks to be launched per core. See additional information under <b>-B</b> option above when task/affinity plugin is enabled. <br/> <b>NOTE</b>: This option may implicitly set the number of tasks (if <b>-n</b> was not specified) as one task per requested thread.</dd>
</dl>
<dl> 
<dt><b>-t</b>, <b>--time</b>=&lt;<i>time</i>&gt;</dt> 
<dd>Set a limit on the total run time of the job allocation. If the requested time limit exceeds the partition's time limit, the job will be left in a PENDING state (possibly indefinitely). The default time limit is the partition's default time limit. When the time limit is reached, each task in each job step is sent SIGTERM followed by SIGKILL. The interval between signals is specified by the Slurm configuration parameter <b>KillWait</b>. The <b>OverTimeLimit</b> configuration parameter may permit the job to run longer than scheduled. Time resolution is one minute and second values are rounded up to the next minute. <p>A time limit of zero requests that no time limit be imposed. Acceptable time formats include &quot;minutes&quot;, &quot;minutes:seconds&quot;, &quot;hours:minutes:seconds&quot;, &quot;days-hours&quot;, &quot;days-hours:minutes&quot; and &quot;days-hours:minutes:seconds&quot;.</p> </dd>
</dl>
<dl> 
<dt><b>--time-min</b>=&lt;<i>time</i>&gt;</dt> 
<dd>Set a minimum time limit on the job allocation. If specified, the job may have its <b>--time</b> limit lowered to a value no lower than <b>--time-min</b> if doing so permits the job to begin execution earlier than otherwise possible. The job's time limit will not be changed after the job is allocated resources. This is performed by a backfill scheduling algorithm to allocate resources otherwise reserved for higher priority jobs. Acceptable time formats include &quot;minutes&quot;, &quot;minutes:seconds&quot;, &quot;hours:minutes:seconds&quot;, &quot;days-hours&quot;, &quot;days-hours:minutes&quot; and &quot;days-hours:minutes:seconds&quot;.</dd>
</dl>
<dl> 
<dt><b>--tmp</b>=&lt;<i>size</i>&gt;[<i>units</i>]</dt> 
<dd>Specify a minimum amount of temporary disk space per node. Default units are mebibytes. Different units can be specified using the suffix [K|M|G|T].</dd>
</dl>
<dl> 
<dt><b>--tres-bind</b>=&lt;<i>tres</i>&gt;:[verbose,]&lt;<i>type</i>&gt;[+&lt;<i>tres</i>&gt;:</dt> 
<dd>[verbose,]&lt;<i>type</i>&gt;...] Specify a list of tres with their task binding options. Currently gres are the only supported tres for this options. Specify gres as &quot;gres/&lt;gres_name&gt;&quot; (e.g. gres/gpu) <p>Example: --tres-bind=gres/gpu:verbose,map:0,1,2,3+gres/nic:closest</p> <p>By default, most tres are not bound to individual tasks</p> <p>Supported binding <i>type</i> options for <b>gres</b>:</p> </dd>
</dl> <dl> 
<dt><b>closest</b></dt> 
<dd>Bind each task to the gres(s) which are closest. In a NUMA environment, each task may be bound to more than one gres (i.e. all gres in that NUMA environment).</dd>
</dl>
<dl> 
<dt><b>map:&lt;list&gt;</b></dt> 
<dd>Bind by setting gres masks on tasks (or ranks) as specified where &lt;list&gt; is &lt;gres_id_for_task_0&gt;,&lt;gres_id_for_task_1&gt;,... gres IDs are interpreted as decimal values. If the number of tasks (or ranks) exceeds the number of elements in this list, elements in the list will be reused as needed starting from the beginning of the list. To simplify support for large task counts, the lists may follow a map with an asterisk and repetition count. For example &quot;map:0*4,1*4&quot;. If the task/cgroup plugin is used and ConstrainDevices is set in cgroup.conf, then the gres IDs are zero-based indexes relative to the gress allocated to the job (e.g. the first gres is 0, even if the global ID is 3). Otherwise, the gres IDs are global IDs, and all gres on each node in the job should be allocated for predictable binding results.</dd>
</dl>
<dl> 
<dt><b>mask:&lt;list&gt;</b></dt> 
<dd>Bind by setting gres masks on tasks (or ranks) as specified where &lt;list&gt; is &lt;gres_mask_for_task_0&gt;,&lt;gres_mask_for_task_1&gt;,... The mapping is specified for a node and identical mapping is applied to the tasks on every node (i.e. the lowest task ID on each node is mapped to the first mask specified in the list, etc.). gres masks are always interpreted as hexadecimal values but can be preceded with an optional '0x'. To simplify support for large task counts, the lists may follow a map with an asterisk and repetition count. For example &quot;mask:0x0f*4,0xf0*4&quot;. If the task/cgroup plugin is used and ConstrainDevices is set in cgroup.conf, then the gres IDs are zero-based indexes relative to the gres allocated to the job (e.g. the first gres is 0, even if the global ID is 3). Otherwise, the gres IDs are global IDs, and all gres on each node in the job should be allocated for predictable binding results.</dd>
</dl>
<dl> 
<dt><b>none</b></dt> 
<dd>Do not bind tasks to this gres (turns off implicit binding from --tres-per-task and --gpus-per-task).</dd>
</dl>
<dl> 
<dt><b>per_task:&lt;gres_per_task&gt;</b></dt> 
<dd>Each task will be bound to the number of gres specified in <i>&lt;gres_per_task&gt;</i>. Tasks are preferentially assigned gres with affinity to cores in their allocation like in <i>closest</i>, though they will take any gres if they are unavailable. If no affinity exists, the first task will be assigned the first x number of gres on the node etc. Shared gres will prefer to bind one sharing device per task if possible.</dd>
</dl>
<dl> 
<dt><b>single:&lt;tasks_per_gres&gt;</b></dt> 
<dd>Like <i>closest</i>, except that each task can only be bound to a single gres, even when it can be bound to multiple gres that are equally close. The gres to bind to is determined by <i>&lt;tasks_per_gres&gt;</i>, where the first <i>&lt;tasks_per_gres&gt;</i> tasks are bound to the first gres available, the second <i>&lt;tasks_per_gres&gt;</i> tasks are bound to the second gres available, etc. This is basically a block distribution of tasks onto available gres, where the available gres are determined by the socket affinity of the task and the socket affinity of the gres as specified in gres.conf's <i>Cores</i> parameter.</dd>
<dd> <p><b>NOTE</b>: Shared gres binding is currently limited to per_task or none</p> </dd></dl>
<dl> 
<dt><b>--tres-per-task</b>=&lt;<i>list</i>&gt;</dt> 
<dd>Specifies a comma-delimited list of trackable resources required for the job on each task to be spawned in the job's resource allocation. The format for each entry in the list is &quot;trestype[/tresname]=count&quot;. The <i>trestype</i> is the type of trackable resource requested (e.g. cpu, gres, license, etc). The <i>tresname</i> is the name of the trackable resource, as can be seen with <i>sacctmgr show tres</i>. This is required when it exists for tres types such as gres, license, etc. (e.g. gpu, gpu:a100). In order to request a license with this option, the license(s) must be defined in the <b>AccountingStorageTRES</b> parameter of slurm.conf. The <i>count</i> is the number of those resources. <br/> The count can have a suffix of <br/> &quot;k&quot; or &quot;K&quot; (multiple of 1024), <br/> &quot;m&quot; or &quot;M&quot; (multiple of 1024 x 1024), <br/> &quot;g&quot; or &quot;G&quot; (multiple of 1024 x 1024 x 1024), <br/> &quot;t&quot; or &quot;T&quot; (multiple of 1024 x 1024 x 1024 x 1024), <br/> &quot;p&quot; or &quot;P&quot; (multiple of 1024 x 1024 x 1024 x 1024 x 1024). <br/> Examples: <pre>--tres-per-task=cpu=4
--tres-per-task=cpu=8,license/ansys=1
--tres-per-task=gres/gpu=1
--tres-per-task=gres/gpu:a100=2</pre> The specified resources will be allocated to the job on each node. The available trackable resources are configurable by the system administrator. <br/> <b>NOTE</b>: This option with gres/gpu or gres/shard will implicitly set --tres-bind=gres/[gpu|shard]:per_task:&lt;tres_per_task&gt;, or if multiple gpu types are specified --tres-bind=gres/gpu:per_task:&lt;gpus_per_task_type_sum&gt;. This can be overridden with an explicit --tres-bind specification. <br/> <b>NOTE</b>: Invalid TRES for --tres-per-task include bb,billing,energy,fs,mem,node,pages,vmem.</dd>
</dl>
<dl> 
<dt><b>--uid</b>=&lt;<i>user</i>&gt;</dt> 
<dd>Attempt to submit and/or run a job as <i>user</i> instead of the invoking user id. The invoking user's credentials will be used to check access permissions for the target partition. User root may use this option to run jobs as a normal user in a RootOnly partition for example. If run as root, <b>sbatch</b> will drop its permissions to the uid specified after node allocation is successful. <i>user</i> may be the user name or numerical user ID. <br/> <b>NOTE</b>: The <b>--uid</b> argument is deprecated and will be removed in a future release.</dd>
</dl>
<dl> 
<dt><b>--usage</b></dt> 
<dd>Display brief help message and exit.</dd>
</dl>
<dl> 
<dt><b>--use-min-nodes</b></dt> 
<dd>If a range of node counts is given, prefer the smaller count.</dd>
</dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase the verbosity of sbatch's informational messages. Multiple <b>-v</b>'s will further increase sbatch's verbosity. By default only errors will be displayed.</dd>
</dl>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information and exit.</dd>
</dl>
<dl> 
<dt><b>-W</b>, <b>--wait</b></dt> 
<dd>Do not exit until the submitted job terminates. The exit code of the sbatch command will be the same as the exit code of the submitted job. If the job terminated due to a signal rather than a normal exit, the exit code will be set to 1. In the case of a job array, the exit code recorded will be the highest value for any task in the job array.</dd>
</dl>
<dl> 
<dt><b>--wait-all-nodes</b>=&lt;<i>value</i>&gt;</dt> 
<dd>Controls when the execution of the command begins. By default the job will begin execution as soon as the allocation is made.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Begin execution as soon as allocation can be made. Do not wait for all nodes to be ready for use (i.e. booted).</dd>
</dl>
<dl> 
<dt>1</dt> 
<dd>Do not begin execution until all nodes are ready for use.</dd>
</dl>
<dl> 
<dt><b>--wckey</b>=&lt;<i>wckey</i>&gt;</dt> 
<dd>Specify wckey to be used with job. If TrackWCKey=no (default) in the slurm.conf this value is ignored.</dd>
</dl>
<dl> 
<dt><b>--wrap</b>=&lt;<i>command_string</i>&gt;</dt> 
<dd>Sbatch will wrap the specified command string in a simple &quot;sh&quot; shell script, and submit that script to the slurm controller. When --wrap is used, a script name and arguments may not be specified on the command line; instead the sbatch-generated wrapper script is used.</dd>
</dl> <h2>FILENAME PATTERN</h2>
<p><b>sbatch</b> allows for a filename pattern to contain one or more replacement symbols, which are a percent sign &quot;%&quot; followed by a letter (e.g. %j).</p>

<dl> 
<dt><b>\\</b></dt> 
<dd>Do not process any of the replacement symbols.</dd>
</dl>
<dl> 
<dt><b>%%</b></dt> 
<dd>The character &quot;%&quot;.</dd>
</dl>
<dl> 
<dt><b>%A</b></dt> 
<dd>Job array's master job allocation number.</dd>
</dl>
<dl> 
<dt><b>%a</b></dt> 
<dd>Job array ID (index) number.</dd>
</dl>
<dl> 
<dt><b>%b</b></dt> 
<dd>Job array ID (index) number modulo 10.</dd>
</dl>
<dl> 
<dt><b>%J</b></dt> 
<dd>jobid.stepid of the running job (e.g. &quot;128.0&quot;). The stepid is only expanded for regular steps, not for special steps like &quot;batch&quot; or &quot;extern&quot;.</dd>
</dl>
<dl> 
<dt><b>%j</b></dt> 
<dd>jobid of the running job.</dd>
</dl>
<dl> 
<dt><b>%N</b></dt> 
<dd>short hostname. This will create a separate IO file per node.</dd>
</dl>
<dl> 
<dt><b>%n</b></dt> 
<dd>Node identifier relative to current job (e.g. &quot;0&quot; is the first node of the running job) This will create a separate IO file per node.</dd>
</dl>
<dl> 
<dt><b>%r</b></dt> 
<dd>Restart count of the running job.</dd>
</dl>
<dl> 
<dt><b>%S</b></dt> 
<dd>SLUID of the running job.</dd>
</dl>
<dl> 
<dt><b>%s</b></dt> 
<dd>stepid of the running job.</dd>
</dl>
<dl> 
<dt><b>%t</b></dt> 
<dd>task identifier (rank) relative to current job. This will create a separate IO file per task.</dd>
</dl>
<dl> 
<dt><b>%u</b></dt> 
<dd>User name.</dd>
</dl>
<dl> 
<dt><b>%x</b></dt> 
<dd>Job name.</dd>
</dl>
<p>A number placed between the percent character and format specifier may be used to zero-pad the result in the IO filename to at minimum of specified numbers. This number is ignored if the format specifier corresponds to non-numeric data (%N for example). The maximal number is 10, if a value greater than 10 is used the result is padding up to 10 characters. Some examples of how the format string may be used for a 4 task job step with a JobID of 128 and step id of 0 are included below:</p>

<dl> 
<dt>job%J.out</dt> 
<dd>job128.0.out</dd>
</dl>
<dl> 
<dt>job%4j.out</dt> 
<dd>job0128.out</dd>
</dl>
<dl> 
<dt>job%2j-%2t.out</dt> 
<dd>job128-00.out, job128-01.out, ...</dd>
</dl> <h2>PERFORMANCE</h2>
<p>Executing <b>sbatch</b> sends a remote procedure call to <b>slurmctld</b>. If enough calls from <b>sbatch</b> or other Slurm client commands that send remote procedure calls to the <b>slurmctld</b> daemon come in at once, it can result in a degradation of performance of the <b>slurmctld</b> daemon, possibly resulting in a denial of service.</p>
<p>Do not run <b>sbatch</b> or other Slurm client commands that send remote procedure calls to <b>slurmctld</b> from loops in shell scripts or other programs. Ensure that programs limit calls to <b>sbatch</b> to the minimum necessary for the information you are trying to gather.</p>
 <h2>INPUT ENVIRONMENT VARIABLES</h2>
<p>Upon startup, sbatch will read and handle the options set in the following environment variables. The majority of these variables are set the same way the options are set, as defined above. For flag options that are defined to expect no argument, the option can be enabled by setting the environment variable without a value (empty or NULL string), the string 'yes', or a non-zero number. Any other value for the environment variable will result in the option not being set. There are a couple exceptions to these rules that are noted below. <br/> <b>NOTE</b>: Environment variables will override any options set in a batch script, and command line options will override any environment variables.</p>

<dl> 
<dt><b>SBATCH_ACCOUNT</b></dt> 
<dd>Same as <b>-A, --account</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_ACCTG_FREQ</b></dt> 
<dd>Same as <b>--acctg-freq</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_ARRAY_INX</b></dt> 
<dd>Same as <b>-a, --array</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_BATCH</b></dt> 
<dd>Same as <b>--batch</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_CLUSTERS</b> or <b>SLURM_CLUSTERS</b></dt> 
<dd>Same as <b>--clusters</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_CONSTRAINT</b></dt> 
<dd>Same as <b>-C</b>, <b>--constraint</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_CONTAINER</b></dt> 
<dd>Same as <b>--container</b>.</dd>
</dl>
<dl> 
<dt><b>SBATCH_CONTAINER_ID</b></dt> 
<dd>Same as <b>--container-id</b>.</dd>
</dl>
<dl> 
<dt><b>SBATCH_CONTAINER_TYPE</b></dt> 
<dd>Same as <b>--container-type</b>.</dd>
</dl>
<dl> 
<dt><b>SBATCH_CORE_SPEC</b></dt> 
<dd>Same as <b>--core-spec</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_CPUS_PER_GPU</b></dt> 
<dd>Same as <b>--cpus-per-gpu</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_DEBUG</b></dt> 
<dd>Same as <b>-v, --verbose</b>, when set to 1, when set to 2 gives -vv, etc.</dd>
</dl>
<dl> 
<dt><b>SBATCH_DELAY_BOOT</b></dt> 
<dd>Same as <b>--delay-boot</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_DISTRIBUTION</b></dt> 
<dd>Same as <b>-m, --distribution</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_ERROR</b></dt> 
<dd>Same as <b>-e, --error</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_EXCLUSIVE</b></dt> 
<dd>Same as <b>--exclusive</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_EXPORT</b></dt> 
<dd>Same as <b>--export</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_GET_USER_ENV</b></dt> 
<dd>Same as <b>--get-user-env</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_GPU_BIND</b></dt> 
<dd>Same as <b>--gpu-bind</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_GPU_FREQ</b></dt> 
<dd>Same as <b>--gpu-freq</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_GPUS</b></dt> 
<dd>Same as <b>-G, --gpus</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_GPUS_PER_NODE</b></dt> 
<dd>Same as <b>--gpus-per-node</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_GPUS_PER_TASK</b></dt> 
<dd>Same as <b>--gpus-per-task</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_GRES</b></dt> 
<dd>Same as <b>--gres</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_GRES_FLAGS</b></dt> 
<dd>Same as <b>--gres-flags</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_HINT</b> or <b>SLURM_HINT</b></dt> 
<dd>Same as <b>--hint</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_IGNORE_PBS</b></dt> 
<dd>Same as <b>--ignore-pbs</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_INPUT</b></dt> 
<dd>Same as <b>-i, --input</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_JOB_NAME</b></dt> 
<dd>Same as <b>-J, --job-name</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_MEM_BIND</b></dt> 
<dd>Same as <b>--mem-bind</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_MEM_PER_CPU</b></dt> 
<dd>Same as <b>--mem-per-cpu</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_MEM_PER_GPU</b></dt> 
<dd>Same as <b>--mem-per-gpu</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_MEM_PER_NODE</b></dt> 
<dd>Same as <b>--mem</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_NETWORK</b></dt> 
<dd>Same as <b>--network</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_NO_KILL</b></dt> 
<dd>Same as <b>-k</b>, <b>--no-kill</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_NO_REQUEUE</b></dt> 
<dd>Same as <b>--no-requeue</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_OPEN_MODE</b></dt> 
<dd>Same as <b>--open-mode</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_OUTPUT</b></dt> 
<dd>Same as <b>-o, --output</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_OVERCOMMIT</b></dt> 
<dd>Same as <b>-O, --overcommit</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_PARTITION</b></dt> 
<dd>Same as <b>-p, --partition</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_POWER</b></dt> 
<dd>Same as <b>--power</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_PROFILE</b></dt> 
<dd>Same as <b>--profile</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_QOS</b></dt> 
<dd>Same as <b>--qos</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_REQ_SWITCH</b></dt> 
<dd>When a tree topology is used, this defines the maximum count of switches desired for the job allocation and optionally the maximum time to wait for that number of switches. See <b>--switches</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_REQUEUE</b></dt> 
<dd>Same as <b>--requeue</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_RESERVATION</b></dt> 
<dd>Same as <b>--reservation</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_SEGMENT_SIZE</b></dt> 
<dd>Same as <b>--segment</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_SIGNAL</b></dt> 
<dd>Same as <b>--signal</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_SPREAD_JOB</b></dt> 
<dd>Same as <b>--spread-job</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_THREAD_SPEC</b></dt> 
<dd>Same as <b>--thread-spec</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_THREADS_PER_CORE</b></dt> 
<dd>Same as <b>--threads-per-core</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_TIMELIMIT</b></dt> 
<dd>Same as <b>-t, --time</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_TRES_BIND</b></dt> 
<dd>Same as <b>--tres-bind</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_TRES_PER_TASK</b></dt> 
<dd>Same as <b>--tres-per-task</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_USE_MIN_NODES</b></dt> 
<dd>Same as <b>--use-min-nodes</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_WAIT</b></dt> 
<dd>Same as <b>-W</b>, <b>--wait</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_WAIT_ALL_NODES</b></dt> 
<dd>Same as <b>--wait-all-nodes</b>. Must be set to 0 or 1 to disable or enable the option.</dd>
</dl>
<dl> 
<dt><b>SBATCH_WAIT4SWITCH</b></dt> 
<dd>Max time waiting for requested switches. See <b>--switches</b></dd>
</dl>
<dl> 
<dt><b>SBATCH_WCKEY</b></dt> 
<dd>Same as <b>--wckey</b></dd>
</dl>
<dl> 
<dt><b>SLURM_CONF</b></dt> 
<dd>The location of the Slurm configuration file.</dd>
</dl>
<dl> 
<dt><b>SLURM_DEBUG_FLAGS</b></dt> 
<dd>Specify debug flags for sbatch to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
</dl>
<dl> 
<dt><b>SLURM_EXIT_ERROR</b></dt> 
<dd>Specifies the exit code generated when a Slurm error occurs (e.g. invalid options). This can be used by a script to distinguish application exit codes from various Slurm error conditions.</dd>
</dl>
<dl> 
<dt><b>SLURM_STEP_KILLED_MSG_NODE_ID</b>=ID</dt> 
<dd>If set, only the specified node will log when the job or step are killed by a signal.</dd>
</dl>
<dl> 
<dt><b>SLURM_UMASK</b></dt> 
<dd>If defined, Slurm will use the defined <i>umask</i> to set permissions when creating the output/error files for the job.</dd>
</dl> <h2>OUTPUT ENVIRONMENT VARIABLES</h2>
<p>The Slurm controller will set the following variables in the environment of the batch script.</p>

<dl> 
<dt><b>SBATCH_MEM_BIND</b></dt> 
<dd>Set to value of the <b>--mem-bind</b> option.</dd>
</dl>
<dl> 
<dt><b>SBATCH_MEM_BIND_LIST</b></dt> 
<dd>Set to bit mask used for memory binding.</dd>
</dl>
<dl> 
<dt><b>SBATCH_MEM_BIND_PREFER</b></dt> 
<dd>Set to &quot;prefer&quot; if the <b>--mem-bind</b> option includes the prefer option.</dd>
</dl>
<dl> 
<dt><b>SBATCH_MEM_BIND_TYPE</b></dt> 
<dd>Set to the memory binding type specified with the <b>--mem-bind</b> option. Possible values are &quot;none&quot;, &quot;rank&quot;, &quot;map_mem:&quot;, &quot;mask_mem:&quot; and &quot;local&quot;.</dd>
</dl>
<dl> 
<dt><b>SBATCH_MEM_BIND_VERBOSE</b></dt> 
<dd>Set to &quot;verbose&quot; if the <b>--mem-bind</b> option includes the verbose option. Set to &quot;quiet&quot; otherwise.</dd>
</dl>
<dl> 
<dt><b>SLURM_*_HET_GROUP_#</b></dt> 
<dd>For a heterogeneous job allocation, the environment variables are set separately for each component.</dd>
</dl>
<dl> 
<dt><b>SLURM_ARRAY_JOB_ID</b></dt> 
<dd>Job array's master job ID number.</dd>
</dl>
<dl> 
<dt><b>SLURM_ARRAY_TASK_COUNT</b></dt> 
<dd>Total number of tasks in a job array.</dd>
</dl>
<dl> 
<dt><b>SLURM_ARRAY_TASK_ID</b></dt> 
<dd>Job array ID (index) number.</dd>
</dl>
<dl> 
<dt><b>SLURM_ARRAY_TASK_MAX</b></dt> 
<dd>Job array's maximum ID (index) number.</dd>
</dl>
<dl> 
<dt><b>SLURM_ARRAY_TASK_MIN</b></dt> 
<dd>Job array's minimum ID (index) number.</dd>
</dl>
<dl> 
<dt><b>SLURM_ARRAY_TASK_STEP</b></dt> 
<dd>Job array's index step size.</dd>
</dl>
<dl> 
<dt><b>SLURM_CLUSTER_NAME</b></dt> 
<dd>Name of the cluster on which the job is executing.</dd>
</dl>
<dl> 
<dt><b>SLURM_CPUS_ON_NODE</b></dt> 
<dd>Number of CPUs allocated to the batch step. <b>NOTE</b>: The <b>select/linear</b> plugin allocates entire nodes to jobs, so the value indicates the total count of CPUs on the node. For the <b>cons/tres</b> plugin, this number indicates the number of CPUs on this node allocated to the step.</dd>
</dl>
<dl> 
<dt><b>SLURM_CPUS_PER_GPU</b></dt> 
<dd>Number of CPUs requested per allocated GPU. Only set if the <b>--cpus-per-gpu</b> option is specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_CPUS_PER_TASK</b></dt> 
<dd>Number of cpus requested per task. Only set if either the <b>--cpus-per-task</b> option or the <b>--tres-per-task=cpu=#</b> option is specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_CONTAINER</b></dt> 
<dd>OCI Bundle for job. Only set if --container is specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_CONTAINER_ID</b></dt> 
<dd>OCI id for job. Only set if <b>--container-id</b> is specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_CONTAINER_TYPE</b></dt> 
<dd>Job container type for job. Only set if <b>--container-type</b> is specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_DIST_PLANESIZE</b></dt> 
<dd>Plane distribution size. Only set for plane distributions. See <b>-m, --distribution</b>.</dd>
</dl>
<dl> 
<dt><b>SLURM_DISTRIBUTION</b></dt> 
<dd>Same as <b>-m, --distribution</b></dd>
</dl>
<dl> 
<dt><b>SLURM_EXPORT_ENV</b></dt> 
<dd>Same as <b>--export</b>.</dd>
</dl>
<dl> 
<dt><b>SLURM_GPU_BIND</b></dt> 
<dd>Requested binding of tasks to GPU. Only set if the <b>--gpu-bind</b> option is specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_GPU_FREQ</b></dt> 
<dd>Requested GPU frequency. Only set if the <b>--gpu-freq</b> option is specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_GPUS</b></dt> 
<dd>Number of GPUs requested. Only set if the <b>-G, --gpus</b> option is specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_GPUS_ON_NODE</b></dt> 
<dd>Number of GPUs allocated to the batch step.</dd>
</dl>
<dl> 
<dt><b>SLURM_GPUS_PER_NODE</b></dt> 
<dd>Requested GPU count per allocated node. Only set if the <b>--gpus-per-node</b> option is specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_GPUS_PER_SOCKET</b></dt> 
<dd>Requested GPU count per allocated socket. Only set if the <b>--gpus-per-socket</b> option is specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_GTIDS</b></dt> 
<dd>Global task IDs running on this node. Zero origin and comma separated. It is read internally by pmi if Slurm was built with pmi support. Leaving the variable set may cause problems when using external packages from within the job (Abaqus and Ansys have been known to have problems when it is set - consult the appropriate documentation for 3rd party software).</dd>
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
<dt><b>SLURM_JOB_DEPENDENCY</b></dt> 
<dd>Set to value of the <b>--dependency</b> option.</dd>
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
<dt><b>SLURM_JOB_LICENSES</b></dt> 
<dd>Name and count of any license(s) requested.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_NAME</b></dt> 
<dd>Name of the job.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_NODELIST</b></dt> 
<dd>List of nodes allocated to the job.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_NUM_NODES</b></dt> 
<dd>Total number of nodes in the job's resource allocation.</dd>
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
<dt><b>SLURM_JOB_SEGMENT_SIZE</b></dt> 
<dd>The size of the segments that was used to create the job allocation. Only set if --segment is specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOB_START_TIME</b></dt> 
<dd>The UNIX timestamp for a job's start time.</dd>
</dl>
<dl> 
<dt><b>SLURM_JOBID</b></dt> 
<dd>The ID of the job allocation. See <b>SLURM_JOB_ID</b>. Included for backwards compatibility.</dd>
</dl>
<dl> 
<dt><b>SLURM_LOCALID</b></dt> 
<dd>Node local task ID for the process within a job.</dd>
</dl>
<dl> 
<dt><b>SLURM_MEM_PER_CPU</b></dt> 
<dd>Same as <b>--mem-per-cpu</b></dd>
</dl>
<dl> 
<dt><b>SLURM_MEM_PER_GPU</b></dt> 
<dd>Requested memory per allocated GPU. Only set if the <b>--mem-per-gpu</b> option is specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_MEM_PER_NODE</b></dt> 
<dd>Same as <b>--mem</b></dd>
</dl>
<dl> 
<dt><b>SLURM_NETWORK</b></dt> 
<dd>Set to the value of the <b>--network</b> option, if specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_NNODES</b></dt> 
<dd>Total number of nodes in the job's resource allocation. See <b>SLURM_JOB_NUM_NODES</b>. Included for backwards compatibility.</dd>
</dl>
<dl> 
<dt><b>SLURM_NODEID</b></dt> 
<dd>ID of the nodes allocated.</dd>
</dl>
<dl> 
<dt><b>SLURM_NODELIST</b></dt> 
<dd>List of nodes allocated to the job. See <b>SLURM_JOB_NODELIST</b>. Included for backwards compatibility.</dd>
</dl>
<dl> 
<dt><b>SLURM_NPROCS</b></dt> 
<dd>Same as <b>SLURM_NTASKS</b>. Included for backwards compatibility.</dd>
</dl>
<dl> 
<dt><b>SLURM_NTASKS</b></dt> 
<dd>Set to value of the <b>--ntasks</b> option, if specified. Or, if any of the <b>--ntasks-per-*</b> options are specified, set to the number of tasks in the job. <p><b>NOTE</b>: This is also an input variable for srun, so if set it will effectively set the <b>--ntasks</b> option for srun when called from the batch script.</p> </dd>
</dl>
<dl> 
<dt><b>SLURM_NTASKS_PER_CORE</b></dt> 
<dd>Number of tasks requested per core. Only set if the <b>--ntasks-per-core</b> option is specified.  </dd>
</dl>
<dl> 
<dt><b>SLURM_NTASKS_PER_GPU</b></dt> 
<dd>Number of tasks requested per GPU. Only set if the <b>--ntasks-per-gpu</b> option is specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_NTASKS_PER_NODE</b></dt> 
<dd>Number of tasks requested per node. Only set if the <b>--ntasks-per-node</b> option is specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_NTASKS_PER_SOCKET</b></dt> 
<dd>Number of tasks requested per socket. Only set if the <b>--ntasks-per-socket</b> option is specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_OOMKILLSTEP</b></dt> 
<dd>Same as <b>--oom-kill-step</b></dd>
</dl>
<dl> 
<dt><b>SLURM_OVERCOMMIT</b></dt> 
<dd>Set to <b>1</b> if <b>--overcommit</b> was specified.</dd>
</dl>
<dl> 
<dt><b>SLURM_PRIO_PROCESS</b></dt> 
<dd>The scheduling priority (nice value) at the time of job submission. This value is propagated to the spawned processes.</dd>
</dl>
<dl> 
<dt><b>SLURM_PROCID</b></dt> 
<dd>The MPI rank (or relative process ID) of the current process</dd>
</dl>
<dl> 
<dt><b>SLURM_PROFILE</b></dt> 
<dd>Same as <b>--profile</b></dd>
</dl>
<dl> 
<dt><b>SLURM_RESTART_COUNT</b></dt> 
<dd>If the job has been restarted due to system failure or has been explicitly requeued, this will be sent to the number of times the job has been restarted.</dd>
</dl>
<dl> 
<dt><b>SLURM_SHARDS_ON_NODE</b></dt> 
<dd>Number of GPU Shards available to the step on this node.</dd>
</dl>
<dl> 
<dt><b>SLURM_SUBMIT_DIR</b></dt> 
<dd>The directory from which <b>sbatch</b> was invoked.</dd>
</dl>
<dl> 
<dt><b>SLURM_SUBMIT_HOST</b></dt> 
<dd>The hostname of the computer from which <b>sbatch</b> was invoked.</dd>
</dl>
<dl> 
<dt><b>SLURM_TASK_PID</b></dt> 
<dd>The process ID of the task being started.</dd>
</dl>
<dl> 
<dt><b>SLURM_TASKS_PER_NODE</b></dt> 
<dd>Number of tasks to be initiated on each node. Values are comma separated and in the same order as SLURM_JOB_NODELIST. If two or more consecutive nodes are to have the same task count, that count is followed by &quot;(x#)&quot; where &quot;#&quot; is the repetition count. For example, &quot;SLURM_TASKS_PER_NODE=2(x3),1&quot; indicates that the first three nodes will each execute two tasks and the fourth node will execute one task.</dd>
</dl>
<dl> 
<dt><b>SLURM_THREADS_PER_CORE</b></dt> 
<dd>This is only set if <b>--threads-per-core</b> or <b>SBATCH_THREADS_PER_CORE</b> were specified. The value will be set to the value specified by <b>--threads-per-core</b> or <b>SBATCH_THREADS_PER_CORE</b>. This is used by subsequent srun calls within the job allocation.</dd>
</dl>
<dl> 
<dt><b>SLURM_TOPOLOGY_ADDR</b></dt> 
<dd>This is set only if the system has the topology/tree plugin configured. The value will be set to the names network switches which may be involved in the job's communications from the system's top level switch down to the leaf switch and ending with node name. A period is used to separate each hardware component name.</dd>
</dl>
<dl> 
<dt><b>SLURM_TOPOLOGY_ADDR_PATTERN</b></dt> 
<dd>This is set only if the system has the topology/tree plugin configured. The value will be set component types listed in SLURM_TOPOLOGY_ADDR. Each component will be identified as either &quot;switch&quot; or &quot;node&quot;. A period is used to separate each hardware component type.</dd>
</dl>
<dl> 
<dt><b>SLURM_TRES_PER_TASK</b></dt> 
<dd>Set to the value of <b>--tres-per-task</b>. If <b>--cpus-per-task</b> or <b>--gpus-per-task</b> is specified, it is also set in <b>SLURM_TRES_PER_TASK</b> as if it were specified in <b>--tres-per-task</b>.</dd>
</dl>
<dl> 
<dt><b>SLURMD_NODENAME</b></dt> 
<dd>Name of the node running the job script.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Specify a batch script by filename on the command line. The batch script specifies a 1 minute time limit for the job.</dt> 

<dd> <pre>$ cat myscript
#!/bin/sh
#SBATCH --time=1
srun hostname |sort
$ sbatch -N4 myscript
salloc: Granted job allocation 65537
$ cat slurm-65537.out
host1
host2
host3
host4</pre>  </dd></dl>
<dl> 
<dt>Pass a batch script to sbatch on standard input:</dt> 

<dd> <pre>$ sbatch -N4 &lt;&lt;EOF
&gt; #!/bin/sh
&gt; srun hostname |sort
&gt; EOF
sbatch: Submitted batch job 65541
$ cat slurm-65541.out
host1
host2
host3
host4</pre>  </dd></dl>
<dl> 
<dt>To create a heterogeneous job with 3 components, each allocating a unique set of nodes:</dt> 

<dd> <pre>$ sbatch -w node[2-3] : -w node4 : -w node[5-7] work.bash
Submitted batch job 34987</pre>  </dd></dl> <h2>COPYING</h2>
<p>Copyright (C) 2006-2007 The Regents of the University of California. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2008-2010 Lawrence Livermore National Security. <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>sinfo</b>(1), <b>sattach</b>(1), <b>salloc</b>(1), <b>squeue</b>(1), <b>scancel</b>(1), <b>scontrol</b>(1), <b>slurm.conf</b>(5), <b>sched_setaffinity</b> (2), <b>numa</b> (3)</p>
