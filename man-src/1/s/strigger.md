---
title: "strigger(1)"
name: "strigger"
section: "1"
letter: "s"
url: "/docs/linux/man/1-strigger/"
description: "strigger – Used to set, get or clear Slurm trigger information."
---

<p>strigger – Used to set, get or clear Slurm trigger information.</p>
 <h2>SYNOPSIS</h2>
<pre><code>strigger --set [OPTIONS...]
strigger --get [OPTIONS...]
strigger --clear [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>strigger</b> is used to set, get or clear Slurm trigger information. Triggers include events such as a node failing, a job reaching its time limit or a job terminating. These events can cause actions such as the execution of an arbitrary script. Typical uses include notifying system administrators of node failures and gracefully terminating a job when its time limit is approaching. A hostlist expression for the nodelist or job ID is passed as an argument to the program.</p>
<p>Trigger events are not processed instantly, but a check is performed for trigger events on a periodic basis (currently every 15 seconds). Any trigger events which occur within that interval will be compared against the trigger programs set at the end of the time interval. The trigger program will be executed once for any event occurring in that interval. The record of those events (e.g. nodes which went DOWN in the previous 15 seconds) will then be cleared. The trigger program must set a new trigger before the end of the next interval to ensure that no trigger events are missed OR the trigger must be created with an argument of &quot;--flags=PERM&quot;. If desired, multiple trigger programs can be set for the same event.</p>
<p><b>NOTE</b>: This command can only set triggers if run by the user <i>SlurmUser</i> unless <i>SlurmUser</i> is configured as user root. This is required for the <i>slurmctld</i> daemon to set the appropriate user and group IDs for the executed program. Also note that the trigger program is executed on the same node that the <i>slurmctld</i> daemon uses rather than some allocated compute node. To check the value of <i>SlurmUser</i>, run the command:</p>
<dl> 
 
<dd> <pre>scontrol show config | grep SlurmUser</pre>  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>-C</b>, <b>--backup_slurmctld_assumed_control</b></dt> 
<dd>Trigger event when backup slurmctld assumes control.</dd>
</dl>
<dl> 
<dt><b>-B</b>, <b>--backup_slurmctld_failure</b></dt> 
<dd>Trigger an event when the backup slurmctld fails.</dd>
</dl>
<dl> 
<dt><b>-c</b>, <b>--backup_slurmctld_resumed_operation</b></dt> 
<dd>Trigger an event when the backup slurmctld resumes operation after failure.</dd>
</dl>
<dl> 
<dt><b>--burst_buffer</b></dt> 
<dd>Trigger event when burst buffer error occurs.</dd>
</dl>
<dl> 
<dt><b>--clear</b></dt> 
<dd>Clear or delete a previously defined event trigger. The <b>--id</b>, <b>--jobid</b> or <b>--user</b> option must be specified to identify the trigger(s) to be cleared. Only user root or the trigger's creator can delete a trigger.</dd>
</dl>
<dl> 
<dt><b>-M</b>, <b>--clusters</b>=&lt;<i>string</i>&gt;</dt> 
<dd>Clusters to issue commands to. Note that the <b>slurmdbd</b> must be up for this option to work properly, unless running in a federation with <b>FederationParameters=fed_display</b> configured.</dd>
</dl>
<dl> 
<dt><b>-d</b>, <b>--down</b></dt> 
<dd>Trigger an event if the specified node goes into a DOWN state.</dd>
</dl>
<dl> 
<dt><b>-D</b>, <b>--drained</b></dt> 
<dd>Trigger an event if the specified node goes into a DRAINED state.</dd>
</dl>
<dl> 
<dt><b>--draining</b></dt> 
<dd>Trigger an event if the specified node goes into a DRAINING state, before it is DRAINED.</dd>
</dl>
<dl> 
<dt><b>-F</b>, <b>--fail</b></dt> 
<dd>Trigger an event if the specified node goes into a FAILING state.</dd>
</dl>
<dl> 
<dt><b>-f</b>, <b>--fini</b></dt> 
<dd>Trigger an event when the specified job completes execution.</dd>
</dl>
<dl> 
<dt><b>--flags</b>=&lt;<i>flag</i>&gt;</dt> 
<dd>Associate flags with the reservation. Multiple flags should be comma separated. Valid flags include:</dd>
</dl> <dl> 
<dt><b>PERM</b></dt> 
<dd>Make the trigger permanent. Do not purge it after the event occurs.</dd>
</dl>
<dl> 
<dt><b>--get</b></dt> 
<dd>Show registered event triggers. Options can be used for filtering purposes.</dd>
</dl>
<dl> 
<dt><b>-i</b>, <b>--id</b>=&lt;<i>id</i>&gt;</dt> 
<dd>Trigger ID number.</dd>
</dl>
<dl> 
<dt><b>-I</b>, <b>--idle</b></dt> 
<dd>Trigger an event if the specified node remains in an IDLE state for at least the time period specified by the <b>--offset</b> option. This can be useful to hibernate a node that remains idle, thus reducing power consumption.</dd>
</dl>
<dl> 
<dt><b>-j</b>, <b>--jobid</b>=&lt;<i>id</i>&gt;</dt> 
<dd>Job ID of interest. A SLUID may also be used in place of a numeric job ID. The RES_ID is stored as specified. If a SLUID is used to set a trigger, the trigger must be queried or cleared using the same SLUID, not the numeric job ID (and vice versa). <b>NOTE</b>: The <b>--jobid</b> option can not be used in conjunction with the <b>--node</b> option. When the <b>--jobid</b> option is used in conjunction with the <b>--up</b> or <b>--down</b> option, all nodes allocated to that job will considered the nodes used as a trigger event.</dd>
</dl>
<dl> 
<dt><b>-n</b>, <b>--node</b>[=<i>host</i>]</dt> 
<dd>Host name(s) of interest. By default, all nodes associated with the job (if <b>--jobid</b> is specified) or on the system are considered for event triggers. <b>NOTE</b>: The <b>--node</b> option can not be used in conjunction with the <b>--jobid</b> option. When the <b>--jobid</b> option is used in conjunction with the <b>--up</b>, <b>--down</b> or <b>--drained</b> option, all nodes allocated to that job will considered the nodes used as a trigger event. Since this option's argument is optional, for proper parsing the single letter option must be followed immediately with the value and not include a space between them. For example &quot;-ntux&quot; and not &quot;-n tux&quot;.</dd>
</dl>
<dl> 
<dt><b>-N</b>, <b>--noheader</b></dt> 
<dd>Do not print the header when displaying a list of triggers.</dd>
</dl>
<dl> 
<dt><b>-o</b>, <b>--offset</b>=&lt;<i>seconds</i>&gt;</dt> 
<dd>The specified action should follow the event by this time interval. Specify a negative value if action should preceded the event. The default value is zero if no <b>--offset</b> option is specified. The resolution of this time is about 20 seconds, so to execute a script not less than five minutes prior to a job reaching its time limit, specify <b>--offset=320</b> (5 minutes plus 20 seconds).</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--primary_database_failure</b></dt> 
<dd>Trigger an event when the primary database fails. This event is triggered when the accounting plugin tries to open a connection with mysql and it fails and the slurmctld needs the database for some operations.</dd>
</dl>
<dl> 
<dt><b>-H</b>, <b>--primary_database_resumed_operation</b></dt> 
<dd>Trigger an event when the primary database resumes operation after failure. It happens when the connection to mysql from the accounting plugin is restored.</dd>
</dl>
<dl> 
<dt><b>-g</b>, <b>--primary_slurmdbd_failure</b></dt> 
<dd>Trigger an event when the primary slurmdbd fails. The trigger is launched by slurmctld in the occasions it tries to connect to slurmdbd, but receives no response on the socket.</dd>
</dl>
<dl> 
<dt><b>-G</b>, <b>--primary_slurmdbd_resumed_operation</b></dt> 
<dd>Trigger an event when the primary slurmdbd resumes operation after failure. This event is triggered when opening the connection from slurmctld to slurmdbd results in a response. It can happen also in different situations, periodically every 15 seconds when checking the connection status, when saving state, when agent queue is filling, and so on.</dd>
</dl>
<dl> 
<dt><b>-e</b>, <b>--primary_slurmctld_acct_buffer_full</b></dt> 
<dd>Trigger an event when primary slurmctld accounting buffer is full.</dd>
</dl>
<dl> 
<dt><b>-a</b>, <b>--primary_slurmctld_failure</b></dt> 
<dd>Trigger an event when the primary slurmctld fails.</dd>
</dl>
<dl> 
<dt><b>-b</b>, <b>--primary_slurmctld_resumed_control</b></dt> 
<dd>Trigger an event when primary slurmctld resumes control.</dd>
</dl>
<dl> 
<dt><b>-A</b>, <b>--primary_slurmctld_resumed_operation</b></dt> 
<dd>Trigger an event when the primary slurmctld resuming operation after failure.</dd>
</dl>
<dl> 
<dt><b>-p</b>, <b>--program</b>=&lt;<i>path</i>&gt;</dt> 
<dd>Execute the program at the specified fully qualified pathname when the event occurs. You may quote the path and include extra program arguments if desired. The program will be executed as the user who sets the trigger. If the program fails to terminate within 5 minutes, it will be killed along with any spawned processes.</dd>
</dl>
<dl> 
<dt><b>-Q</b>, <b>--quiet</b></dt> 
<dd>Do not report non-fatal errors. This can be useful to clear triggers which may have already been purged.</dd>
</dl>
<dl> 
<dt><b>-r</b>, <b>--reconfig</b></dt> 
<dd>Trigger an event when the system configuration changes. This is triggered when the slurmctld daemon reads its configuration file or when a node state changes.</dd>
</dl>
<dl> 
<dt><b>-R</b>, <b>--resume</b></dt> 
<dd>Trigger an event if the specified node is set to the RESUME state.</dd>
</dl>
<dl> 
<dt><b>--set</b></dt> 
<dd>Register an event trigger based upon the supplied options. <b>NOTE</b>: An event is only triggered once. A new event trigger must be set established for future events of the same type to be processed. Triggers can only be set if the command is run by the user <i>SlurmUser</i> unless <i>SlurmUser</i> is configured as user root.</dd>
</dl>
<dl> 
<dt><b>-t</b>, <b>--time</b></dt> 
<dd>Trigger an event when the specified job's time limit is reached. This must be used in conjunction with the <b>--jobid</b> option.</dd>
</dl>
<dl> 
<dt><b>-u</b>, <b>--up</b></dt> 
<dd>Trigger an event if the specified node is returned to service from a DOWN state.</dd>
</dl>
<dl> 
<dt><b>--user</b>=&lt;<i>user_name_or_id</i>&gt;</dt> 
<dd>Clear or get triggers created by the specified user. For example, a trigger created by user <i>root</i> for a job created by user <i>adam</i> could be cleared with an option <i>--user=root</i>. Specify either a user name or user ID.</dd>
</dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print detailed event logging. This includes time-stamps on data structures, record counts, etc.</dd>
</dl>
<dl> 
<dt><b>-V</b> , <b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>OUTPUT FIELD DESCRIPTIONS</h2>
<dl> 
<dt><b>TRIG_ID</b></dt> 
<dd>Trigger ID number.</dd>
</dl>
<dl> 
<dt><b>RES_TYPE</b></dt> 
<dd>Resource type: <i>job</i> or <i>node</i></dd>
</dl>
<dl> 
<dt><b>RES_ID</b></dt> 
<dd>Resource ID: job ID or host names or &quot;*&quot; for any host</dd>
</dl>
<dl> 
<dt><b>TYPE</b></dt> 
<dd>Trigger type: <i>time</i> or <i>fini</i> (for jobs only), <i>down</i> or <i>up</i> (for jobs or nodes), or <i>drained</i>, <i>idle</i> or <i>reconfig</i> (for nodes only)</dd>
</dl>
<dl> 
<dt><b>OFFSET</b></dt> 
<dd>Time offset in seconds. Negative numbers indicated the action should occur before the event (if possible)</dd>
</dl>
<dl> 
<dt><b>USER</b></dt> 
<dd>Name of the user requesting the action</dd>
</dl>
<dl> 
<dt><b>PROGRAM</b></dt> 
<dd>Pathname of the program to execute when the event occurs</dd>
</dl> <h2>PERFORMANCE</h2>
<p>Executing <b>strigger</b> sends a remote procedure call to <b>slurmctld</b>. If enough calls from <b>strigger</b> or other Slurm client commands that send remote procedure calls to the <b>slurmctld</b> daemon come in at once, it can result in a degradation of performance of the <b>slurmctld</b> daemon, possibly resulting in a denial of service.</p>
<p>Do not run <b>strigger</b> or other Slurm client commands that send remote procedure calls to <b>slurmctld</b> from loops in shell scripts or other programs. Ensure that programs limit calls to <b>strigger</b> to the minimum necessary for the information you are trying to gather.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>Some <b>strigger</b> options may be set via environment variables. These environment variables, along with their corresponding options, are listed below. (Note: Command line options will always override these settings.)</p>

<dl> 
<dt><b>SLURM_CONF</b></dt> 
<dd>The location of the Slurm configuration file.</dd>
</dl>
<dl> 
<dt><b>SLURM_DEBUG_FLAGS</b></dt> 
<dd>Specify debug flags for strigger to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Execute the program &quot;/usr/sbin/primary_slurmctld_failure&quot; whenever the primary slurmctld fails.</dt> 

<dd> <pre>$ cat /usr/sbin/primary_slurmctld_failure
#!/bin/bash
# Submit trigger for next primary slurmctld failure event
strigger --set --primary_slurmctld_failure \
         --program=/usr/sbin/primary_slurmctld_failure
# Notify the administrator of the failure using e-mail
/usr/bin/mail slurm_admin@site.com -s Primary_SLURMCTLD_FAILURE
$ strigger --set --primary_slurmctld_failure \
           --program=/usr/sbin/primary_slurmctld_failure</pre>  </dd></dl>
<dl> 
<dt>Execute the program &quot;/usr/sbin/slurm_admin_notify&quot; whenever any node in the cluster goes down. The subject line will include the node names which have entered the down state (passed as an argument to the script by Slurm).</dt> 

<dd> <pre>$ cat /usr/sbin/slurm_admin_notify
#!/bin/bash
# Submit trigger for next event
strigger --set --node --down \
         --program=/usr/sbin/slurm_admin_notify
# Notify administrator using by e-mail
/usr/bin/mail slurm_admin@site.com -s NodesDown:$*
$ strigger --set --node --down \
           --program=/usr/sbin/slurm_admin_notify</pre>  </dd></dl>
<dl> 
<dt>Execute the program &quot;/usr/sbin/slurm_suspend_node&quot; whenever any node in the cluster remains in the idle state for at least 600 seconds.</dt> 

<dd> <pre>$ strigger --set --node --idle --offset=600 \
           --program=/usr/sbin/slurm_suspend_node</pre>  </dd></dl>
<dl> 
<dt>Execute the program &quot;/home/joe/clean_up&quot; when job 1234 is within 10 minutes of reaching its time limit.</dt> 

<dd> <pre>$ strigger --set --jobid=1234 --time --offset=-600 \
           --program=/home/joe/clean_up</pre>  </dd></dl>
<dl> 
<dt>Execute the program &quot;/home/joe/node_died&quot; when any node allocated to job 1234 enters the DOWN state.</dt> 

<dd> <pre>$ strigger --set --jobid=1234 --down \
           --program=/home/joe/node_died</pre>  </dd></dl>
<dl> 
<dt>Show all triggers associated with job 1235.</dt> 

<dd> <pre>$ strigger --get --jobid=1235
TRIG_ID RES_TYPE RES_ID TYPE OFFSET USER PROGRAM
    123      job   1235 time   -600  joe /home/bob/clean_up
    125      job   1235 down      0  joe /home/bob/node_died</pre>  </dd></dl>
<dl> 
<dt>Delete event trigger 125.</dt> 

<dd> <pre>$ strigger --clear --id=125</pre>  </dd></dl>
<dl> 
<dt>Execute /home/joe/job_fini upon completion of job 1237.</dt> 

<dd> <pre>$ strigger --set --jobid=1237 --fini --program=/home/joe/job_fini</pre>  </dd></dl> <h2>COPYING</h2>
<p>Copyright (C) 2007 The Regents of the University of California. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2008-2010 Lawrence Livermore National Security. <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>scontrol</b>(1), <b>sinfo</b>(1), <b>squeue</b>(1)</p>
