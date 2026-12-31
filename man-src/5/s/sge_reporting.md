---
title: "sge_reporting(5)"
name: "sge_reporting"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_reporting/"
description: "reporting – Grid Engine reporting file format"
---

<p>reporting – Grid Engine reporting file format</p> <h2>DESCRIPTION</h2>
<p>A Grid Engine system writes a reporting file <i>$SGE_ROOT/$SGE_CELL/common/reporting</i> if <b>reporting=true</b> is specified in the <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5) <b>reporting_params</b>. This occurs intervals of the <b>flush_time</b> specified in the same place. The reporting file contains data that can be used for accounting, monitoring and analysis purposes. It contains information about the cluster (hosts, queues, load values, consumables, etc.), about the jobs running in the cluster and about sharetree configuration and usage. All information is time-related and events are dumped to the reporting file in a configurable interval. It allows &quot;real time&quot; monitoring of the cluster status as well as historical analysis.</p> <h2>FORMAT</h2>
<p>The reporting file is an ASCII file. Each line contains one record, and the fields of a record are separated by a delimiter (:). The reporting file contains records of different type. Each record type has a specific record structure.</p>
<p>The first two fields are common to all reporting records:</p>
<dl> 
<dt><b>time</b></dt> 
<dd>The time when the record was created. All time values described here are the number of seconds since the Unix epoch (1970-01-01 00:00:00 UTC).</dd> 
<dt><b>record type</b></dt> 
<dd>Type of the accounting record.</dd>
</dl>
<p>The different types of records and their structure are described below, eliding the leading <b>time</b> and <b>record type</b> fields in each case.</p> <h3>new_job</h3>
<p>The new_job record is written whenever a new job enters the system (usually by a submission command). It has the following fields:</p>
<dl> 
<dt><b>submission_time</b></dt> 
<dd>Time when the job was submitted.</dd> 
<dt><b>job_number</b></dt> 
<dd>The job number.</dd> 
<dt><b>task_number</b></dt> 
<dd>The array task id. Always has the value -1 for new_job records (as array tasks haven't been created at that stage).</dd> 
<dt><b>pe_taskid</b></dt> 
<dd>The task id of parallel tasks. Always has the value &quot;none&quot; for new_job records.</dd> 
<dt><b>job_name</b></dt> 
<dd>The job name (from <b>-N</b> submission option).</dd> 
<dt><b>owner</b></dt> 
<dd>The job owner.</dd> 
<dt><b>group</b></dt> 
<dd>The Unix group of the job owner.</dd> 
<dt><b>project</b></dt> 
<dd>The project the job is running in.</dd> 
<dt><b>department</b></dt> 
<dd>The department the job owner is in.</dd> 
<dt><b>account</b></dt> 
<dd>The account string specified for the job (from the <b>-A</b> submission option).</dd> 
<dt><b>priority</b></dt> 
<dd>The job priority (from the <b>-p</b> submission option).</dd>
</dl> <h3>job_log</h3>
<p>If <b>joblog=true</b> is specified in the <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5) <b>reporting_params</b>, a job_log record is written whenever a job, an array task or a PE task changes status. A status change can be the transition from pending to running, but can also be triggered by user actions, like suspension of a job. It has the following fields:</p>
<dl> 
<dt><b>event_time</b></dt> 
<dd>Time when the event was generated.</dd> 
<dt><b>event</b></dt> 
<dd>A one word description of the event.</dd> 
<dt><b>job_number</b></dt> 
<dd>The job number.</dd> 
<dt><b>task_number</b></dt> 
<dd>The PE task id. Always has the value -1 for new_job records (as parallel tasks haven't been created at that stage).</dd> 
<dt><b>pe_taskid</b></dt> 
<dd>The task id of parallel tasks. Always has the value &quot;none&quot; for new_job records.</dd> 
<dt><b>state</b></dt> 
<dd>The state of the job after the event was processed.</dd> 
<dt><b>user</b></dt> 
<dd>The user who initiated the event (or special usernames &quot;qmaster&quot;, &quot;scheduler&quot; and &quot;execd&quot; for actions of the system itself like scheduling jobs, executing jobs etc.).</dd> 
<dt><b>host</b></dt> 
<dd>The host from which the action was initiated (e.g. the submit host, the qmaster host, etc.).</dd> 
<dt><b>state_time</b></dt> 
<dd>Reserved field for later use.</dd> 
<dt><b>submission_time</b></dt> 
<dd>Time when the job was submitted.</dd> 
<dt><b>job_name</b></dt> 
<dd>The job name (from the <b>-N</b> submission option).</dd> 
<dt><b>owner</b></dt> 
<dd>The job owner.</dd> 
<dt><b>group</b></dt> 
<dd>The Unix group of the job owner.</dd> 
<dt><b>project</b></dt> 
<dd>The project the job is running in.</dd> 
<dt><b>department</b></dt> 
<dd>The department the job owner is in.</dd> 
<dt><b>account</b></dt> 
<dd>The account string specified for the job (from the <b>-A</b> submission option).</dd> 
<dt><b>priority</b></dt> 
<dd>The job priority (from the <b>-p</b> submission option).</dd> 
<dt><b>message</b></dt> 
<dd>A message describing the reported action.</dd>
</dl> <h3>acct</h3>
<p>Records of type acct are accounting records. Normally, they are written whenever a job, a task of an array job, or a task of a parallel job terminates. However, for long running jobs an intermediate acct record is created once a day after midnight. This results in multiple accounting records for a particular job and allows for fine-grained resource usage monitoring over time.</p>
<p>Accounting records have the structure described in <i><a href="/docs/linux/man/5-accounting/">accounting</a></i>(5), with the addition of leading time and type fields (which are not used in the accounting file).</p> <h3>queue</h3>
<p>Records of type queue contain state information for queues (queue instances). A queue record has the following fields:</p>
<dl> 
<dt><b>qname</b></dt> 
<dd>The cluster queue name.</dd> 
<dt><b>hostname</b></dt> 
<dd>The hostname of a specific queue instance.</dd> 
<dt><b>report_time</b></dt> 
<dd>The time when a state change was triggered.</dd> 
<dt><b>state</b></dt> 
<dd>The new queue state. The possible states are single-letter values, as reported by <i><a href="/docs/linux/man/1-qhost/">qhost</a></i>(1) with the <b>-q</b> option.</dd>
</dl> <h3>queue_consumable</h3>
<p>A queue_consumable record contains information about queue consumable values in addition to queue state information:</p>
<dl> 
<dt><b>qname</b></dt> 
<dd>The cluster queue name.</dd> 
<dt><b>hostname</b></dt> 
<dd>The hostname of a specific queue instance.</dd> 
<dt><b>report_time</b></dt> 
<dd>The time when a state change was triggered.</dd> 
<dt><b>state</b></dt> 
<dd>The new queue state.</dd> 
<dt><b>consumables</b></dt> 
<dd>Description of consumable values. Information about multiple consumables is separated by space. A consumable description has the format <i>name</i>=<i>actual_value</i>=<i>configured_value</i>.</dd>
</dl>
<p>Consumables are only logged if <b>log_consumables=true</b> is specified in the <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5) <b>reporting_params</b>, or the consumable is specified in the local or global <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5) <b>report_variables</b>.</p> <h3>host</h3>
<p>A host record contains information about hosts and host load values. It contains the following information:</p>
<dl> 
<dt><b>hostname</b></dt> 
<dd>The name of the host.</dd> 
<dt><b>report_time</b></dt> 
<dd>The time when the reported information was generated.</dd> 
<dt><b>state</b></dt> 
<dd>The new host state. Currently, Grid Engine doesn't track a host state; the field is reserved for future use. Always contains the value X.</dd> 
<dt><b>load values</b></dt> 
<dd>Description of load values. Information about multiple load values is separated by space. A load value description has the format <i>name</i>=<i>actual_value</i>.</dd>
</dl> <h3>host_consumable</h3>
<p>A host_consumable record contains information about hosts and host consumables. Host consumables can, for example, be licenses. It contains the following information:</p>
<dl> 
<dt><b>hostname</b></dt> 
<dd>The name of the host.</dd> 
<dt><b>report_time</b></dt> 
<dd>The time when the reported information was generated.</dd> 
<dt><b>state</b></dt> 
<dd>The new host state. Currently, Grid Engine doesn't track a host state; the field is reserved for future use. Always contains the value X.</dd> 
<dt><b>consumables</b></dt> 
<dd>Description of consumable values. Information about multiple consumables is separated by space. A consumable description has the format <i>name</i>=<i>actual_value</i>=<i>configured_value</i>.</dd>
</dl>
<p>Consumables are only logged if <b>log_consumables=true</b> is specified in the <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5) <b>reporting_params</b>, or the consumable is specified in the local or global <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5) <b>report_variables</b>.</p> <h3>sharelog</h3>
<p>The Grid Engine qmaster can dump information about sharetree configuration and use to the reporting file. The <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5) <b>reporting_params</b> can specify <b>sharelog</b>, which sets an interval in which sharetree information will be dumped. It is set in the format HH:MM:SS. A value of 00:00:00 configures qmaster not to dump sharetree information. Intervals of several minutes up to hours are sensible values for this parameter. The record contains the following fields</p>
<dl> 
<dt><b>current time</b></dt> 
<dd>The present time</dd> 
<dt><b>usage time</b></dt> 
<dd>The time used so far</dd> 
<dt><b>node name</b></dt> 
<dd>The node name</dd> 
<dt><b>user name</b></dt> 
<dd>The user name</dd> 
<dt><b>project name</b></dt> 
<dd>The project name</dd> 
<dt><b>shares</b></dt> 
<dd>The total shares</dd> 
<dt><b>job count</b></dt> 
<dd>The job count</dd> 
<dt><b>level</b></dt> 
<dd>The percentage of shares used</dd> 
<dt><b>total</b></dt> 
<dd>The adjusted percentage of shares used</dd> 
<dt><b>long target share</b></dt> 
<dd>The long target percentage of resource shares used</dd> 
<dt><b>short target share</b></dt> 
<dd>The short target percentage of resource shares used</dd> 
<dt><b>actual share</b></dt> 
<dd>The actual percentage of resource shares used</dd> 
<dt><b>usage</b></dt> 
<dd>The combined shares used</dd> 
<dt><b>cpu</b></dt> 
<dd>The number of CPU seconds used</dd> 
<dt><b>mem</b></dt> 
<dd>The time integral of memory used (in GB seconds)</dd> 
<dt><b>io</b></dt> 
<dd>The IO done (in GB)</dd> 
<dt><b>long target cpu</b></dt> 
<dd>The long target cpu used</dd> 
<dt><b>long target mem</b></dt> 
<dd>The long target memory used</dd> 
<dt><b>long target io</b></dt> 
<dd>The long target IO used</dd>
</dl> <h3>new_ar</h3>
<p>A new_ar record contains information about advance reservation objects. Entries of this type will be added if an advance reservation is created. It contains the following information:</p>
<dl> 
<dt><b>submission_time</b></dt> 
<dd>The time when the advance reservation was created.</dd> 
<dt><b>ar_number</b></dt> 
<dd>The advance reservation number identifying the reservation.</dd> 
<dt><b>ar_owner</b></dt> 
<dd>The owner of the advance reservation.</dd>
</dl> <h3>ar_attribute</h3>
<p>The ar_attribute record is written whenever a new advance reservation was added or the attribute of an existing advance reservation has changed. It has the following fields.</p>
<dl> 
<dt><b>event_time</b></dt> 
<dd>The time when the event was generated.</dd> 
<dt><b>submission_time</b></dt> 
<dd>The time when the advance reservation was created.</dd> 
<dt><b>ar_number</b></dt> 
<dd>The advance reservation number identifying the reservation.</dd> 
<dt><b>ar_name</b></dt> 
<dd>Name of the advance reservation.</dd> 
<dt><b>ar_account</b></dt> 
<dd>An account string which was specified during the creation of the advance reservation.</dd> 
<dt><b>ar_start_time</b></dt> 
<dd>Start time.</dd> 
<dt><b>ar_end_time</b></dt> 
<dd>End time.</dd> 
<dt><b>ar_granted_pe</b></dt> 
<dd>The parallel environment which was selected for an advance reservation.</dd> 
<dt><b>ar_granted_resources</b></dt> 
<dd>The granted resources which were selected for an advance reservation.</dd>
</dl> <h3>ar_log</h3>
<p>The ar_log record is written whenever an advance reservation changes status. A status change can be from pending to active, but can also be triggered by system events like host outage. It has the following fields.</p>
<dl> 
<dt><b>ar_state_change_time</b></dt> 
<dd>The time when the event occurred which caused a state change.</dd> 
<dt><b>submission_time</b></dt> 
<dd>The time when the advance reservation was created.</dd> 
<dt><b>ar_number</b></dt> 
<dd>The advance reservation number identifying the reservation.</dd> 
<dt><b>ar_state</b></dt> 
<dd>The new state.</dd> 
<dt><b>ar_event</b></dt> 
<dd>An event id identifying the event which caused the state change.</dd> 
<dt><b>ar_message</b></dt> 
<dd>A message describing the event which caused the state change.</dd>
</dl> <h3>ar_acct</h3>
<p>The ar_acct records are accounting records which are written for every queue instance whenever an advance reservation terminates. Advance reservation accounting records comprise following fields.</p>
<dl> 
<dt><b>ar_termination_time</b></dt> 
<dd>The time when the advance reservation terminated.</dd> 
<dt><b>submission_time</b></dt> 
<dd>The time when the advance reservation was created.</dd> 
<dt><b>ar_number</b></dt> 
<dd>The advance reservation number identifying the reservation.</dd> 
<dt><b>ar_qname</b></dt> 
<dd>Cluster queue name which the advance reservation reserved.</dd> 
<dt><b>ar_hostname</b></dt> 
<dd>The name of the execution host.</dd> 
<dt><b>ar_slots</b></dt> 
<dd>The number of slots which were reserved.</dd>
</dl> <h2>FILES</h2>
<p><i>$SGE_ROOT/$SGE_CELL/common/reporting</i></p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-accounting/">accounting</a></i>(5), <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5), <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
