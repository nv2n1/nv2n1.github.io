---
title: "sacctmgr(1)"
name: "sacctmgr"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sacctmgr/"
description: "sacctmgr – Used to view and modify Slurm account information."
---

<p>sacctmgr – Used to view and modify Slurm account information.</p>
 <h2>SYNOPSIS</h2>
<pre><code>sacctmgr [OPTIONS...] [COMMAND...]</code></pre><h2>DESCRIPTION</h2>
<p><b>sacctmgr</b> is used to view or modify Slurm account information. The account information is maintained within a database with the interface being provided by <b>slurmdbd</b> (Slurm Database daemon). This database can serve as a central storehouse of user and computer information for multiple computers at a single site. Slurm account information is recorded based upon four parameters that form what is referred to as an <i>association</i>. These parameters are <i>user</i>, <i>cluster</i>, <i>partition</i>, and <i>account</i>. <i>user</i> is the login name. <i>cluster</i> is the name of a Slurm managed cluster as specified by the <i>ClusterName</i> parameter in the <i>slurm.conf</i> configuration file. <i>partition</i> is the name of a Slurm partition on that cluster. <i>account</i> is the account for a job. The intended mode of operation is to initiate the <b>sacctmgr</b> command, add, delete, modify, and/or list <i>association</i> records then commit the changes and exit.</p>
<p><b>NOTE</b>: The contents of Slurm's database are maintained in lower case. This may result in some <b>sacctmgr</b> output differing from that of other Slurm commands.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--associations</b></dt> 
<dd>Use with show or list to display associations with the entity. This is equivalent to the <b>associations</b> command.</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a help message describing the usage of <b>sacctmgr</b>. This is equivalent to the <b>help</b> command.</dd>
</dl>
<dl> 
<dt><b>-i</b>, <b>--immediate</b></dt> 
<dd>Commit changes immediately without asking for confirmation.</dd>
</dl>
<dl> 
<dt><b>--json</b>, <b>--json</b>=<i>list</i>, <b>--json</b>=&lt;<i>data_parser</i>&gt;</dt> 
<dd>Dump information as JSON using the default data_parser plugin or explicit data_parser with parameters. Sorting and formatting arguments will be ignored. This option is not available for every command.</dd>
</dl>
<dl> 
<dt><b>-n</b>, <b>--noheader</b></dt> 
<dd>No header will be added to the beginning of the output.</dd>
</dl>
<dl> 
<dt><b>-p</b>, <b>--parsable</b></dt> 
<dd>Output will be '|' delimited with a '|' at the end.</dd>
</dl>
<dl> 
<dt><b>-P</b>, <b>--parsable2</b></dt> 
<dd>Output will be '|' delimited without a '|' at the end.</dd>
</dl>
<dl> 
<dt><b>-Q</b>, <b>--quiet</b></dt> 
<dd>Print no messages other than error messages. This is equivalent to the <b>quiet</b> command.</dd>
</dl>
<dl> 
<dt><b>-r</b>, <b>--readonly</b></dt> 
<dd>Makes it so the running sacctmgr cannot modify accounting information. The <b>readonly</b> option is for use within interactive mode.</dd>
</dl>
<dl> 
<dt><b>--yaml</b>, <b>--yaml</b>=<i>list</i>, <b>--yaml</b>=&lt;<i>data_parser</i>&gt;</dt> 
<dd>Dump information as YAML using the default data_parser plugin or explicit data_parser with parameters. Sorting and formatting arguments will be ignored. This option is not available for every command.</dd>
</dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable detailed logging. This is equivalent to the <b>verbose</b> command.</dd>
</dl>
<dl> 
<dt><b>-V</b> , <b>--version</b></dt> 
<dd>Display version number. This is equivalent to the <b>version</b> command.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>add</b> &lt;<i>ENTITY</i>&gt; &lt;<i>SPECS</i>&gt;</dt> 
<dd>Add an entity. Identical to the <b>create</b> command.</dd>
</dl>
<dl> 
<dt><b>archive</b> {dump|load} &lt;<i>SPECS</i>&gt;</dt> 
<dd>Write database information to a flat file or load information that has previously been written to a file.</dd>
</dl>
<dl> 
<dt><b>clear stats</b></dt> 
<dd>Clear the server statistics.</dd>
</dl>
<dl> 
<dt><b>create</b> &lt;<i>ENTITY</i>&gt; &lt;<i>SPECS</i>&gt;</dt> 
<dd>Add an entity. Identical to the <b>add</b> command.</dd>
</dl>
<dl> 
<dt><b>delete</b> &lt;<i>ENTITY</i>&gt; <b>where</b> &lt;<i>SPECS</i>&gt;</dt> 
<dd>Delete the specified entities. Identical to the <b>remove</b> command.</dd>
</dl>
<dl> 
<dt><b>dump</b> &lt;<i>cluster</i>&gt;</dt> 
<dd>Dump cluster data to the specified file. If the filename is not specified it uses clustername.cfg filename by default.</dd>
</dl>
<dl> 
<dt><b>help</b></dt> 
<dd>Display a description of sacctmgr options and commands.</dd>
</dl>
<dl> 
<dt><b>list</b> &lt;<i>ENTITY</i>&gt; [&lt;<i>SPECS</i>&gt;]</dt> 
<dd>Display information about the specified entity. By default, all entries are displayed, you can narrow results by specifying SPECS in your query. Identical to the <b>show</b> command.</dd>
</dl>
<dl> 
<dt><b>load</b> &lt;<i>FILENAME</i>&gt;</dt> 
<dd>Load cluster data from the specified file. This is a configuration file generated by running the sacctmgr dump command. This command does not load archive data, see the sacctmgr archive load option instead.</dd>
</dl>
<dl> 
<dt><b>modify</b> &lt;<i>ENTITY</i>&gt; <b>where</b> &lt;<i>SPECS</i>&gt; <b>set</b> &lt;<i>SPECS</i>&gt;</dt> 
<dd>Modify an entity.</dd>
</dl>
<dl> 
<dt><b>ping</b></dt> 
<dd>Ping slurmdbd.</dd>
</dl>
<dl> 
<dt><b>reconfigure</b></dt> 
<dd>Reconfigures the SlurmDBD if running with one.</dd>
</dl>
<dl> 
<dt><b>remove</b> &lt;<i>ENTITY</i>&gt; <b>where</b> &lt;<i>SPECS</i>&gt;</dt> 
<dd>Delete the specified entities. Identical to the <b>delete</b> command.</dd>
</dl>
<dl> 
<dt><b>show</b> &lt;<i>ENTITY</i>&gt; [&lt;<i>SPECS</i>&gt;]</dt> 
<dd>Display information about the specified entity. By default, all entries are displayed, you can narrow results by specifying SPECS in your query. Identical to the <b>list</b> command.</dd>
</dl>
<dl> 
<dt><b>shutdown</b></dt> 
<dd>Shutdown the server.</dd>
</dl>
<dl> 
<dt><b>version</b></dt> 
<dd>Display the version number of sacctmgr.</dd>
</dl> <h2>INTERACTIVE COMMANDS</h2>
<p><b>NOTE</b>: All commands listed below can be used in the interactive mode, but <i>NOT</i> on the initial command line.</p>

<dl> 
<dt><b>exit</b></dt> 
<dd>Terminate sacctmgr interactive mode. Identical to the <b>quit</b> command.</dd>
</dl>
<dl> 
<dt><b>quiet</b></dt> 
<dd>Print no messages other than error messages.</dd>
</dl>
<dl> 
<dt><b>quit</b></dt> 
<dd>Terminate the execution of sacctmgr interactive mode. Identical to the <b>exit</b> command.</dd>
</dl>
<dl> 
<dt><b>verbose</b></dt> 
<dd>Enable detailed logging. This includes time-stamps on data structures, record counts, etc. This is an independent command with no options meant for use in interactive mode.</dd>
</dl>
<dl> 
<dt><b>!!</b></dt> 
<dd>Repeat the last command.</dd>
</dl> <h2>ENTITIES</h2>
<dl> 
<dt><b>account</b></dt> 
<dd>An account, typically specified at job submit time using the <b>--account=</b> option. These may be arranged in a hierarchical fashion, for example accounts 'chemistry' and 'physics' may be children of the account 'science'. The hierarchy may have an arbitrary depth.</dd>
</dl>
<dl> 
<dt><b>association</b></dt> 
<dd>The entity used to group information consisting of four parameters: <b>account</b>, <b>cluster</b>, <b>partition</b> (optional), and <b>user</b>. Used only with the <b>list</b> or <b>show</b> command. Add, modify, and delete should be done to a user, account or cluster entity, which will in turn update the underlying associations. Modification of attributes like limits is allowed for an association but not a modification of the four core attributes of an association. You cannot change the partition setting (or set one if it has not been set) for an existing association. Instead, you will need to create a new association with the partition included. You can either keep the previous association with no partition defined, or delete it. Note that these newly added associations are unique entities and any existing usage information will not be carried over to the new association.</dd>
</dl>
<dl> 
<dt><b>cluster</b></dt> 
<dd>The <b>ClusterName</b> parameter in the <b>slurm.conf</b> configuration file, used to differentiate accounts on different machines.</dd>
</dl>
<dl> 
<dt><b>configuration</b></dt> 
<dd>Used only with the <b>list</b> or <b>show</b> command to report current system configuration.</dd>
</dl>
<dl> 
<dt><b>coordinator</b></dt> 
<dd>A special privileged user, usually an account manager, that can add users or sub-accounts to the account they are coordinator over. This should be a trusted person since they can change limits on account and user associations, as well as cancel, requeue or reassign accounts of jobs inside their realm.</dd>
</dl>
<dl> 
<dt><b>event</b></dt> 
<dd>Events like downed or drained nodes on clusters. Note that this does not include transitory states like DRAINING.</dd>
</dl>
<dl> 
<dt><b>federation</b></dt> 
<dd>A group of clusters that work together to schedule jobs.</dd>
</dl>
<dl> 
<dt><b>job</b></dt> 
<dd>Used to modify specific fields of a job: Derived Exit Code, Comment, AdminComment, Extra, SystemComment, TRES, or WCKey.</dd>
</dl>
<dl> 
<dt><b>problem</b></dt> 
<dd>Use with <b>show</b> or <b>list</b> to display entity problems.</dd>
</dl>
<dl> 
<dt><b>qos</b></dt> 
<dd>Quality of Service.</dd>
</dl>
<dl> 
<dt><b>reservation</b></dt> 
<dd>A collection of resources set apart for use by a particular account, user or group of users for a given period of time.</dd>
</dl>
<dl> 
<dt><b>resource</b></dt> 
<dd>Software resources for the system. Those are software licenses shared among clusters.</dd>
</dl>
<dl> 
<dt><b>RunawayJobs</b></dt> 
<dd>Used only with the <b>list</b> or <b>show</b> command to report current jobs that have been orphaned on the local cluster and are now runaway. If there are jobs in this state it will also give you an option to &quot;fix&quot; them. This sets the end time for each job to the latest of the job's start, eligible, and submit times, and sets the state to completed by default. Once corrected, this triggers the SlurmDBD to recalculate the usage from before the earliest submit time of all the runaway jobs. You must have an <b>AdminLevel</b> of at least <b>Operator</b> to perform this. <p><b>NOTE</b>: This operation could take a long time and sreport may not return data until the recalculation is complete. It is best to run this when the system is not busy.</p> </dd>
</dl>
<dl> 
<dt><b>stats</b></dt> 
<dd>Used with <b>list</b> or <b>show</b> command to view server statistics. Accepts optional argument of <b>ave_time</b> or <b>total_time</b> to sort on those fields. By default, sorts on increasing RPC count field.</dd>
</dl>
<dl> 
<dt><b>transaction</b></dt> 
<dd>List of transactions that have occurred during a given time period.</dd>
</dl>
<dl> 
<dt><b>tres</b></dt> 
<dd>Used with <b>list</b> or <b>show</b> command to view a list of Trackable RESources configured on the system.</dd>
</dl>
<dl> 
<dt><b>user</b></dt> 
<dd>The login name. Usernames are case-insensitive (forced to lowercase) unless the <b>PreserveCaseUser</b> option has been set in the SlurmDBD configuration file.</dd>
</dl>
<dl> 
<dt><b>wckeys</b></dt> 
<dd>Workload Characterization Key. An arbitrary string for grouping orthogonal accounts.</dd>
</dl> <h2>GENERAL SPECIFICATIONS FOR ASSOCIATION BASED ENTITIES</h2>
<p><b>NOTE</b>: The group limits (GrpJobs, GrpTRES, etc.) are tested when a job is being considered for being allocated resources. If starting a job would cause any of its group limit to be exceeded, that job will not be considered for scheduling even if that job might preempt other jobs which would release sufficient group resources for the pending job to be initiated.</p>
<p><b>NOTE</b>: TRES limit modifications of any kind using &quot;+=&quot; or &quot;-=&quot; syntax will always produce a value between 0 and 18446744073709551600. Trying to set a negative value using &quot;-=&quot; will set that TRES to 0, even if there was not a TRES limit present beforehand.</p>

<dl> 
<dt><b>DefaultQOS</b>=&lt;<i>default_qos</i>&gt;</dt> 
<dd>The QOS this association and its children will use by default if allowed in the <b>QosLevel</b> list mentioned below. This is overridden if set directly on a user. To clear an existing value, set a new value of -1.</dd>
</dl>
<dl> 
 
 
<dt><b>Fairshare</b>={&lt;<i>fairshare_number</i>&gt;|parent}</dt> 
 
<dt><b>Share</b>={&lt;<i>fairshare_number</i>&gt;|parent}</dt> 
<dd>Allocated shares used for fairshare calculation. Can also be the string <i>parent</i>, which is interpreted differently if set on a user or on an account. If set on a user, the parent association is used for fairshare. If set on an account, that account's children will be effectively re-parented for fairshare calculations to the first parent of their parent that is not Fairshare=parent. Limits remain the same, only its fairshare value is affected. To clear an existing value, set a new value of -1.</dd> 
 

</dl>
<dl> 
<dt><b>GrpJobs</b>=&lt;<i>max_jobs</i>&gt;</dt> 
<dd>Maximum number of running jobs in aggregate for this association and its children. To clear an existing value, set a new value of -1.</dd>
</dl>
<dl> 
<dt><b>GrpJobsAccrue</b>=&lt;<i>max_jobs</i>&gt;</dt> 
<dd>Maximum number of pending jobs in aggregate able to accrue age priority for this association and its children. To clear an existing value, set a new value of -1.</dd>
</dl>
<dl> 
 
 
<dt><b>GrpSubmit</b>=&lt;<i>max_jobs</i>&gt;</dt> 
 
<dt><b>GrpSubmitJobs</b>=&lt;<i>max_jobs</i>&gt;</dt> 
<dd>Maximum number of jobs in a pending or running state at any time in aggregate for this association and its children. To clear an existing value, set a new value of -1.</dd> 
 

</dl>
<dl> 
<dt><b>GrpTRES</b>=TRES[+|-]=&lt;<i>max_TRES</i>&gt;[,TRES[+|-]=&lt;<i>max_TRES</i>&gt;,...]</dt> 
<dd>Maximum number of TRES able to be allocated by running jobs in aggregate for this association and its children. <p>Refer to the <b>TRES information</b> section below for further details.</p> </dd>
</dl>
<dl> 
<dt><b>GrpTRESMins</b>=TRES[+|-]=&lt;<i>minutes</i>&gt;[,TRES[+|-]=&lt;<i>minutes</i>&gt;,...]</dt> 
<dd>Maximum number of TRES minutes that can possibly be used by past, present, and future jobs in this association and its children. <p>Refer to the <b>TRES information</b> section below for further details.</p> <p><b>NOTE</b>: This limit is not enforced if set on the root association of a cluster. So even though it may appear in sacctmgr output, it will not be enforced.</p> <p><b>NOTE</b>: This limit only applies when using the Priority Multifactor plugin. The time is decayed using the value of PriorityDecayHalfLife or PriorityUsageResetPeriod as set in the slurm.conf. When this limit is reached all associated jobs running will be killed and all future jobs submitted with associations in the group will be delayed until they are able to run inside the limit.</p> </dd>
</dl>
<dl> 
<dt><b>GrpTRESRunMins</b>=TRES[+|-]=&lt;<i>minutes</i>&gt;[,TRES[+|-]=&lt;<i>minutes</i>&gt;,...]</dt> 
<dd>Maximum number of TRES minutes able to be allocated by running jobs in this association and its children. This takes into consideration time limit of running jobs and consumes it. If the limit is reached no new jobs are started until other jobs finish to allow time to free up. <p>Refer to the <b>TRES information</b> section below for further details.</p> </dd>
</dl>
<dl> 
<dt><b>GrpWall</b>=&lt;<i>max_wall</i>&gt;</dt> 
<dd>Maximum wall clock time able to be allocated by running jobs in aggregate in this association and its children. GrpWall format is &lt;min&gt; or &lt;min&gt;:&lt;sec&gt; or &lt;hr&gt;:&lt;min&gt;:&lt;sec&gt; or &lt;days&gt;-&lt;hr&gt;:&lt;min&gt;:&lt;sec&gt; or &lt;days&gt;-&lt;hr&gt;. The value is recorded in minutes with rounding as needed. To clear an existing value, set a new value of -1. <p><b>NOTE</b>: Although it may appear in sacctmgr output, this limit will not be enforced if set on the root association of a cluster.</p> <p><b>NOTE</b>: This limit only applies when using the Priority Multifactor plugin. The time is decayed using the value of PriorityDecayHalfLife or PriorityUsageResetPeriod as set in the slurm.conf. When this limit is reached all associated jobs running will be killed and all future jobs submitted with associations in the group will be delayed until they are able to run inside the limit.</p> </dd>
</dl>
<dl> 
<dt><b>MaxJobs</b>=&lt;<i>max_jobs</i>&gt;</dt> 
<dd>Maximum number of running jobs per user in this association. This is overridden if set directly on a user. Default is the cluster's limit. To clear an existing value, set a new value of -1.</dd>
</dl>
<dl> 
<dt><b>MaxJobsAccrue</b>=&lt;<i>max_jobs</i>&gt;</dt> 
<dd>Maximum number of pending jobs able to accrue age priority at any given time in this association. This is overridden if set directly on a user. Default is the cluster's limit. To clear an existing value, set a new value of -1.</dd>
</dl>
<dl> 
 
 
<dt><b>MaxSubmit</b>=&lt;<i>max_jobs</i>&gt;</dt> 
 
<dt><b>MaxSubmitJobs</b>=&lt;<i>max_jobs</i>&gt;</dt> 
<dd>Maximum number of jobs in a pending or running state at any time in this association. Default is the cluster's limit. To clear an existing value, set a new value of -1.</dd> 
 
 
<dt><b>MaxTRES</b>=TRES[+|-]=&lt;<i>max_TRES</i>&gt;[,TRES[+|-]=&lt;<i>max_TRES</i>&gt;,...]</dt> 
 
<dt><b>MaxTRESPJ</b>=TRES[+|-]=&lt;<i>max_TRES</i>&gt;[,TRES[+|-]=&lt;<i>max_TRES</i>&gt;,...]</dt> 
 
<dt><b>MaxTRESPerJob</b>=TRES[+|-]=&lt;<i>max_TRES</i>&gt;[,TRES[+|-]=&lt;<i>max_TRES</i>&gt;,...]</dt> 
<dd>Maximum number of TRES each job can use in this association. This is overridden if set directly on a user. Default is the cluster's limit. <p>Refer to the <b>TRES information</b> section below for further details.</p> </dd> 
 
 
<dt><b>MaxTRESMins</b>=TRES[+|-]=&lt;<i>minutes</i>&gt;[,TRES[+|-]=&lt;<i>minutes</i>&gt;,...]</dt> 
 
<dt><b>MaxTRESMinsPJ</b>=TRES[+|-]=&lt;<i>minutes</i>&gt;[,TRES[+|-]=&lt;<i>minutes</i>&gt;,...]</dt> 
 
<dt><b>MaxTRESMinsPerJob</b>=TRES[+|-]=&lt;<i>minutes</i>&gt;[,TRES[+|-]=&lt;<i>minutes</i>&gt;,...]</dt> 
<dd>Maximum number of TRES minutes each job can use in this association. This is overridden if set directly on a user. Default is the cluster's limit. <p>Refer to the <b>TRES information</b> section below for further details.</p> </dd> 
 
 
<dt><b>MaxTRESPN</b>=TRES[+|-]=&lt;<i>max_TRES</i>&gt;[,TRES[+|-]=&lt;<i>max_TRES</i>&gt;,...]</dt> 
 
<dt><b>MaxTRESPerNode</b>=TRES[+|-]=&lt;<i>max_TRES</i>&gt;[,TRES[+|-]=&lt;<i>max_TRES</i>&gt;,...]</dt> 
<dd>Maximum number of TRES each node in a job allocation can use in this association. This is overridden if set directly on a user. Default is the cluster's limit. <p>Refer to the <b>TRES information</b> section below for further details.</p> </dd> 
 
 
<dt><b>MaxWall</b>=&lt;<i>max_wall</i>&gt;</dt> 
 
<dt><b>MaxWallDurationPerJob</b>=&lt;<i>max_wall</i>&gt;</dt> 
<dd>Maximum wall clock time each job can use in this association. This is overridden if set directly on a user. Default is the cluster's limit. MaxWall format is &lt;min&gt; or &lt;min&gt;:&lt;sec&gt; or &lt;hr&gt;:&lt;min&gt;:&lt;sec&gt; or &lt;days&gt;-&lt;hr&gt;:&lt;min&gt;:&lt;sec&gt; or &lt;days&gt;-&lt;hr&gt;. The value is recorded in minutes with rounding as needed. To clear an existing value, set a new value of -1. <p><b>NOTE</b>: Changing this value will have no effect on any running jobs, but may update the default time limit for pending jobs.</p> </dd> 
 

</dl>
<dl> 
<dt><b>Priority</b></dt> 
<dd>Association priority factor to be used by the priority/multifactor plugin. This is overridden if set directly on a user. Unset by default, indicating that no extra priority is granted. To clear an existing value, set a new value of -1.</dd>
</dl>
<dl> 
<dt><b>QosLevel</b>&lt;<i>operator</i>&gt;&lt;<i>comma_separated_list_of_qos_names</i>&gt;</dt> 
<dd>List of QOS names available to jobs running in this association. To get a list of valid QOSs use 'sacctmgr list qos'. This value will override its parents value and push down to its children as the new default. Setting a QosLevel to '' (two single quotes with nothing between them) restores its default setting. You can also use the operator += and -= to add or remove certain QOSs from the QOS list. <p>Valid &lt;operator&gt; values include:</p> </dd>
</dl>
<p><b>=</b></p><p>Set <i>QosLevel</i> to the specified value. <b>NOTE</b>: the QOS that can be used at a given account in the hierarchy are inherited by the children of that account. By assigning QOS with the <b>=</b> sign only the assigned QOS can be used by the account and its children.</p><p><b>+=</b></p><p>Add the specified &lt;qos&gt; value to the current <i>QosLevel</i>. The account will have access to this QOS and any others previously assigned to it.</p><p><b>-=</b></p><p>Remove the specified &lt;qos&gt; value from the current <i>QosLevel</i>.</p> <dl> 
<dt>See the <b>EXAMPLES</b> section below.</dt> 

</dl> <h2>SPECIFICATIONS FOR ACCOUNTS</h2>
<p>Accounts can be created, modified, and deleted with sacctmgr. These options allow you to set the corresponding attributes or filter on them when querying for Accounts.</p>

<dl> 
<dt><b>Cluster</b>=&lt;<i>cluster</i>&gt;</dt> 
<dd>Specific cluster to add account to. Default is all in system.</dd>
</dl>
<dl> 
<dt><b>Description</b>=&lt;<i>description</i>&gt;</dt> 
<dd>An arbitrary string describing an account.</dd>
</dl>
<dl> 
<dt><b>Flags</b>=&lt;<i>flag</i>&gt;[,&lt;<i>flag</i>&gt;,...]</dt> 
<dd>Valid options are:</dd>
</dl> <dl> 
<dt><b>NoUsersAreCoords</b></dt> 
<dd>Remove the privilege <i>UsersAreCoords</i> sets.</dd> 
<dt><b>UsersAreCoords</b></dt> 
<dd>If set, all users in this account will have the coordinator status here and of any sub-account in it's hierarchy.</dd>
</dl>
<dl> 
<dt><b>Name</b>=&lt;<i>name</i>&gt;</dt> 
<dd>The name of an account. Note the name must be unique and can not be represent different accounts at different points in the account hierarchy.</dd>
</dl>
<dl> 
<dt><b>Organization</b>=&lt;<i>org</i>&gt;</dt> 
<dd>Organization to which the account belongs.</dd>
</dl>
<dl> 
<dt><b>Parent</b>=&lt;<i>parent</i>&gt;</dt> 
<dd>Parent account of this account. Default is the root account, a top level account.</dd>
</dl>
<dl> 
<dt><b>RawUsage</b>=&lt;<i>value</i>&gt;</dt> 
<dd>This allows an administrator to reset the raw usage accrued to an account. The only value currently supported is 0 (zero). This is a settable specification only - it cannot be used as a filter to list accounts.</dd>
</dl>
<dl> 
<dt><b>WithAssoc</b></dt> 
<dd>Display all associations for this account.</dd>
</dl>
<dl> 
<dt><b>WithCoord</b></dt> 
<dd>Display all coordinators for this account.</dd>
</dl>
<dl> 
<dt><b>WithDeleted</b></dt> 
<dd>Display information with previously deleted data. Accounts that are deleted within 24 hours of being created and did not have a job run in the account during that time will be removed from the database. Otherwise, the account will be marked as deleted and will be viewable with the <b>WithDeleted</b> flag.</dd>
</dl>
<p><b>NOTE</b>: If using the WithAssoc option you can also query against association specific information to view only certain associations this account may have. These extra options can be found in the <i>SPECIFICATIONS FOR ASSOCIATIONS</i> section. You can also use the general specifications list above in the <i>GENERAL SPECIFICATIONS FOR</i> <i>ASSOCIATION BASED ENTITIES</i> section.</p>
<dl> 
 

</dl> <h2>LIST/SHOW ACCOUNT FORMAT OPTIONS</h2>
<p>Fields you can display when viewing Account records by using the <i>format=</i> option. The default format is: <br/> Account,Description,Organization</p>

<dl> 
<dt><b>Account</b></dt> 
<dd>The name of an account.</dd>
</dl>
<dl> 
<dt><b>Description</b></dt> 
<dd>An arbitrary string describing an account.</dd>
</dl>
<dl> 
<dt><b>Flags</b></dt> 
<dd>Flags set on the account.</dd>
</dl>
<dl> 
<dt><b>Organization</b></dt> 
<dd>Organization to which the account belongs.</dd>
</dl>
<dl> 
<dt><b>Coordinators</b></dt> 
<dd>List of users that are a coordinator of the account. (Only filled in when using the WithCoordinator option.)</dd>
</dl>
<p><b>NOTE</b>: If using the WithAssoc option you can also view the information about the various associations the account may have on all the clusters in the system. The association information can be filtered. Note that all the accounts in the database will always be shown as filter only takes effect over the association data. The Association format fields are described in the <i>LIST/SHOW ASSOCIATION FORMAT OPTIONS</i> section.</p>
<dl> 
 

</dl> <h2>SPECIFICATIONS FOR ASSOCIATIONS</h2>
<p>Associations can be created, modified, and deleted with sacctmgr. These options allow you to set the corresponding attributes or filter on them when querying for Associations.</p>

<dl> 
<dt><b>Clusters</b>=&lt;<i>cluster_name</i>&gt;[,&lt;<i>cluster_name</i>&gt;,...]</dt> 
<dd>List the associations of the cluster(s).</dd>
</dl>
<dl> 
<dt><b>Accounts</b>=&lt;<i>account_name</i>&gt;[,&lt;<i>account_name</i>&gt;,...]</dt> 
<dd>List the associations of the account(s).</dd>
</dl>
<dl> 
<dt><b>Users</b>=&lt;<i>user_name</i>&gt;[,&lt;<i>user_name</i>&gt;,...]</dt> 
<dd>List the associations of the user(s).</dd>
</dl>
<dl> 
<dt><b>Partitions</b>=&lt;<i>partition_name</i>&gt;[,&lt;<i>partition_name</i>&gt;,...]</dt> 
<dd>List the associations of the partition(s).</dd>
</dl>
<p><b>NOTE</b>: Use Partitions=&quot;&quot; or Partitions='' with no other names listed when specifying the case where there is no partition. This can be useful when using a command with an entity that has associations with and without partitions. If given in a shell where the quotes will be consumed then they must be quoted themselves. For example: Partitions=\&quot;\&quot;.</p>
<p><b>NOTE</b>: You can also use the general specifications list above in the <i>GENERAL SPECIFICATIONS FOR ASSOCIATION BASED ENTITIES</i> section.</p>
<p><b>Other options unique for listing associations:</b></p>
<dl> 
 

</dl>
<dl> 
<dt><b>OnlyDefaults</b></dt> 
<dd>Display only associations that are default associations</dd>
</dl>
<dl> 
<dt><b>Tree</b></dt> 
<dd>Display account names in a hierarchical fashion.</dd>
</dl>
<dl> 
<dt><b>WithDeleted</b></dt> 
<dd>Display information with previously deleted data. Associations that are deleted within 24 hours of being created and did not have a job run in the association during that time will be removed from the database. Otherwise, the association will be marked as deleted and will be viewable with the <b>WithDeleted</b> flag.</dd>
</dl>
<dl> 
<dt><b>WithSubAccounts</b></dt> 
<dd>Display information with subaccounts. Only really valuable when used with the account= option. This will display all the subaccount associations along with the accounts listed in the option.</dd>
</dl>
<dl> 
<dt><b>WOLimits</b></dt> 
<dd>Display information without limit information. This is for a smaller default format of &quot;Cluster,Account,User,Partition&quot;.</dd>
</dl>
<dl> 
<dt><b>WOPInfo</b></dt> 
<dd>Display information without parent information (i.e. parent id, and parent account name). This option also implicitly sets the WOPLimits option.</dd>
</dl>
<dl> 
<dt><b>WOPLimits</b></dt> 
<dd>Display information without hierarchical parent limits (i.e. will only display limits where they are set instead of propagating them from the parent).</dd>
</dl> <h2>LIST/SHOW ASSOCIATION FORMAT OPTIONS</h2>
<p>Fields you can display when viewing Association records by using the <i>format=</i> option.</p>

<dl> 
<dt><b>Account</b></dt> 
<dd>The name of an account in the association.</dd>
</dl>
<dl> 
<dt><b>Cluster</b></dt> 
<dd>The name of a cluster in the association.</dd>
</dl>
<dl> 
<dt><b>DefaultQOS</b></dt> 
<dd>The QOS this association and its children will use by default if allowed in the <b>QosLevel</b> list mentioned below.</dd>
</dl>
<dl> 
 
 
<dt><b>Fairshare</b></dt> 
 
<dt><b>Share</b></dt> 
<dd>Allocated shares used for fairshare calculation. Can also be the string <i>parent</i>, which is interpreted differently if set on a user or on an account. If set on a user, the parent association is used for fairshare. If set on an account, that account's children will be effectively re-parented for fairshare calculations to the first parent of their parent that is not Fairshare=parent. Limits remain the same, only its fairshare value is affected.</dd> 
 

</dl>
<dl> 
<dt><b>Flags</b></dt> 
<dd>Flags set on the association.</dd>
</dl>
<dl> 
<dt><b>GrpJobs</b></dt> 
<dd>Maximum number of running jobs in aggregate for this association and its children.</dd>
</dl>
<dl> 
<dt><b>GrpJobsAccrue</b></dt> 
<dd>Maximum number of pending jobs in aggregate able to accrue age priority for this association and its children.</dd>
</dl>
<dl> 
 
 
<dt><b>GrpSubmit</b></dt> 
 
<dt><b>GrpSubmitJobs</b></dt> 
<dd>Maximum number of jobs in a pending or running state at any time in aggregate for this association and its children.</dd> 
 

</dl>
<dl> 
<dt><b>GrpTRES</b></dt> 
<dd>Maximum number of TRES able to be allocated by running jobs in aggregate for this association and its children.</dd>
</dl>
<dl> 
<dt><b>GrpTRESMins</b></dt> 
<dd>Maximum number of TRES minutes that can possibly be used by past, present, and future jobs in this association and its children.</dd>
</dl>
<dl> 
<dt><b>GrpTRESRunMins</b></dt> 
<dd>Maximum number of TRES minutes able to be allocated by running jobs in this association and its children. This takes into consideration time limit of running jobs and consumes it. If the limit is reached no new jobs are started until other jobs finish to allow time to free up.</dd>
</dl>
<dl> 
<dt><b>GrpWall</b></dt> 
<dd>Maximum wall clock time able to be allocated by running jobs in aggregate in this association and its children.</dd>
</dl>
<dl> 
<dt><b>ID</b></dt> 
<dd>The id of the association.</dd>
</dl>
<dl> 
<dt><b>Lineage</b></dt> 
<dd>Complete path up the hierarchy to the root association.</dd>
</dl>
<dl> 
<dt><b>MaxJobs</b></dt> 
<dd>Maximum number of running jobs per user.</dd>
</dl>
<dl> 
<dt><b>MaxJobsAccrue</b></dt> 
<dd>Maximum number of pending jobs able to accrue age priority at any given time.</dd>
</dl>
<dl> 
 
 
<dt><b>MaxSubmit</b></dt> 
 
<dt><b>MaxSubmitJobs</b></dt> 
<dd>Maximum number of jobs in a pending or running state at any time.</dd> 
 
 
<dt><b>MaxTRES</b></dt> 
 
<dt><b>MaxTRESPJ</b></dt> 
 
<dt><b>MaxTRESPerJob</b></dt> 
<dd>Maximum number of TRES each job can use.</dd> 
 
 
<dt><b>MaxTRESMins</b></dt> 
 
<dt><b>MaxTRESMinsPJ</b></dt> 
 
<dt><b>MaxTRESMinsPerJob</b></dt> 
<dd>Maximum number of TRES minutes each job can use.</dd> 
 
 
<dt><b>MaxTRESPN</b></dt> 
 
<dt><b>MaxTRESPerNode</b></dt> 
<dd>Maximum number of TRES each node in a job allocation can use.</dd> 
 
 
<dt><b>MaxWall</b></dt> 
 
<dt><b>MaxWallDurationPerJob</b></dt> 
<dd>Maximum wall clock time each job can use.</dd> 
 

</dl>
<dl> 
<dt><b>ParentID</b></dt> 
<dd>The association id of the parent of this association.</dd>
</dl>
<dl> 
<dt><b>ParentName</b></dt> 
<dd>The account name of the parent of this association.</dd>
</dl>
<dl> 
<dt><b>Partition</b></dt> 
<dd>The name of a partition in the association.</dd>
</dl>
<dl> 
<dt><b>Priority</b></dt> 
<dd>Association priority factor to be used by the priority/multifactor plugin.</dd>
</dl>
<dl> 
<dt><b>Qos</b></dt> 
<dd>Valid QOSs for this association.</dd>
</dl>
<dl> 
<dt><b>QosRaw</b></dt> 
<dd>Numeric IDs of valid QOSs for this association.</dd>
</dl>
<dl> 
<dt><b>User</b></dt> 
<dd>The name of a user in the association.</dd>
</dl>
<dl> 
<dt><b>WithRawQOSLevel</b></dt> 
<dd>Display QosLevel in an unevaluated raw format, consisting of a comma-separated list of QOS names prepended with '' (nothing), '+' or '-' for the association. QOS names without +/- prepended were assigned (ie, sacctmgr modify ... set QosLevel=qos_name) for the entity listed or on one of its parents in the hierarchy. QOS names with +/- prepended indicate the QOS was added/filtered (ie, sacctmgr modify ... set QosLevel=[+-]qos_name) for the entity listed or on one of its parents in the hierarchy. Including WOPLimits will show exactly where each QOS was assigned, added or filtered in the hierarchy.</dd>
</dl> <h2>SPECIFICATIONS FOR CLUSTERS</h2>
<p>Clusters can be created, modified, and deleted with sacctmgr. These options allow you to set the corresponding attributes or filter on them when querying for Clusters.</p>

<dl> 
<dt><b>Classification</b>=&lt;<i>classification</i>&gt;</dt> 
<dd>Type of machine, current classifications are capability, capacity and capapacity.</dd>
</dl>
<dl> 
<dt><b>Features</b>[+|-]=&lt;<i>comma_separated_list_of_feature_names</i>&gt;</dt> 
<dd>Features that are specific to the cluster. Federated jobs can be directed to clusters that contain the job requested features. <p>To add or remove individual features, use the += or -= operators. To clear all existing features, set a new value of '' (two single quotes with nothing between them).</p> </dd>
</dl>
<dl> 
<dt><b>Federation</b>=&lt;<i>federation</i>&gt;</dt> 
<dd>The federation that this cluster should be a member of. A cluster can only be a member of one federation at a time.</dd>
</dl>
<dl> 
<dt><b>FedState</b>=&lt;<i>state</i>&gt;</dt> 
<dd>The state of the cluster in the federation. <br/> Valid states are:</dd>
</dl> <dl> 
<dt><b>ACTIVE</b></dt> 
<dd>Cluster will actively accept and schedule federated jobs.</dd>
</dl>
<dl> 
<dt><b>INACTIVE</b></dt> 
<dd>Cluster will not schedule or accept any jobs.</dd>
</dl>
<dl> 
<dt><b>DRAIN</b></dt> 
<dd>Cluster will not accept any new jobs and will let existing federated jobs complete.</dd>
</dl>
<dl> 
<dt><b>DRAIN+REMOVE</b></dt> 
<dd>Cluster will not accept any new jobs and will remove itself from the federation once all federated jobs have completed. When removed from the federation, the cluster will accept jobs as a non-federated cluster.</dd>
</dl>
<dl> 
<dt><b>Name</b>=&lt;<i>name</i>&gt;</dt> 
<dd>The name of a cluster. This should be equal to the <i>ClusterName</i> parameter in the <i>slurm.conf</i> configuration file for some Slurm-managed cluster.</dd>
</dl>
<dl> 
<dt><b>RPC</b>=&lt;<i>rpc_list</i>&gt;</dt> 
<dd>Comma-separated list of numeric RPC values.</dd>
</dl>
<dl> 
<dt><b>WithDeleted</b></dt> 
<dd>Display information with previously deleted data. Clusters that are deleted within 24 hours of being created and did not have a job run in the cluster during that time will be removed from the database. Otherwise, the cluster will be marked as deleted and will be viewable with the <b>WithDeleted</b> flag.</dd>
</dl>
<dl> 
<dt><b>WithFed</b></dt> 
<dd>Appends federation related columns to default format options (e.g. Federation,ID,Features,FedState).</dd>
</dl>
<dl> 
<dt><b>WOLimits</b></dt> 
<dd>Display information without limit information. This is for a smaller default format of Cluster,ControlHost,ControlPort,RPC</dd>
</dl>
<p><b>NOTE</b>: You can also use the general specifications list above in the <i>GENERAL SPECIFICATIONS FOR ASSOCIATION BASED ENTITIES</i> section.</p>
<dl> 
 

</dl> <h2>LIST/SHOW CLUSTER FORMAT OPTIONS</h2>
<p>Fields you can display when viewing Cluster records by using the <i>format=</i> option.</p>

<dl> 
<dt><b>Classification</b></dt> 
<dd>Type of machine, i.e. capability, capacity or capapacity.</dd>
</dl>
<dl> 
<dt><b>Cluster</b></dt> 
<dd>The name of the cluster.</dd>
</dl>
<dl> 
<dt><b>ControlHost</b></dt> 
<dd>When a slurmctld registers with the database the ip address of the controller is placed here.</dd>
</dl>
<dl> 
<dt><b>ControlPort</b></dt> 
<dd>When a slurmctld registers with the database the port the controller is listening on is placed here.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 
<dd>The list of features on the cluster (if any).</dd>
</dl>
<dl> 
<dt><b>Federation</b></dt> 
<dd>The name of the federation this cluster is a member of (if any).</dd>
</dl>
<dl> 
<dt><b>FedState</b></dt> 
<dd>The state of the cluster in the federation (if a member of one).</dd>
</dl>
<dl> 
<dt><b>FedStateRaw</b></dt> 
<dd>Numeric value of the name of the FedState.</dd>
</dl>
<dl> 
<dt><b>Flags</b></dt> 
<dd>Attributes possessed by the cluster. Current flags include Cray, External and MultipleSlurmd. <p>External clusters are registration only clusters. A slurmctld can designate an external slurmdbd with the <i>AccountingStorageExternalHost</i> slurm.conf option. This allows a slurmctld to register to an external slurmdbd so that clusters attached to the external slurmdbd can communicate with the external cluster with Slurm commands.</p> </dd>
</dl>
<dl> 
<dt><b>ID</b></dt> 
<dd>The ID assigned to the cluster when a member of a federation. This ID uniquely identifies the cluster and its jobs in the federation.</dd>
</dl>
<dl> 
<dt><b>NodeCount</b></dt> 
<dd>The current count of nodes associated with the cluster.</dd>
</dl>
<dl> 
<dt><b>NodeNames</b></dt> 
<dd>The current Nodes associated with the cluster.</dd>
</dl>
<dl> 
<dt><b>RPC</b></dt> 
<dd>When a slurmctld registers with the database the rpc version the controller is running is placed here.</dd>
</dl>
<dl> 
<dt><b>TRES</b></dt> 
<dd>Trackable RESources (Billing, BB (Burst buffer), CPU, Energy, GRES, License, Memory, and Node) this cluster is accounting for.  </dd>
</dl>
<p><b>NOTE</b>: You can also view the information about the root association for the cluster. The Association format fields are described in the <i>LIST/SHOW ASSOCIATION FORMAT OPTIONS</i> section.</p>
<dl> 
 

</dl> <h2>SPECIFICATIONS FOR COORDINATOR</h2>
<p>Coordinators can be created, modified, and deleted with sacctmgr. These options allow you to set the corresponding attributes or filter on them when querying for Coordinators.</p>

<dl> 
<dt><b>Account</b>=&lt;<i>account_name</i>&gt;[,&lt;<i>account_name</i>&gt;,...]</dt> 
<dd>Account name to add this user as a coordinator to.</dd>
</dl>
<dl> 
<dt><b>Names</b>=&lt;<i>user_name</i>&gt;[,&lt;<i>user_name</i>&gt;,...]</dt> 
<dd>Names of coordinators.</dd>
</dl>
<p><b>NOTE</b>: To list coordinators use the WithCoordinator options with list account or list user.</p>
<dl> 
 

</dl> <h2>SPECIFICATIONS FOR EVENTS</h2>
<p>Events are automatically generated and sent to slurmdbd to be stored. These are options you can specify to filter for specific types of events.</p>

<dl> 
<dt><b>All_Clusters</b></dt> 
<dd>Shortcut to get information on all clusters.</dd>
</dl>
<dl> 
<dt><b>All_Time</b></dt> 
<dd>Shortcut to get time period for all time.</dd>
</dl>
<dl> 
<dt><b>Clusters</b>=&lt;<i>cluster_name</i>&gt;[,&lt;<i>cluster_name</i>&gt;,...]</dt> 
<dd>List the events of the cluster(s). Default is the cluster where the command was run.</dd>
</dl>
<dl> 
<dt><b>CondFlags</b>=&lt;<i>flag</i>&gt;[,&lt;<i>flag</i>&gt;,...]</dt> 
<dd>Optional list of flags to filter events by. <br/> Valid options are:</dd>
</dl> <dl> 
<dt><b>Open</b></dt> 
<dd>If set, only open node events (currently down) will be returned.</dd>
</dl>
<dl> 
<dt><b>End</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Period ending of events. Default is now. <br/> Valid time formats are:</dd>
</dl> <p>HH:MM[:SS] [AM|PM] <br/> MMDD[YY] or MM/DD[/YY] or MM.DD[.YY] <br/> MM/DD[/YY]-HH:MM[:SS] <br/> YYYY-MM-DD[THH:MM[:SS]] <br/> now[{+|-}<i>count</i>[seconds(default)|minutes|hours|days|weeks]]</p> <dl> 
 

</dl>
<dl> 
<dt><b>Event</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Specific types of events to look for. Valid options are Cluster or Node. The default is both.</dd>
</dl>
<dl> 
<dt><b>MaxCPUs</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Max number of CPUs affected by an event.</dd>
</dl>
<dl> 
<dt><b>MinCPUs</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Min number of CPUs affected by an event.</dd>
</dl>
<dl> 
<dt><b>Nodes</b>=&lt;<i>node_name</i>&gt;[,&lt;<i>node_name</i>&gt;,...]</dt> 
<dd>Node names affected by an event.</dd>
</dl>
<dl> 
<dt><b>Reason</b>=&lt;<i>reason</i>&gt;[,&lt;<i>reason</i>&gt;,...]</dt> 
<dd>Reason associated with a node going down. A reason that contains a space should be surrounded by quotes.</dd>
</dl>
<dl> 
<dt><b>Start</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Period start of events. Default is 00:00:00 of previous day, unless states are given with the States=&lt;spec&gt; events. If this is the case the default behavior is to return events currently in the states specified. <br/> Valid time formats are:</dd>
</dl>
<p>HH:MM[:SS] [AM|PM]
<br/>
MMDD[YY] or MM/DD[/YY] or MM.DD[.YY]
<br/>
MM/DD[/YY]-HH:MM[:SS]
<br/>
YYYY-MM-DD[THH:MM[:SS]]
<br/>
now[{+|-}<i>count</i>[seconds(default)|minutes|hours|days|weeks]]</p>
<dl> 
 

</dl>
<dl> 
<dt><b>States</b>=&lt;<i>state</i>&gt;[,&lt;<i>state</i>&gt;,...]</dt> 
<dd>State of a node in a node event. If this is set, the event type is set automatically to Node.</dd>
</dl>
<dl> 
<dt><b>User</b>=&lt;<i>user_name</i>&gt;[,&lt;<i>user_name</i>&gt;,...]</dt> 
<dd>Query against users who set the event. If this is set, the event type is set automatically to Node since only the slurm user can perform a cluster event.</dd>
</dl> <h2>LIST/SHOW EVENT FORMAT OPTIONS</h2>
<p>Fields you can display when viewing Event records by using the <i>format=</i> option. The default format is: <br/> Cluster,NodeName,TimeStart,TimeEnd,State,Reason,User</p>

<dl> 
<dt><b>Cluster</b></dt> 
<dd>The name of the cluster event happened on.</dd>
</dl>
<dl> 
<dt><b>ClusterNodes</b></dt> 
<dd>The hostlist of nodes on a cluster in a cluster event.</dd>
</dl>
<dl> 
<dt><b>Duration</b></dt> 
<dd>Time period the event was around for.</dd>
</dl>
<dl> 
<dt><b>End</b></dt> 
<dd>Period when event ended.</dd>
</dl>
<dl> 
<dt><b>Event</b></dt> 
<dd>Name of the event.</dd>
</dl>
<dl> 
<dt><b>EventRaw</b></dt> 
<dd>Numeric value of the name of the event.</dd>
</dl>
<dl> 
<dt><b>NodeName</b></dt> 
<dd>The node affected by the event. In a cluster event, this is blank.</dd>
</dl>
<dl> 
<dt><b>Reason</b></dt> 
<dd>The reason an event happened.</dd>
</dl>
<dl> 
<dt><b>Start</b></dt> 
<dd>Period when event started.</dd>
</dl>
<dl> 
<dt><b>State</b></dt> 
<dd>On a node event this is the formatted state of the node during the event.</dd>
</dl>
<dl> 
<dt><b>StateRaw</b></dt> 
<dd>On a node event this is the numeric value of the state of the node during the event.</dd>
</dl>
<dl> 
<dt><b>TRES</b></dt> 
<dd>Number of TRES involved with the event.</dd>
</dl>
<dl> 
<dt><b>User</b></dt> 
<dd>On a node event this is the user who caused the event to happen.</dd>
</dl> <h2>SPECIFICATIONS FOR FEDERATION</h2>
<p>Federations can be created, modified, and deleted with sacctmgr. These options allow you to set the corresponding attributes or filter on them when querying for Federations.</p>

<dl> 
<dt><b>Clusters</b>[+|-]=&lt;<i>cluster_name</i>&gt;[,&lt;<i>cluster_name</i>&gt;,...]</dt> 
<dd>List of clusters to add/remove to a federation. A blank value (e.g. clusters=) will remove all federations for the federation. <b>NOTE</b>: A cluster can only be a member of one federation.</dd>
</dl>
<dl> 
<dt><b>Name</b>=&lt;<i>name</i>&gt;</dt> 
<dd>The name of the federation.</dd>
</dl>
<dl> 
<dt><b>Tree</b></dt> 
<dd>Display federations in a hierarchical fashion.</dd>
</dl>
<dl> 
<dt><b>WithDeleted</b></dt> 
<dd>Display information with previously deleted data. Federations that are deleted within 24 hours of being created will be removed from the database. Federations that were created more than 24 hours prior to the deletion request are just marked as deleted and will be viewable with the <b>WithDeleted</b> flag.</dd>
</dl> <h2>LIST/SHOW FEDERATION FORMAT OPTIONS</h2>
<p>Fields you can display when viewing Federation records by using the <i>format=</i> option. The default format is: <br/> Federation,Cluster,Features,FedState</p>

<dl> 
<dt><b>Cluster</b></dt> 
<dd>Name of the cluster that is a member of the federation.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 
<dd>The list of features on the cluster.</dd>
</dl>
<dl> 
<dt><b>Federation</b></dt> 
<dd>The name of the federation.</dd>
</dl>
<dl> 
<dt><b>FedState</b></dt> 
<dd>The state of the cluster in the federation.</dd>
</dl>
<dl> 
<dt><b>FedStateRaw</b></dt> 
<dd>Numeric value of the name of the FedState.</dd>
</dl>
<dl> 
<dt><b>Index</b></dt> 
<dd>The index of the cluster in the federation.</dd>
</dl> <h2>SPECIFICATIONS FOR INSTANCES</h2>
<p>Information about cloud node instances is sent to slurmdbd to be stored. These are options you can specify to filter for specific instances.</p>

<dl> 
<dt><b>Clusters</b>=&lt;<i>cluster_name</i>&gt;[,&lt;<i>cluster_name</i>&gt;,...]</dt> 
<dd>Name of the cluster that the instance ran on. Default is the cluster where the command was run.</dd>
</dl>
<dl> 
<dt><b>End</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Period ending of instances. Default is now. <p>Valid time formats are: <br/> HH:MM[:SS] [AM|PM] <br/> MMDD[YY] or MM/DD[/YY] or MM.DD[.YY] <br/> MM/DD[/YY]-HH:MM[:SS] <br/> YYYY-MM-DD[THH:MM[:SS]] <br/> now[{+|-}<i>count</i>[seconds(default)|minutes|hours|days|weeks]]</p> </dd>
</dl>
<dl> 
<dt><b>Extra</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Arbitrary string associated with node during life of the instance.</dd>
</dl>
<dl> 
<dt><b>InstanceId</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Cloud instance ID.</dd>
</dl>
<dl> 
<dt><b>InstanceType</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Cloud instance type.</dd>
</dl>
<dl> 
<dt><b>Nodes</b>=&lt;<i>node_name</i>&gt;[,&lt;<i>node_name</i>&gt;,...]</dt> 
<dd>The node on which the instance ran.</dd>
</dl>
<dl> 
<dt><b>Start</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Period start of instances. Default is 00:00:00 of previous day. <p>Valid time formats are: <br/> HH:MM[:SS] [AM|PM] <br/> MMDD[YY] or MM/DD[/YY] or MM.DD[.YY] <br/> MM/DD[/YY]-HH:MM[:SS] <br/> YYYY-MM-DD[THH:MM[:SS]] <br/> now[{+|-}<i>count</i>[seconds(default)|minutes|hours|days|weeks]]</p> </dd>
</dl> <h2>LIST/SHOW INSTANCE FORMAT OPTIONS</h2>
<p>Fields you can display when viewing Instance records by using the <i>format=</i> option. The default format is: <br/> Cluster,NodeName,Start,End,InstanceID,InstanceType,Extra</p>

<dl> 
<dt><b>Cluster</b></dt> 
<dd>Name of the cluster that the instance ran on.</dd>
</dl>
<dl> 
<dt><b>End</b></dt> 
<dd>Time when instance ended.</dd>
</dl>
<dl> 
<dt><b>Extra</b></dt> 
<dd>Arbitrary string associated with node during life of the instance.</dd>
</dl>
<dl> 
<dt><b>InstanceId</b></dt> 
<dd>Cloud instance ID.</dd>
</dl>
<dl> 
<dt><b>InstanceType</b></dt> 
<dd>Cloud instance type.</dd>
</dl>
<dl> 
<dt><b>NodeName</b></dt> 
<dd>The node on which the instance ran.</dd>
</dl>
<dl> 
<dt><b>Start</b></dt> 
<dd>Time when instance started.</dd>
</dl> <h2>SPECIFICATIONS FOR JOB</h2>
<p>Job information is automatically sent to slurmdbd to be stored. These are options you can specify to filter for specific jobs. There are also some attributes you can modify for a job record.</p>

<dl> 
<dt><b>AdminComment</b>=&lt;<i>admin_comment</i>&gt;</dt> 
<dd>Arbitrary descriptive string. Can only be modified by a Slurm administrator. To clear an existing value, set a new value of '' (two single quotes with nothing between them).</dd>
</dl>
<dl> 
<dt><b>Comment</b>=&lt;<i>comment</i>&gt;</dt> 
<dd>The job's comment string when the AccountingStoreFlags parameter in the slurm.conf file contains 'job_comment'. The user can only modify the comment string of their own job. To clear an existing value, set a new value of '' (two single quotes with nothing between them).</dd>
</dl>
<dl> 
<dt><b>Cluster</b>=&lt;<i>cluster_list</i>&gt;</dt> 
<dd>List of clusters to alter jobs on, defaults to local cluster.</dd>
</dl>
<dl> 
<dt><b>DerivedExitCode</b>=&lt;<i>derived_exit_code</i>&gt;</dt> 
<dd>The derived exit code can be modified after a job completes based on the user's judgment of whether the job succeeded or failed. The user can only modify the derived exit code of their own job.</dd>
</dl>
<dl> 
<dt><b>EndTime</b></dt> 
<dd>Jobs must end before this time to be modified. Format output is, YYYY-MM-DDTHH:MM:SS, unless changed through the SLURM_TIME_FORMAT environment variable.</dd>
</dl>
<dl> 
<dt><b>Extra</b>=&lt;<i>extra</i>&gt;</dt> 
<dd>The job's extra string when the AccountingStoreFlags parameter in the slurm.conf file contains 'job_extra'. The user can only modify the extra string of their own job. To clear an existing value, set a new value of '' (two single quotes with nothing between them).</dd>
</dl>
<dl> 
<dt><b>JobID</b>=&lt;<i>jobid_list</i>&gt;</dt> 
<dd>The id of the job to change. Not needed if altering multiple jobs using wckey specification.</dd>
</dl>
<dl> 
<dt><b>NewWCKey</b>=&lt;<i>new_wckey</i>&gt;</dt> 
<dd>Use to rename a wckey on job(s) in the accounting database</dd>
</dl>
<dl> 
<dt><b>StartTime</b></dt> 
<dd>Jobs must start at or after this time to be modified in the same format as <b>EndTime</b>.</dd>
</dl>
<dl> 
<dt><b>SystemComment</b>=&lt;<i>system_comment</i>&gt;</dt> 
<dd>Arbitrary descriptive string, usually managed by the BurstBufferPlugin. Can only be modified by a Slurm administrator. To clear an existing value, set a new value of '' (two single quotes with nothing between them).</dd>
</dl>
<dl> 
<dt><b>TRES</b>=&lt;<i>tres_name=value</i>&gt;</dt> 
<dd>Use to set or modify a TRES on job(s) in the accounting database that have already completed. <p><b>WARNING</b>: This is permanent, the original value will be lost afterwards.</p> </dd>
</dl>
<dl> 
<dt><b>User</b>=&lt;<i>user_list</i>&gt;</dt> 
<dd>Used to specify the jobs of users jobs to alter.</dd>
</dl>
<dl> 
<dt><b>WCKey</b>=&lt;<i>wckey_list</i>&gt;</dt> 
<dd>Used to specify the wckeys to alter.</dd>
</dl>
<p>The <i>AdminComment</i>, <i>Comment</i>, <i>DerivedExitCode</i>, <i>Extra</i>, <i>SystemComment</i>, and <i>WCKey</i> fields are the only fields of a job record in the database that can be modified after job completion.</p>
<dl> 
 

</dl> <h2>LIST/SHOW JOB FORMAT OPTIONS</h2>
<p>The <b>sacct</b> command is the exclusive command to display job records from the Slurm database.</p>
 <h2>SPECIFICATIONS FOR QOS</h2>
<p>A QOS can be created, modified, and deleted with sacctmgr. These options allow you to set the corresponding attributes or filter on them when querying for a QOS.</p>
<p><b>NOTE</b>: The group limits (GrpJobs, GrpTRES, etc.) are tested when a job is being considered for being allocated resources. If starting a job would cause any of its group limit to be exceeded, that job will not be considered for scheduling even if that job might preempt other jobs which would release sufficient group resources for the pending job to be initiated.</p>
<p><b>NOTE</b>: All TRES options (GrpTRES, MaxTRES, etc.) can also use the same &quot;[+|-]=&quot; syntax available for association-based entities.</p>

<dl> 
<dt><b>Description</b></dt> 
<dd>An arbitrary string describing a QOS. Can only be modified by a Slurm administrator.</dd>
</dl>
<dl> 
<dt><b>Flags</b></dt> 
<dd>Used by the slurmctld to override or enforce certain characteristics. To add or remove individual flags, use the += or -= operators. To clear all existing flags, set a new value of -1. <br/> Valid options are</dd>
</dl> <dl> 
<dt><b>DenyOnLimit</b></dt> 
<dd>If set, jobs using this QOS will be rejected at submission time if they do not conform to the QOS 'Max' or 'Min' limits as stand-alone jobs. Jobs that exceed these limits when other jobs are considered, but conform to the limits when considered individually will not be rejected. Instead they will pend until resources are available. Group limits (e.g. <b>GrpTRES</b>) will also be treated like 'Max' limits (e.g. <b>MaxTRESPerNode</b>) and jobs will be denied if they would violate the limit as stand-alone jobs. This currently only applies to QOS and Association limits.</dd>
</dl>
<dl> 
<dt><b>EnforceUsageThreshold</b></dt> 
<dd>If set, and the QOS also has a UsageThreshold, any jobs submitted with this QOS that fall below the UsageThreshold will be held until their Fairshare Usage goes above the Threshold.</dd>
</dl>
<dl> 
<dt><b>NoDecay</b></dt> 
<dd>If set, this QOS will not have its GrpTRESMins, GrpWall and UsageRaw decayed by the slurm.conf PriorityDecayHalfLife or PriorityUsageResetPeriod settings. This allows a QOS to provide aggregate limits that, once consumed, will not be replenished automatically. Such a QOS will act as a time-limited quota of resources for an association that has access to it. Account/user usage will still be decayed for associations using the QOS. The QOS GrpTRESMins and GrpWall limits can be increased or the QOS RawUsage value reset to 0 (zero) to again allow jobs submitted with this QOS to be queued (if DenyOnLimit is set) or run (pending with QOSGrp{TRES}MinutesLimit or QOSGrpWallLimit reasons, where {TRES} is some type of trackable resource).</dd>
</dl>
<dl> 
<dt><b>NoReserve</b></dt> 
<dd>If set and backfill scheduling is used, jobs using this QOS will not reserve resources in the backfill schedule's map of resources allocated through time. This flag is intended for use with a QOS that may be preempted by jobs associated with all other QOS (e.g use with a &quot;standby&quot; QOS). If this flag is used with a QOS which can not be preempted by all other QOS, it could result in starvation of larger jobs.</dd>
</dl>
<dl> 
<dt><b>OverPartQOS</b></dt> 
<dd>If set, jobs using this QOS will be able to override any limits used by the requested partition's QOS limits.</dd>
</dl>
<dl> 
<dt><b>PartitionMaxNodes</b></dt> 
<dd>If set, jobs using this QOS will be able to override the requested partition's MaxNodes limit.</dd>
</dl>
<dl> 
<dt><b>PartitionMinNodes</b></dt> 
<dd>If set, jobs using this QOS will be able to override the requested partition's MinNodes limit.</dd>
</dl>
<dl> 
<dt><b>PartitionTimeLimit</b></dt> 
<dd>If set, jobs using this QOS will be able to override the requested partition's TimeLimit.</dd>
</dl>
<dl> 
<dt><b>Relative</b></dt> 
<dd>If set, the QOS limits will be treated as percentages of the cluster or partition instead of absolute limits (numbers should be less than 100). The controller should be restarted or reconfigured after adding the <i>Relative</i> flag to the QOS. <br/> If this is used as a partition QOS:</dd>
</dl> <p>1. Limits will be calculated relative to the partition's resources. <br/> 2. Only one partition may have this QOS as its partition QOS. <br/> 3. Jobs will not be allowed to use it as a normal QOS.</p>
<p>Additional details are in the QOS documentation at &lt;https://slurm.schedmd.com/qos.html&gt;.</p><dl> 
 

</dl>
<dl> 
<dt><b>RequiresReservation</b></dt> 
<dd>If set, jobs using this QOS must designate a reservation when submitting a job. This option can be useful in restricting usage of a QOS that may have greater preemptive capability or additional resources to be allowed only within a reservation.</dd>
</dl>
<dl> 
<dt><b>UsageFactorSafe</b></dt> 
<dd>If set and <i>AccountingStorageEnforce</i> includes <i>Safe</i>, jobs will only be able to run if the job can run to completion with the <i>UsageFactor</i> applied.</dd>
</dl>
<dl> 
<dt><b>GraceTime</b></dt> 
<dd>Preemption grace time in seconds to be extended to a job which has been selected for preemption. The default value is zero, meaning no preemption grace time is allowed on this QOS. This value is only applicable for QOS <i>PreemptMode=CANCEL</i> and <i>PreemptMode=REQUEUE</i>. <p><b>NOTE</b>: A job selected for preemption that exits before <i>GraceTime</i> expires will be handled according to <i>PreemptMode</i> regardless of why it exited (most visible if <i>PreemptMode=REQUEUE</i>). Slurm cannot distinguish between an exit caused by the preemption signal and an unrelated exit that occurs within <i>GraceTime</i>.</p> </dd>
</dl>
<dl> 
<dt><b>GrpJobs</b></dt> 
<dd>Maximum number of running jobs in aggregate for this QOS. To clear an existing value, set a new value of -1.</dd>
</dl>
<dl> 
<dt><b>GrpJobsAccrue</b></dt> 
<dd>Maximum number of pending jobs in aggregate able to accrue age priority for this QOS. This limit only applies to the job's QOS and not the partition's QOS. To clear an existing value, set a new value of -1.</dd>
</dl>
<dl> 
 
 
<dt><b>GrpSubmit</b></dt> 
 
<dt><b>GrpSubmitJobs</b></dt> 
<dd>Maximum number of jobs in a pending or running state at any time in aggregate for this QOS. To clear an existing value, set a new value of -1.</dd> 
 

</dl>
<dl> 
<dt><b>GrpTRES</b></dt> 
<dd>Maximum number of TRES able to be allocated by running jobs in aggregate for this QOS. <p>Refer to the <b>TRES information</b> section below for further details.</p> </dd>
</dl>
<dl> 
<dt><b>GrpTRESMins</b></dt> 
<dd>Maximum number of TRES minutes that can possibly be used by past, present, and future jobs with this QOS. <p>Refer to the <b>TRES information</b> section below for further details.</p> <p><b>NOTE</b>: This limit only applies when using the Priority Multifactor plugin. The time is decayed using the value of PriorityDecayHalfLife or PriorityUsageResetPeriod as set in the slurm.conf. When this limit is reached all associated jobs running will be killed and all future jobs submitted with this QOS will be delayed until they are able to run inside the limit.</p> </dd>
</dl>
<dl> 
<dt><b>GrpTRESRunMins</b></dt> 
<dd>Maximum number of TRES minutes able to be allocated by running jobs with this QOS. This takes into consideration time limit of running jobs and consumes it. If the limit is reached no new jobs are started until other jobs finish to allow time to free up. <p>Refer to the <b>TRES information</b> section below for further details.</p> </dd>
</dl>
<dl> 
<dt><b>GrpWall</b></dt> 
<dd>Maximum wall clock time able to be allocated by running jobs in aggregate for this QOS. If this limit is reached, job submissions will be denied and the running jobs will be killed. GrpWall format is &lt;min&gt; or &lt;min&gt;:&lt;sec&gt; or &lt;hr&gt;:&lt;min&gt;:&lt;sec&gt; or &lt;days&gt;-&lt;hr&gt;:&lt;min&gt;:&lt;sec&gt; or &lt;days&gt;-&lt;hr&gt;. The value is recorded in minutes with rounding as needed. To clear an existing value, set a new value of -1. <p><b>NOTE</b>: This limit only applies when using the Priority Multifactor plugin. The time is decayed using the value of PriorityDecayHalfLife or PriorityUsageResetPeriod as set in the slurm.conf. When this limit is reached all associated jobs running will be killed and all future jobs submitted with this QOS will be delayed until they are able to run inside the limit.</p> </dd>
</dl>
<dl> 
<dt><b>LimitFactor</b></dt> 
<dd>A float that is factored into an association's [Grp|Max]TRES limits. For example, if the LimitFactor is 2, then an association with a GrpTRES of 30 CPUs, would be allowed to allocate 60 CPUs when running under this QOS. To clear an existing value, set a new value of -1. <b>NOTE</b>: This factor is only applied to associations running in this QOS and is not applied to any limits in the QOS itself.</dd>
</dl>
<dl> 
 
 
<dt><b>MaxJobsAccruePA</b></dt> 
 
<dt><b>MaxJobsAccruePerAccount</b></dt> 
<dd>Maximum number of pending jobs an account (or subacct) can have accruing age priority at any given time. This limit only applies to the job's QOS and not the partition's QOS. To clear an existing value, set a new value of -1.</dd> 
 
 
<dt><b>MaxJobsAccruePU</b></dt> 
 
<dt><b>MaxJobsAccruePerUser</b></dt> 
<dd>Maximum number of pending jobs a user can have accruing age priority at any given time. This limit only applies to the job's QOS and not the partition's QOS. To clear an existing value, set a new value of -1.</dd> 
 
 
<dt><b>MaxJobsPA</b></dt> 
 
<dt><b>MaxJobsPerAccount</b></dt> 
<dd>Maximum number of running jobs per account. To clear an existing value, set a new value of -1.</dd> 
 
 
<dt><b>MaxJobsPU</b></dt> 
 
<dt><b>MaxJobsPerUser</b></dt> 
<dd>Maximum number of running jobs per user. To clear an existing value, set a new value of -1.</dd> 
 
 
<dt><b>MaxSubmitJobsPA</b></dt> 
 
<dt><b>MaxSubmitJobsPerAccount</b></dt> 
<dd>Maximum number of jobs in a pending or running state per account. To clear an existing value, set a new value of -1.</dd> 
 
 
<dt><b>MaxSubmitJobsPU</b></dt> 
 
<dt><b>MaxSubmitJobsPerUser</b></dt> 
<dd>Maximum number of jobs in a pending or running state per user. To clear an existing value, set a new value of -1.</dd> 
 
 
<dt><b>MaxTRES</b></dt> 
 
<dt><b>MaxTRESPJ</b></dt> 
 
<dt><b>MaxTRESPerJob</b></dt> 
<dd>Maximum number of TRES each job can use. <p>Refer to the <b>TRES information</b> section below for further details.</p> </dd> 
 
 
<dt><b>MaxTRESMins</b></dt> 
 
<dt><b>MaxTRESMinsPJ</b></dt> 
 
<dt><b>MaxTRESMinsPerJob</b></dt> 
<dd>Maximum number of TRES minutes each job can use. <p>Refer to the <b>TRES information</b> section below for further details.</p> </dd> 
 
 
<dt><b>MaxTRESPA</b></dt> 
 
<dt><b>MaxTRESPerAccount</b></dt> 
<dd>Maximum number of TRES each account can use. <p>Refer to the <b>TRES information</b> section below for further details.</p> </dd> 
 
 
<dt><b>MaxTRESPN</b></dt> 
 
<dt><b>MaxTRESPerNode</b></dt> 
<dd>Maximum number of TRES each node in a job allocation can use. <p>Refer to the <b>TRES information</b> section below for further details.</p> </dd> 
 
 
<dt><b>MaxTRESPU</b></dt> 
 
<dt><b>MaxTRESPerUser</b></dt> 
<dd>Maximum number of TRES each user can use. <p>Refer to the <b>TRES information</b> section below for further details.</p> </dd> 
 
 
<dt><b>MaxTRESRunMinsPA</b></dt> 
 
<dt><b>MaxTRESRunMinsPerAccount</b></dt> 
<dd>Maximum number of TRES minutes each account can use. This takes into consideration the time limit of running jobs. If the limit is reached, no new jobs are started until other jobs finish to allow time to free up. <p>Refer to the <b>TRES information</b> section below for further details.</p> </dd> 
 
 
<dt><b>MaxTRESRunMinsPU</b></dt> 
 
<dt><b>MaxTRESRunMinsPerUser</b></dt> 
<dd>Maximum number of TRES minutes each user can use. This takes into consideration the time limit of running jobs. If the limit is reached, no new jobs are started until other jobs finish to allow time to free up. <p>Refer to the <b>TRES information</b> section below for further details.</p> </dd> 
 
 
<dt><b>MaxWall</b></dt> 
 
<dt><b>MaxWallDurationPerJob</b></dt> 
<dd>Maximum wall clock time each job can use. MaxWall format is &lt;min&gt; or &lt;min&gt;:&lt;sec&gt; or &lt;hr&gt;:&lt;min&gt;:&lt;sec&gt; or &lt;days&gt;-&lt;hr&gt;:&lt;min&gt;:&lt;sec&gt; or &lt;days&gt;-&lt;hr&gt;. The value is recorded in minutes with rounding as needed. To clear an existing value, set a new value of -1.</dd> 
 

</dl>
<dl> 
<dt><b>MinPrioThreshold</b></dt> 
<dd>Minimum priority required to reserve resources when scheduling. To clear an existing value, set a new value of -1.</dd>
</dl>
<dl> 
 
 
<dt><b>MinTRES</b></dt> 
 
<dt><b>MinTRESPerJob</b></dt> 
<dd>Minimum number of TRES each job running under this QOS must request. Otherwise the job will pend until modified. <p>Refer to the <b>TRES information</b> section below for further details.</p> </dd> 
 

</dl>
<dl> 
<dt><b>Name</b></dt> 
<dd>Name of the QOS. Needed for creation.</dd>
</dl>
<dl> 
<dt><b>Preempt</b></dt> 
<dd>Other QOSs this QOS can preempt. To clear an existing value, set a new value of '' (two single quotes with nothing between them).  <p><b>NOTE</b>: The <i>Priority</i> of a QOS is NOT related to QOS preemption, only <i>Preempt</i> is used to define which QOS can preempt others.</p> </dd>
</dl>
<dl> 
<dt><b>PreemptExemptTime</b></dt> 
<dd>Specifies a minimum run time for jobs in this QOS before they are considered for preemption. This QOS option takes precedence over the global <i>PreemptExemptTime</i>. <br/> Setting to -1 disables the option, allowing another QOS or the global option to take effect. Setting to 0 indicates no minimum run time and supersedes the lower priority QOS (see <i>OverPartQOS</i>) and/or the global option in slurm.conf.</dd>
</dl>
<dl> 
<dt><b>PreemptMode</b></dt> 
<dd>Mechanism used to preempt jobs running in this QOS when the cluster's <i>PreemptType</i> is set to <i>preempt/qos</i>. This QOS-specific <b>PreemptMode</b> will override the cluster-wide <b>PreemptMode</b> for this QOS. <br/> See &lt;https://slurm.schedmd.com/preempt.html&gt; for more details. <p><b>NOTE</b>: For performance reasons, the backfill scheduler reserves whole nodes for jobs, not partial nodes. If during backfill scheduling a job preempts one or more other jobs, the whole nodes for those preempted jobs are reserved for the preemptor job, even if the preemptor job requested fewer resources than that. These reserved nodes aren't available to other jobs during that backfill cycle, even if the other jobs could fit on the nodes. Therefore, jobs may preempt more resources during a single backfill iteration than they requested. <br/> <b>NOTE</b>: For heterogeneous job to be considered for preemption all components must be eligible for preemption. When a heterogeneous job is to be preempted the first identified component of the job with the highest order PreemptMode (<b>SUSPEND</b> (highest), <b>REQUEUE</b>, <b>CANCEL</b> (lowest)) will be used to set the PreemptMode for all components. The <b>GraceTime</b> and user warning signal for each component of the heterogeneous job remain unique. Heterogeneous jobs are excluded from GANG scheduling operations.</p> </dd>
</dl> <dl> 
<dt><b>CLUSTER</b></dt> 
<dd>Is the default value and uses the cluster-wide PreemptMode for job preemption. A value of &quot;OFF&quot; or &quot;&quot; (empty string) is equivalent. To prevent jobs in this QOS from being preempted, ensure this QOS is not listed in the <b>Preempt</b> field of any other QOS.</dd>
</dl>
<dl> 
<dt><b>CANCEL</b></dt> 
<dd>The preempted job will be cancelled.</dd>
</dl>
<dl> 
<dt><b>REQUEUE</b></dt> 
<dd>Preempts jobs by requeuing them (if possible) or canceling them. For jobs to be requeued they must have the --requeue sbatch option set or the cluster wide JobRequeue parameter in slurm.conf must be set to <b>1</b>.</dd>
</dl>
<dl> 
<dt><b>SUSPEND</b></dt> 
<dd>The preempted jobs will be suspended, and later the Gang scheduler will resume them. Therefore the <b>SUSPEND</b> preemption mode always needs the <b>GANG</b> option to be specified at the cluster level. Also, because the suspended jobs will still use memory on the allocated nodes, Slurm needs to be able to track memory resources to be able to suspend jobs. <br/> If <b>PreemptType=preempt/qos</b> is configured and if the preempted job(s) and the preemptor job are on the same partition, then they will share resources with the Gang scheduler (time-slicing). If not (i.e. if the preemptees and preemptor are on different partitions) then the preempted jobs will remain suspended until the preemptor ends. <p><b>NOTE</b>: Suspended jobs will not release GRES. Higher priority jobs will not be able to preempt to gain access to GRES.</p> </dd>
</dl>
<dl> 
<dt><b>PRIORITY</b></dt> 
<dd>Allow preemption only if the preemptor's job priority is higher than the preemptee's job priority.</dd>
</dl>
<dl> 
<dt><b>WITHIN</b></dt> 
<dd>Allows for preemption between jobs sharing the same qos. By default, <b>PreemptType=preempt/qos</b> will only consider jobs to be eligible for preemption if they do not share the same qos value.</dd>
</dl>
<dl> 
<dt><b>Priority</b></dt> 
<dd>QOS priority factor to be used by the priority/multifactor plugin. Unset by default, indicating that no extra priority is granted. <p><b>NOTE</b>: The <i>Priority</i> of a QOS is NOT related to QOS preemption, see <i>Preempt</i> instead.</p> </dd>
</dl>
<dl> 
<dt><b>RawUsage</b>=&lt;<i>value</i>&gt;</dt> 
<dd>This allows an administrator to set the raw usage accrued to a QOS. Specifying a value of 0 (zero) will reset the raw usage. This is a settable specification only - it cannot be used as a filter to list accounts.</dd>
</dl>
<dl> 
<dt><b>UsageFactor</b></dt> 
<dd>A float that is factored into a job's TRES usage (e.g. RawUsage, TRESMins, TRESRunMins). For example, if the usagefactor was 2, for every TRESBillingUnit second a job ran it would count for 2. If the usagefactor was .5, every second would only count for half of the time. A setting of 0 would add no timed usage from the job. <p>The usage factor only applies to the job's QOS and not the partition QOS.</p> <p>If the <i>UsageFactorSafe</i> flag <i>is</i> set and <i>AccountingStorageEnforce</i> includes <i>Safe</i>, jobs will only be started if they can run to completion with the <i>UsageFactor</i> applied, and won't be killed due to limits.</p> <p>If the <i>UsageFactorSafe</i> flag is <i>not</i> set and <i>AccountingStorageEnforce</i> includes <i>Safe</i>, jobs will be started if they can run to completion without the <i>UsageFactor</i> applied, and won't be killed due to limits.</p> <p>If the <i>UsageFactorSafe</i> flag is <i>not</i> set and <i>AccountingStorageEnforce</i> does not include <i>Safe</i>, jobs will be scheduled as long as the limits are not reached, but could be killed due to limits.</p> <p>See <i>AccountingStorageEnforce</i> in slurm.conf man page.</p> <p>Default is 1. To clear an existing value, set a new value of -1.</p> </dd>
</dl>
<dl> 
<dt><b>UsageThreshold</b></dt> 
<dd>A float representing the lowest fairshare of an association allowed to run a job. If an association falls below this threshold and has pending jobs or submits new jobs those jobs will be held until the usage goes back above the threshold. Use <i>sshare</i> to see current shares on the system. To clear an existing value, set a new value of -1.</dd>
</dl> <h2>LIST/SHOW QOS FORMAT OPTIONS</h2>
<p>Fields you can display when viewing QOS records by using the <i>format=</i> option.</p>

<dl> 
<dt><b>Description</b></dt> 
<dd>An arbitrary string describing a QOS.</dd>
</dl>
<dl> 
<dt><b>Flags</b></dt> 
<dd>Used by the slurmctld to override or enforce certain characteristics.</dd>
</dl>
<dl> 
<dt><b>GraceTime</b></dt> 
<dd>Preemption grace time to be extended to a job which has been selected for preemption in the format of hh:mm:ss.</dd>
</dl>
<dl> 
<dt><b>GrpJobs</b></dt> 
<dd>Maximum number of running jobs in aggregate for this QOS.</dd>
</dl>
<dl> 
<dt><b>GrpJobsAccrue</b></dt> 
<dd>Maximum number of pending jobs in aggregate able to accrue age priority for this QOS. This limit only applies to the job's QOS and not the partition's QOS.</dd>
</dl>
<dl> 
 
 
<dt><b>GrpSubmit</b></dt> 
 
<dt><b>GrpSubmitJobs</b></dt> 
<dd>Maximum number of jobs in a pending or running state at any time in aggregate for this QOS.</dd> 
 

</dl>
<dl> 
<dt><b>GrpTRES</b></dt> 
<dd>Maximum number of TRES able to be allocated by running jobs in aggregate for this QOS.</dd>
</dl>
<dl> 
<dt><b>GrpTRESMins</b></dt> 
<dd>Maximum number of TRES minutes that can possibly be used by past, present, and future jobs with this QOS.</dd>
</dl>
<dl> 
<dt><b>GrpTRESRunMins</b></dt> 
<dd>Maximum number of TRES minutes able to be allocated by running jobs with this QOS.</dd>
</dl>
<dl> 
<dt><b>GrpWall</b></dt> 
<dd>Maximum wall clock time able to be allocated by running jobs in aggregate for this QOS.</dd>
</dl>
<dl> 
<dt><b>ID</b></dt> 
<dd>The id of the QOS.</dd>
</dl>
<dl> 
<dt><b>LimitFactor</b></dt> 
<dd>A float that is factored into an association's [Grp|Max]TRES limits.</dd>
</dl>
<dl> 
 
 
<dt><b>MaxJobsAccruePA</b></dt> 
 
<dt><b>MaxJobsAccruePerAccount</b></dt> 
<dd>Maximum number of pending jobs an account (or subacct) can have accruing age priority at any given time. This limit only applies to the job's QOS and not the partition's QOS.</dd> 
 
 
<dt><b>MaxJobsAccruePU</b></dt> 
 
<dt><b>MaxJobsAccruePerUser</b></dt> 
<dd>Maximum number of pending jobs a user can have accruing age priority at any given time. This limit only applies to the job's QOS and not the partition's QOS.</dd> 
 
 
<dt><b>MaxJobsPA</b></dt> 
 
<dt><b>MaxJobsPerAccount</b></dt> 
<dd>Maximum number of running jobs per account.</dd> 
 
 
<dt><b>MaxJobsPU</b></dt> 
 
<dt><b>MaxJobsPerUser</b></dt> 
<dd>Maximum number of running jobs per user.</dd> 
 
 
<dt><b>MaxSubmitJobsPA</b></dt> 
 
<dt><b>MaxSubmitJobsPerAccount</b></dt> 
<dd>Maximum number of jobs in a pending or running state per account.</dd> 
 
 
<dt><b>MaxSubmitJobsPU</b></dt> 
 
<dt><b>MaxSubmitJobsPerUser</b></dt> 
<dd>Maximum number of jobs in a pending or running state per user.</dd> 
 
 
<dt><b>MaxTRES</b></dt> 
 
<dt><b>MaxTRESPJ</b></dt> 
 
<dt><b>MaxTRESPerJob</b></dt> 
<dd>Maximum number of TRES each job can use.</dd> 
 
 
<dt><b>MaxTRESMins</b></dt> 
 
<dt><b>MaxTRESMinsPJ</b></dt> 
 
<dt><b>MaxTRESMinsPerJob</b></dt> 
<dd>Maximum number of TRES minutes each job can use.</dd> 
 
 
<dt><b>MaxTRESPA</b></dt> 
 
<dt><b>MaxTRESPerAccount</b></dt> 
<dd>Maximum number of TRES each account can use.</dd> 
 
 
<dt><b>MaxTRESPN</b></dt> 
 
<dt><b>MaxTRESPerNode</b></dt> 
<dd>Maximum number of TRES each node in a job allocation can use.</dd> 
 
 
<dt><b>MaxTRESPU</b></dt> 
 
<dt><b>MaxTRESPerUser</b></dt> 
<dd>Maximum number of TRES each user can use.</dd> 
 
 
<dt><b>MaxTRESRunMinsPA</b></dt> 
 
<dt><b>MaxTRESRunMinsPerAccount</b></dt> 
<dd>Maximum number of TRES minutes each account can use.</dd> 
 
 
<dt><b>MaxTRESRunMinsPU</b></dt> 
 
<dt><b>MaxTRESRunMinsPerUser</b></dt> 
<dd>Maximum number of TRES minutes each user can use.</dd> 
 
 
<dt><b>MaxWall</b></dt> 
 
<dt><b>MaxWallDurationPerJob</b></dt> 
<dd>Maximum wall clock time each job can use.</dd> 
 

</dl>
<dl> 
<dt><b>MinPrioThreshold</b></dt> 
<dd>Minimum priority required to reserve resources when scheduling.</dd>
</dl>
<dl> 
<dt><b>MinTRES</b></dt> 
<dd>Minimum number of TRES each job running under this QOS must request. Otherwise the job will pend until modified.</dd>
</dl>
<dl> 
<dt><b>Name</b></dt> 
<dd>Name of the QOS.</dd>
</dl>
<dl> 
<dt><b>Preempt</b></dt> 
<dd>Other QOSs this QOS can preempt.</dd>
</dl>
<dl> 
<dt><b>PreemptExemptTime</b></dt> 
<dd>Specifies a minimum run time for jobs in this QOS before they are considered for preemption.</dd>
</dl>
<dl> 
<dt><b>PreemptMode</b></dt> 
<dd>Mechanism used to preempt jobs or enable gang scheduling for this QOS when the cluster's <i>PreemptType</i> is set to <i>preempt/qos</i>. The default preemption mechanism is specified by the cluster-wide <i>PreemptMode</i> configuration parameter.</dd>
</dl>
<dl> 
<dt><b>Priority</b></dt> 
<dd>QOS priority factor to be used by the priority/multifactor plugin.</dd>
</dl>
<dl> 
<dt><b>UsageFactor</b></dt> 
<dd>A float that is factored into a job's TRES usage (e.g. RawUsage, TRESMins, TRESRunMins).</dd>
</dl>
<dl> 
<dt><b>UsageThreshold</b></dt> 
<dd>A float representing the lowest fairshare of an association allowed to run a job.</dd>
</dl>
<dl> 
<dt><b>WithDeleted</b></dt> 
<dd>Display information with previously deleted data. A QOS that is deleted within 24 hours of being created and did not have a job run in the QOS during that time will be removed from the database. Otherwise, the QOS will be marked as deleted and will be viewable with the <b>WithDeleted</b> flag.</dd>
</dl> <h2>SPECIFICATIONS FOR RESERVATIONS</h2>
<p>Reservations are created with the scontrol command and information about the reservations is sent to slurmdbd to be stored. These are options you can specify to filter for specific reservations.</p>

<dl> 
<dt><b>Clusters</b>=&lt;<i>cluster_name</i>&gt;[,&lt;<i>cluster_name</i>&gt;,...]</dt> 
<dd>List the reservations of the cluster(s). Default is the cluster where the command was run.</dd>
</dl>
<dl> 
<dt><b>End</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Period ending of reservations. Default is now. <p>Valid time formats are: <br/> HH:MM[:SS] [AM|PM] <br/> MMDD[YY] or MM/DD[/YY] or MM.DD[.YY] <br/> MM/DD[/YY]-HH:MM[:SS] <br/> YYYY-MM-DD[THH:MM[:SS]] <br/> now[{+|-}<i>count</i>[seconds(default)|minutes|hours|days|weeks]]</p> </dd>
</dl>
<dl> 
<dt><b>ID</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Comma-separated list of reservation ids.</dd>
</dl>
<dl> 
<dt><b>Names</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Comma-separated list of reservation names.</dd>
</dl>
<dl> 
<dt><b>Nodes</b>=&lt;<i>node_name</i>&gt;[,&lt;<i>node_name</i>&gt;,...]</dt> 
<dd>Node names where reservation ran.</dd>
</dl>
<dl> 
<dt><b>Start</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Period start of reservations. Default is 00:00:00 of previous day. <p>Valid time formats are: <br/> HH:MM[:SS] [AM|PM] <br/> MMDD[YY] or MM/DD[/YY] or MM.DD[.YY] <br/> MM/DD[/YY]-HH:MM[:SS] <br/> YYYY-MM-DD[THH:MM[:SS]] <br/> now[{+|-}<i>count</i>[seconds(default)|minutes|hours|days|weeks]]</p> </dd>
</dl> <h2>LIST/SHOW RESERVATION FORMAT OPTIONS</h2>
<p>Fields you can display when viewing Reservation records by using the <i>format=</i> option. The default format is: <br/> Cluster,Name,TRES,Start,End,UnusedWall</p>

<dl> 
<dt><b>Associations</b></dt> 
<dd>The id's of the associations able to run in the reservation.</dd>
</dl>
<dl> 
<dt><b>Cluster</b></dt> 
<dd>Name of cluster reservation was on.</dd>
</dl>
<dl> 
<dt><b>End</b></dt> 
<dd>End time of reservation.</dd>
</dl>
<dl> 
<dt><b>Flags</b></dt> 
<dd>Flags set on the reservation.</dd>
</dl>
<dl> 
<dt><b>ID</b></dt> 
<dd>Reservation ID.</dd>
</dl>
<dl> 
<dt><b>Name</b></dt> 
<dd>Name of this reservation.</dd>
</dl>
<dl> 
<dt><b>NodeNames</b></dt> 
<dd>List of nodes in the reservation.</dd>
</dl>
<dl> 
<dt><b>Start</b></dt> 
<dd>Start time of reservation.</dd>
</dl>
<dl> 
<dt><b>TRES</b></dt> 
<dd>List of TRES in the reservation.</dd>
</dl>
<dl> 
<dt><b>UnusedWall</b></dt> 
<dd>Wall clock time in seconds unused by any job. A job's allocated usage is its run time multiplied by the ratio of its CPUs to the total number of CPUs in the reservation. For example, a job using all the CPUs in the reservation running for 1 minute would reduce unused_wall by 1 minute.</dd>
</dl> <h2>SPECIFICATIONS FOR RESOURCE</h2>
<p>Resources can be created, modified, and deleted with sacctmgr. These options allow you to set the corresponding attributes or filter on them when querying for Resources.</p>

<dl> 
<dt><b>LastConsumed</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Number of software resources of a specific name consumed out of <b>Count</b> on the system being controlled by a resource manager.</dd>
</dl>
<dl> 
<dt><b>Clusters</b>=&lt;<i>name_list</i>&gt;</dt> 
<dd>Comma-separated list of cluster names on which specified resources are to be available. If no names are designated then the clusters already allowed to use this resource will be altered.</dd>
</dl>
<dl> 
<dt><b>Count</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Number of software resources of a specific name configured on the system being controlled by a resource manager.</dd>
</dl>
<dl> 
<dt><b>Descriptions</b>=</dt> 
<dd>A brief description of the resource.</dd>
</dl>
<dl> 
<dt><b>Flags</b>[-|+]=&lt;<i>OPT</i>&gt;</dt> 
<dd>Flags that identify specific attributes of the system resource. <br/> Valid options are</dd>
</dl> <dl> 
<dt><b>Absolute</b></dt> 
<dd>If set the resource will treat the counts for <b>Allowed</b> and <b>Allocated</b> as absolute counts instead of percentages. <p><b>NOTE</b>: If removing this with flags-=absolute there is no effort to convert the numbers in the database back to percentages. This is required by the user.</p> </dd>
</dl>
<dl> 
<dt><b>SharedPool</b></dt> 
<dd>Allows each cluster to access the full resource pool without requiring a value to be exclusively allocated to each cluster. Requires each cluster's <b>Allowed</b> to be 0 or the full <b>Count</b>/100% (with/without <b>Absolute</b>).</dd>
</dl>
<dl> 
<dt><b>Names</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Comma-separated list of the name of a resource configured on the system being controlled by a resource manager. If this resource is seen on the slurmctld its name will be name@server to distinguish it from local resources defined in a slurm.conf. Resource names are case-insensitive (forced to lowercase) unless the <b>Parameters=PreserveCaseResource</b> option has been set in slurmdbd.conf.</dd>
</dl>
<dl> 
<dt><b>Allowed</b>=&lt;<i>allowed</i>&gt;</dt> 
<dd>Percentage/Count of a specific resource that can be used on specified cluster.</dd>
</dl>
<dl> 
<dt><b>Server</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Arbitrary string indicating the name of the server serving up the resource. Default is 'slurmdb' indicating the licenses are being served by the database. This parameter is only for tagging purposes.</dd>
</dl>
<dl> 
<dt><b>ServerType</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>Arbitrary string used to tag the type of the software resource manager providing the licenses. For example FlexNext Publisher Flexlm license server or Reprise License Manager RLM. This does not imply any kind of integration with license managers.</dd>
</dl>
<dl> 
<dt><b>Type</b>=&lt;<i>OPT</i>&gt;</dt> 
<dd>The type of the resource represented by this record. Currently the only valid type is License.</dd>
</dl>
<dl> 
<dt><b>WithClusters</b></dt> 
<dd>Display the clusters percentage/count of resources. If a resource hasn't been given to a cluster the resource will not be displayed with this flag.</dd>
</dl>
<dl> 
<dt><b>WithDeleted</b></dt> 
<dd>Display information with previously deleted data. Resources that are deleted within 24 hours of being created will be removed from the database. Resources that were created more than 24 hours prior to the deletion request are just marked as deleted and will be viewable with the <b>WithDeleted</b> flag.</dd>
</dl>
<p><b>NOTE</b>: Resource is used to define each resource configured on a system available for usage by Slurm clusters.</p>
<dl> 
 

</dl> <h2>LIST/SHOW RESOURCE FORMAT OPTIONS</h2>
<p>Fields you can display when viewing Resource records by using the <i>format=</i> option. The default format is: <br/> Name,Server,Type,Count,LastConsumed,Allocated,ServerType,Flags</p>

<dl> 
<dt><b>Allocated</b></dt> 
<dd>The percent/count of licenses allocated to a cluster.</dd>
</dl>
<dl> 
<dt><b>LastConsumed</b></dt> 
<dd>The count of a specific resource consumed out of <b>Count</b> on the system globally.</dd>
</dl>
<dl> 
<dt><b>Cluster</b></dt> 
<dd>Name of cluster resource is given to.</dd>
</dl>
<dl> 
<dt><b>Count</b></dt> 
<dd>The count of a specific resource configured on the system globally.</dd>
</dl>
<dl> 
<dt><b>Description</b></dt> 
<dd>Description of the resource.</dd>
</dl>
<dl> 
<dt><b>Name</b></dt> 
<dd>Name of this resource.</dd>
</dl>
<dl> 
<dt><b>Server</b></dt> 
<dd>Server serving up the resource.</dd>
</dl>
<dl> 
<dt><b>ServerType</b></dt> 
<dd>The type of the server controlling the licenses.</dd>
</dl>
<dl> 
<dt><b>Type</b></dt> 
<dd>Type of resource this record represents.</dd>
</dl> <h2>SPECIFICATIONS FOR RUNAWAYJOB</h2>
<p>Under certain circumstances, jobs can complete without having that completion recorded by slurmdbd. This results in a &quot;runaway job&quot;, where slurmdbd is not going to record a completion time for that job without intervention. This command will identify jobs that are in this state and offer to have slurmdbd clean up the job record(s).</p>
<p>This particular variant of the &quot;show&quot; command also permits the use of the &quot;set&quot; keyword to define the following specifications:</p>

<dl> 
<dt><b>EndState</b>=&lt;<i>state</i>&gt;</dt> 
<dd>Desired state to use as the end state for fixed jobs. Supported states are: Completed, Failed.</dd>
</dl> <h2>LIST/SHOW RUNAWAYJOB FORMAT OPTIONS</h2>
<p>Fields you can display when viewing runaway job records by using the <i>format=</i> option. The default format is: <br/> ID,Name,Partition,Cluster,State,TimeSubmit,TimeStart,TimeEnd</p>

<dl> 
<dt><b>Cluster</b></dt> 
<dd>Name of cluster job ran on.</dd>
</dl>
<dl> 
<dt><b>ID</b></dt> 
<dd>Id of the job.</dd>
</dl>
<dl> 
<dt><b>Name</b></dt> 
<dd>Name of the job.</dd>
</dl>
<dl> 
<dt><b>Partition</b></dt> 
<dd>Partition job ran on.</dd>
</dl>
<dl> 
<dt><b>State</b></dt> 
<dd>Current State of the job in the database.</dd>
</dl>
<dl> 
<dt><b>TimeEnd</b></dt> 
<dd>Current recorded time of the end of the job.</dd>
</dl>
<dl> 
<dt><b>TimeStart</b></dt> 
<dd>Time job started running.</dd>
</dl>
<dl> 
<dt><b>TimeSubmit</b></dt> 
<dd>Time job was submitted.</dd>
</dl> <h2>SPECIFICATIONS FOR TRANSACTIONS</h2>
<p>Information about changes to clusters, resources, accounts, associations, etc., are recorded as transactions by slurmdbd. These are options you can specify to filter for specific transactions.</p>

<dl> 
<dt><b>Accounts</b>=&lt;<i>account_name</i>&gt;[,&lt;<i>account_name</i>&gt;,...]</dt> 
<dd>Only print out the transactions affecting specified accounts.</dd>
</dl>
<dl> 
<dt><b>Action</b>=&lt;<i>Specific_action_the_list_will_display</i>&gt;</dt> 
<dd>Only display transactions of the specified action type.</dd>
</dl>
<dl> 
<dt><b>Actor</b>=&lt;<i>Specific_name_the_list_will_display</i>&gt;</dt> 
<dd>Only display transactions done by a certain person.</dd>
</dl>
<dl> 
<dt><b>Clusters</b>=&lt;<i>cluster_name</i>&gt;[,&lt;<i>cluster_name</i>&gt;,...]</dt> 
<dd>Only print out the transactions affecting specified clusters.</dd>
</dl>
<dl> 
<dt><b>End</b>=&lt;<i>Date_and_time_of_last_transaction_to_return</i>&gt;</dt> 
<dd>Return all transactions before this Date and time. Default is now.</dd>
</dl>
<dl> 
<dt><b>Start</b>=&lt;<i>Date_and_time_of_first_transaction_to_return</i>&gt;</dt> 
<dd>Return all transactions after this Date and time. Default is epoch. <p>Valid time formats for End and Start are: <br/> HH:MM[:SS] [AM|PM] <br/> MMDD[YY] or MM/DD[/YY] or MM.DD[.YY] <br/> MM/DD[/YY]-HH:MM[:SS] <br/> YYYY-MM-DD[THH:MM[:SS]] <br/> now[{+|-}<i>count</i>[seconds(default)|minutes|hours|days|weeks]]</p> </dd>
</dl>
<dl> 
<dt><b>Users</b>=&lt;<i>user_name</i>&gt;[,&lt;<i>user_name</i>&gt;,...]</dt> 
<dd>Only print out the transactions affecting specified users.</dd>
</dl>
<dl> 
<dt><b>WithAssoc</b></dt> 
<dd>Get information about which associations were affected by the transactions.</dd>
</dl> <h2>LIST/SHOW TRANSACTIONS FORMAT OPTIONS</h2>
<p>Fields you can display when viewing Transaction records by using the <i>format=</i> option. The default format is: <br/> Time,Action,Actor,Where,Info</p>

<dl> 
<dt><b>Action</b></dt> 
<dd>Displays the type of Action that took place.</dd>
</dl>
<dl> 
<dt><b>Actor</b></dt> 
<dd>Displays the Actor to generate a transaction.</dd>
</dl>
<dl> 
<dt><b>Info</b></dt> 
<dd>Displays details of the transaction.</dd>
</dl>
<dl> 
<dt><b>TimeStamp</b></dt> 
<dd>Displays when the transaction occurred.</dd>
</dl>
<dl> 
<dt><b>Where</b></dt> 
<dd>Displays details of the constraints for the transaction.</dd>
</dl>
<p><b>NOTE</b>: If using the WithAssoc option you can also view the information about the various associations the transaction affected. The Association format fields are described in the <i>LIST/SHOW ASSOCIATION FORMAT OPTIONS</i> section.</p>
<dl> 
 

</dl> <h2>SPECIFICATIONS FOR USERS</h2>
<p>Users can be created, modified, and deleted with sacctmgr. These options allow you to set the corresponding attributes or filter on them when querying for Users.</p>

<p>It is important to recognize the difference between a User and an Association. There is a User entity that exists for each unique username. However, there can be multiple User Associations for the same User. The combination of a Cluster, Account, User, and optionally a Partition constitute a User Association. When adding an existing User to another Account, you are creating an additional User Association rather than modifying an existing User.</p>

<dl> 
<dt><b>Account</b>=&lt;<i>account</i>&gt;</dt> 
<dd>Account name to add this user to.</dd>
</dl>
<dl> 
<dt><b>AdminLevel</b>=&lt;<i>level</i>&gt;</dt> 
<dd>Admin level of user. Valid levels are None, Operator, and Admin.</dd>
</dl>
<dl> 
<dt><b>Cluster</b>=&lt;<i>cluster</i>&gt;</dt> 
<dd>Specific cluster to add user to the account on. Default is all in system.</dd>
</dl>
<dl> 
<dt><b>DefaultAccount</b>=&lt;<i>account</i>&gt;</dt> 
<dd>Identify the default account name to be used for a job if none is specified at submission time.</dd>
</dl>
<dl> 
<dt><b>DefaultWCKey</b>=&lt;<i>defaultwckey</i>&gt;</dt> 
<dd>Identify the default Workload Characterization Key.</dd>
</dl>
<dl> 
<dt><b>Name</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Name of user.</dd>
</dl>
<dl> 
<dt><b>NewName</b>=&lt;<i>newname</i>&gt;</dt> 
<dd>Use to rename a user in the accounting database</dd>
</dl>
<dl> 
<dt><b>Partition</b>=&lt;<i>name</i>&gt;</dt> 
<dd>Partition name.</dd>
</dl>
<p><b>NOTE</b>: See also <b>Partitions</b> listed in the <i>SPECIFICATIONS FOR</i> <i>ASSOCIATIONS</i> section.</p>
<dl> 
 

</dl>
<dl> 
<dt><b>RawUsage</b>=&lt;<i>value</i>&gt;</dt> 
<dd>This allows an administrator to reset the raw usage accrued to a user. The only value currently supported is 0 (zero). This is a settable specification only - it cannot be used as a filter to list users.</dd>
</dl>
<dl> 
<dt><b>WCKeys</b>=&lt;<i>wckeys</i>&gt;</dt> 
<dd>Workload Characterization Key values.</dd>
</dl>
<dl> 
<dt><b>WithAssoc</b></dt> 
<dd>Display all associations for this user.</dd>
</dl>
<dl> 
<dt><b>WithCoord</b></dt> 
<dd>Display all accounts a user is coordinator for.</dd>
</dl>
<dl> 
<dt><b>WithDeleted</b></dt> 
<dd>Display information with previously deleted data. Users that are deleted within 24 hours of being created and did not have a job run by the user during that time will be removed from the database. Otherwise, the user will be marked as deleted and will be viewable with the <b>WithDeleted</b> flag.</dd>
</dl>
<p><b>NOTE</b>: If using the WithAssoc option you can also query against association specific information to view only certain associations this user may have. These extra options can be found in the <i>SPECIFICATIONS FOR ASSOCIATIONS</i> section. You can also use the general specifications list above in the <i>GENERAL SPECIFICATIONS FOR</i> <i>ASSOCIATION BASED ENTITIES</i> section.</p>
<dl> 
 

</dl> <h2>LIST/SHOW USER FORMAT OPTIONS</h2>
<p>Fields you can display when viewing User records by using the <i>format=</i> option. The default format is: <br/> User,DefaultAccount,DefaultWCKey,AdminLevel</p>

<dl> 
<dt><b>AdminLevel</b></dt> 
<dd>Admin level of user.</dd>
</dl>
<dl> 
<dt><b>Coordinators</b></dt> 
<dd>List of users that are a coordinator of the account. (Only filled in when using the WithCoordinator option.)</dd>
</dl>
<dl> 
<dt><b>DefaultAccount</b></dt> 
<dd>The user's default account.</dd>
</dl>
<dl> 
<dt><b>DefaultWCKey</b></dt> 
<dd>The user's default wckey.</dd>
</dl>
<dl> 
<dt><b>User</b></dt> 
<dd>The name of a user.</dd>
</dl>
<p><b>NOTE</b>: If using the WithAssoc option you can also view the information about the various associations the user may have on all the clusters in the system. The association information can be filtered. Note that all the users in the database will always be shown as filter only takes effect over the association data. The Association format fields are described in the <i>LIST/SHOW ASSOCIATION FORMAT OPTIONS</i> section.</p>
<dl> 
 

</dl> <h2>LIST/SHOW WCKey</h2>
<p>Fields you can display when viewing WCKey records by using the <i>format=</i> option. The default format is: <br/> WCKey,Cluster,User</p>

<dl> 
<dt><b>Cluster</b></dt> 
<dd>Specific cluster for the WCKey.</dd>
</dl>
<dl> 
<dt><b>ID</b></dt> 
<dd>The ID of the WCKey.</dd>
</dl>
<dl> 
<dt><b>User</b></dt> 
<dd>The name of a user for the WCKey.</dd>
</dl>
<dl> 
<dt><b>WCKey</b></dt> 
<dd>Workload Characterization Key.</dd>
</dl>
<dl> 
<dt><b>WithDeleted</b></dt> 
<dd>Display information with previously deleted data. WCKeys that are deleted within 24 hours of being created and did not have a job run with the WCKey during that time will be removed from the database. Otherwise, the WCKey will be marked as deleted and will be viewable with the <b>WithDeleted</b> flag.</dd>
</dl> <h2>LIST/SHOW TRES</h2>
<p>Fields you can display when viewing TRES records by using the <i>format=</i> option. The default format is: <br/> Type,Name,ID</p>

<dl> 
<dt><b>ID</b></dt> 
<dd>The identification number of the trackable resource as it appears in the database.</dd>
</dl>
<dl> 
<dt><b>Name</b></dt> 
<dd>The name of the trackable resource. This option is required for TRES types BB (Burst buffer), GRES, and License. Types CPU, Energy, Memory, and Node do not have Names. For example if GRES is the type then name is the denomination of the GRES itself e.g. GPU.</dd>
</dl>
<dl> 
<dt><b>Type</b></dt> 
<dd>The type of the trackable resource. Current types are BB (Burst buffer), CPU, Energy, GRES, License, Memory, and Node.</dd>
</dl> <h2>TRES information</h2>
<p>Trackable RESources (TRES) are used in many QOS or Association limits (GrpTRES* / MaxTRES*). When setting limits, one or more comma-separated &quot;TRES=value&quot; assignments can be specified.</p>
<p>Each TRES can be one of the Slurm defaults (e.g., <i>cpu</i>, <i>mem</i>, <i>node</i>), or any defined generic resource. You can see the list of available resources by running <b>sacctmgr show tres</b>.</p>
<p>Each TRES has a different limit, e.g., &quot;GrpTRES=cpu=16,mem=32G&quot; would establish 2 different limits: one for 16 CPUs and another for 32 GiB of memory.</p>
<p>Setting a new value for a TRES type does not affect any other TRES types that were previously specified. For example, on the same entity as above, a subsequent assignment of &quot;GrpTRES=gres/gpu=2&quot; will result in &quot;GrpTRES=cpu=16,mem=32G,gres/gpu=2&quot; applying to that entity.</p>
<p>To remove a limit, assign -1 to the TRES type whose limit should be removed, e.g., &quot;GrpTRES=cpu=-1&quot; would remove only the cpu TRES limit, resulting in &quot;GrpTRES=mem=32G,gres/gpu=2&quot; on that entity.</p>
<p>Starting in Slurm 26.05, a TRES assignment can use a += or -= operator to add to or remove from the previously set value for that TRES, e.g., &quot;GrpTRES=mem-=8G,gres/gpu+=2&quot; would result in &quot;GrpTRES=mem=24G,gres/gpu=4&quot; on that entity.</p>
<p><b>NOTE</b>: When dealing with Memory as a TRES the default units are MiB. A suffix of G, T, or P can be added to specify a limit in larger units.</p>
<p><b>NOTE</b>: The Billing TRES is calculated from a partition's TRESBillingWeights. It is temporarily calculated during scheduling for each partition to enforce billing TRES limits. The final Billing TRES value is calculated after the job has been allocated resources and can be seen in <b>scontrol show jobs</b> and <b>sacct</b> output.</p>
 <h2>GLOBAL FORMAT OPTION</h2>
<p>When using the format option for listing various fields you can put a %NUMBER afterwards to specify how many characters should be printed.</p>
<p>e.g. format=name%30 will print 30 characters of field name right justified. A -30 will print 30 characters left justified.</p>
 <h2>FLAT FILE DUMP AND LOAD</h2>
<p>sacctmgr has the capability to load and dump Slurm association data to and from a file. This method can easily add a new cluster or copy an existing cluster's associations into a new cluster with similar accounts. Each file contains Slurm association data for a single cluster. Beginning with version 25.05, QOS information is included in the dump file. Comments can be put into the file with the # character. Each line of information must begin with one of the five titles; <b>QOS</b>, <b>Cluster</b>, <b>Parent</b>, <b>Account</b> or <b>User</b>. Following the title is a space, dash, space, entity value, then specifications. Specifications are colon-separated. If any variable, such as an Organization name, has a space in it, surround the name with single or double quotes.</p>

<p>sacctmgr dump/load must be run as a Slurm administrator or root. If using sacctmgr load on a database without any associations, it must be run as root (because there aren't any users in the database yet).</p>
 <h3>dump</h3>
<p>Dump cluster associations from the database into a file. If no file is given then one will be generated, using the cluster name for the file name. That file will be created in the current working directory.</p>

<p>To create a file with the association information you can run:</p>

<pre>sacctmgr dump tux file=tux.cfg</pre>
 <dl> 
<dt><b>Cluster</b>=</dt> 
<dd>Specify the cluster to dump the information for.</dd>
</dl>
<dl> 
<dt><b>File</b>=</dt> 
<dd>Specify a file to save flat file data to. If the filename is not specified it uses clustername.cfg filename by default.</dd>
</dl>  <h3>load</h3>
<p>Load cluster associations into the database. The imported associations will be reconciled with existing ones.</p>

<p>To load a previously created file you can run:</p>

<pre>sacctmgr load file=tux.cfg</pre>
 <dl> 
<dt><b>clean</b></dt> 
<dd>Delete what was already there and start from scratch with this information. With no options this will only remove the cluster along with it's associations. No accounts, users, or QOS will be removed. This also accepts a comma-separated list of other options to remove. Those include 'account', 'qos' and 'user'. If you would like to remove accounts, qos, and users along with the cluster and associations give the input of <i>clean=account,qos,user</i>.</dd>
</dl>
<dl> 
<dt><b>Cluster</b>=</dt> 
<dd>Specify a different name for the cluster than that which is in the file.</dd>
</dl>
<dl> 
<dt><b>File</b>=</dt> 
<dd>Specify a flat file to load from.</dd>
</dl>  <h2>SPECIFICATIONS FOR FLAT FILE</h2>
<p>Since the associations in the system follow a hierarchy, so does the file. Anything that is a parent needs to be defined before any children. The only exception is the understood 'root' account. This is always a default for any cluster and does not need to be defined.</p>
<p>To edit/create a file start with a cluster line for the new cluster:</p>

<pre><b>Cluster - cluster_name:MaxTRESPerJob=node=15</b></pre>
<p>Anything included on this line will be the default for all associations on this cluster. The options for the cluster are:</p> 
<dl> 
<dt><b>FairShare</b>=</dt> 
<dd>Allocated shares used for fairshare calculation.</dd>
</dl>
<dl> 
<dt><b>GrpJobs</b>=</dt> 
<dd>Maximum number of running jobs in aggregate for this association and its children.</dd>
</dl>
<dl> 
<dt><b>GrpJobsAccrue</b>=</dt> 
<dd>Maximum number of pending jobs in aggregate able to accrue age priority for this association and its children.</dd>
</dl>
<dl> 
<dt><b>GrpNodes</b>=</dt> 
<dd>This option has been deprecated in favor of the more versatile TRES. Equivalent limit definition is now <b>GrpTRES=node=#</b>.</dd>
</dl>
<dl> 
<dt><b>GrpSubmitJobs</b>=</dt> 
<dd>Maximum number of jobs in a pending or running state at any time in aggregate for this association and its children.</dd>
</dl>
<dl> 
<dt><b>GrpTRES</b>=</dt> 
<dd>Maximum number of TRES able to be allocated by running jobs in aggregate for this association and its children.</dd>
</dl>
<dl> 
<dt><b>GrpTRESMins</b>=</dt> 
<dd>Maximum number of TRES minutes that can possibly be used by past, present and future jobs in this association and its children.</dd>
</dl>
<dl> 
<dt><b>GrpTRESRunMins</b>=</dt> 
<dd>Maximum number of TRES minutes able to be allocated by running jobs in this association and its children. This takes into consideration time limit of running jobs and consumes it. If the limit is reached no new jobs are started until other jobs finish to allow time to free up.</dd>
</dl>
<dl> 
<dt><b>GrpWall</b>=</dt> 
<dd>Maximum wall clock time able to be allocated by running jobs in aggregate in this association and its children.</dd>
</dl>
<dl> 
<dt><b>MaxJobs</b>=</dt> 
<dd>Maximum number of running jobs per user in this association.</dd>
</dl>
<dl> 
<dt><b>MaxTRESPerJob</b>=</dt> 
<dd>Maximum number of TRES each job can use in this association.</dd>
</dl>
<dl> 
<dt><b>MaxWallDurationPerJob</b>=</dt> 
<dd>Maximum wall clock time each job can use in this association.</dd>
</dl>
<dl> 
<dt><b>QOS</b>=</dt> 
<dd>Comma-separated list of Quality of Service names (Defined in sacctmgr).</dd>
</dl> <p>After the entry for the root account you will have entries for the other accounts on the system. The entries will look similar to this example:</p>

<pre><b>Parent - root</b>
<b>Account - cs:MaxTRESPerJob=node=5:MaxJobs=4:FairShare=399:MaxWallDurationPerJob=40:Description='Computer Science':Organization='LC'</b>
<b>Parent - cs</b>
<b>Account - test:MaxTRESPerJob=node=1:MaxJobs=1:FairShare=1:MaxWallDurationPerJob=1:Description='Test Account':Organization='Test'</b></pre>
<p>Any of the options after a ':' can be left out and they can be in any order. If you want to add any sub accounts just list the Parent THAT HAS ALREADY BEEN CREATED before the account you are adding.</p>
<p>Account options are:</p> <dl> 
<dt><b>Description</b>=</dt> 
<dd>A brief description of the account.</dd>
</dl>
<dl> 
<dt><b>FairShare</b>=</dt> 
<dd>Number used in conjunction with other associations to determine job priority.</dd>
</dl>
<dl> 
<dt><b>GrpTRES</b>=</dt> 
<dd>Maximum number of TRES able to be allocated by running jobs in aggregate for this association and its children.</dd>
</dl>
<dl> 
<dt><b>GrpTRESMins</b>=</dt> 
<dd>Maximum number of TRES minutes that can possibly be used by past, present, and future jobs in this association and its children.</dd>
</dl>
<dl> 
<dt><b>GrpTRESRunMins</b>=</dt> 
<dd>Maximum number of TRES minutes able to be allocated by running jobs in this association and its children. This takes into consideration time limit of running jobs and consumes it. If the limit is reached no new jobs are started until other jobs finish to allow time to free up.</dd>
</dl>
<dl> 
<dt><b>GrpJobs</b>=</dt> 
<dd>Maximum number of running jobs in aggregate for this association and its children.</dd>
</dl>
<dl> 
<dt><b>GrpJobsAccrue</b>=</dt> 
<dd>Maximum number of pending jobs in aggregate able to accrue age priority for this association and its children.</dd>
</dl>
<dl> 
<dt><b>GrpNodes</b>=</dt> 
<dd>This option has been deprecated in favor of the more versatile TRES. Equivalent limit definition is now <b>GrpTRES=node=#</b>.</dd>
</dl>
<dl> 
<dt><b>GrpSubmitJobs</b>=</dt> 
<dd>Maximum number of jobs in a pending or running state at any time in aggregate for this association and its children.</dd>
</dl>
<dl> 
<dt><b>GrpWall</b>=</dt> 
<dd>Maximum wall clock time able to be allocated by running jobs in aggregate in this association and its children.</dd>
</dl>
<dl> 
<dt><b>MaxJobs</b>=</dt> 
<dd>Maximum number of running jobs per user in this association.</dd>
</dl>
<dl> 
<dt><b>MaxNodesPerJob</b>=</dt> 
<dd>Maximum number of nodes per job in this association.</dd>
</dl>
<dl> 
<dt><b>MaxWallDurationPerJob</b>=</dt> 
<dd>Maximum wall clock time each job can use in this association.</dd>
</dl>
<dl> 
<dt><b>Organization</b>=</dt> 
<dd>Name of organization that owns this account.</dd>
</dl>
<dl> 
<dt><b>QOS</b>(=,+=,-=)</dt> 
<dd>Comma-separated list of Quality of Service names (Defined in sacctmgr).</dd>
</dl> 
<p>To add users to an account add a line after the Parent line, similar to this:</p>

<pre><b>Parent - test</b>
<b>User - adam:MaxTRESPerJob=node:2:MaxJobs=3:FairShare=1:MaxWallDurationPerJob=1:AdminLevel=Operator:Coordinator='test'</b></pre>

<p>User options are:</p> <dl> 
<dt><b>AdminLevel</b>=</dt> 
<dd>Type of admin this user is (Administrator, Operator) <br/> <b>Must be defined on the first occurrence of the user.</b></dd>
</dl>
<dl> 
<dt><b>Coordinator</b>=</dt> 
<dd>Comma-separated list of accounts this user is coordinator over <br/> <b>Must be defined on the first occurrence of the user.</b></dd>
</dl>
<dl> 
<dt><b>DefaultAccount</b>=</dt> 
<dd>System wide default account name <br/> <b>Must be defined on the first occurrence of the user.</b></dd>
</dl>
<dl> 
<dt><b>FairShare</b>=</dt> 
<dd>Number used in conjunction with other associations to determine job priority.</dd>
</dl>
<dl> 
<dt><b>MaxJobs</b>=</dt> 
<dd>Maximum number of running jobs from this user.</dd>
</dl>
<dl> 
<dt><b>MaxTRESPerJob</b>=</dt> 
<dd>Maximum number of TRES each job from this user can use.</dd>
</dl>
<dl> 
<dt><b>MaxWallDurationPerJob</b>=</dt> 
<dd>Maximum wall clock time each job from this user can use.</dd>
</dl>
<dl> 
<dt><b>QOS</b>(=,+=,-=)</dt> 
<dd>Comma-separated list of Quality of Service names (Defined in sacctmgr).</dd>
</dl>  <h2>ARCHIVE FUNCTIONALITY</h2>
<p>Sacctmgr has the capability to archive to a flatfile and or load that data if needed later. The archiving is usually done by the slurmdbd and it is highly recommended you only do it through sacctmgr if you completely understand what you are doing. For slurmdbd options see &quot;man slurmdbd&quot; for more information. Loading data into the database can be done from these files to either view old data or regenerate rolled up data. For information about configuring an archive server see &lt;https://slurm.schedmd.com/accounting.html#archive&gt;.</p>
 <h3>archive dump</h3>
<p>Dump accounting data to file. Data will not be archived unless the corresponding purge option is included in this command or in slurmdbd.conf. This operation cannot be rolled back once executed. If one of the following options is not specified when sacctmgr is called, the value configured in slurmdbd.conf is used.</p>
 <dl> 
<dt><b>Directory</b>=</dt> 
<dd>Directory to store the archive data.</dd>
</dl>
<dl> 
<dt><b>Events</b></dt> 
<dd>When purging events also archive them. Default is to permanently delete purged records.</dd>
</dl>
<dl> 
<dt><b>Jobs</b></dt> 
<dd>When purging jobs also archive them, including scripts and environments. Default is to permanently delete purged records.</dd>
</dl>
<dl> 
<dt><b>JobScript</b></dt> 
<dd>When purging job scripts also archive them. Default is to follow <b>Jobs</b>.</dd>
</dl>
<dl> 
<dt><b>JobEnv</b></dt> 
<dd>When purging job environments also archive them. Default is to follow <b>Jobs</b>.</dd>
</dl>
<dl> 
<dt><b>PurgeEventAfter</b>=</dt> 
<dd>Purge cluster event records older than the stated time. Units are months (default), days, or hours. For example, a value of &quot;12hours&quot; would purge all such records older than 12 hours.</dd>
</dl>
<dl> 
<dt><b>PurgeJobAfter</b>=</dt> 
<dd>Purge individual job records older than the stated time (based on end time). Aggregated information will be preserved to &quot;PurgeUsageAfter&quot;. Units are months (default), days, or hours. For example, a value of &quot;12hours&quot; would purge all such records older than 12 hours. <p><b>NOTE</b>: this includes job scripts and job environments if their specific purge options (<b>PurgeJobScriptAfter</b> and <b>PurgeJobEnvAfter</b>) are not set.</p> </dd>
</dl>
<dl> 
<dt><b>PurgeJobScriptAfter</b>=</dt> 
<dd>Purge job script records older than the stated time (based on end time). Units are months (default), days, or hours. For example, a value of &quot;12hours&quot; would purge all such records older than 12 hours.</dd>
</dl>
<dl> 
<dt><b>PurgeJobEnvAfter</b>=</dt> 
<dd>Purge job environment records older than the stated time (based on end time). Units are months (default), days, or hours. For example, a value of &quot;12hours&quot; would purge all such records older than 12 hours.</dd>
</dl>
<dl> 
<dt><b>PurgeResvAfter</b>=</dt> 
<dd>Purge reservation records older than the stated time (based on end time). Aggregated information will be preserved to &quot;PurgeUsageAfter&quot;. Units are months (default), days, or hours. For example, a value of &quot;12hours&quot; would purge all such records older than 12 hours.</dd>
</dl>
<dl> 
<dt><b>PurgeStepAfter</b>=</dt> 
<dd>Purge step records older than the stated time (based on end time). Units are months (default), days, or hours. For example, a value of &quot;12hours&quot; would purge all such records older than 12 hours.</dd>
</dl>
<dl> 
<dt><b>PurgeSuspendAfter</b>=</dt> 
<dd>Purge job suspend records older than the stated time. Units are months (default), days, or hours. For example, a value of &quot;12hours&quot; would purge all such records older than 12 hours.</dd>
</dl>
<dl> 
<dt><b>PurgeTXNAfter</b>=</dt> 
<dd>Purge transaction records older than the stated time. Units are months (default), days, or hours. For example, a value of &quot;12hours&quot; would purge all such records older than 12 hours.</dd>
</dl>
<dl> 
<dt><b>PurgeUsageAfter</b>=</dt> 
<dd>Purge usage records (Cluster, Association, QOS and WCKey) older than the stated time (based on creation or last modified time). These tables are the source for reports generated by the sreport(1) command. Units are months (default), days, or hours. For example, a value of &quot;12hours&quot; would purge all such records older than 12 hours.</dd>
</dl>
<dl> 
<dt><b>Reservations</b></dt> 
<dd>When purging reservations also archive them. Default is to permanently delete purged records.</dd>
</dl>
<dl> 
<dt><b>Script</b>=</dt> 
<dd>Run this script instead of the generic form of archive to flat files.</dd>
</dl>
<dl> 
<dt><b>Steps</b></dt> 
<dd>When purging steps also archive them. Default is to permanently delete purged records.</dd>
</dl>
<dl> 
<dt><b>Suspend</b></dt> 
<dd>When purging suspend records also archive them. Default is to permanently delete purged records.</dd>
</dl>
<dl> 
<dt><b>TXN</b></dt> 
<dd>When purging transaction records also archive them. Default is to permanently delete purged records.</dd>
</dl>
<dl> 
<dt><b>Usage</b></dt> 
<dd>When purging usage records also archive them. Default is to permanently delete purged records.</dd>
</dl>  <h3>archive load</h3>
<p>Load in to the database previously archived data. The archive file will not be loaded if the records already exist in the database - therefore, trying to load an archive file more than once will result in an error. When this data is again archived and purged from the database, if the old archive file is still in the directory ArchiveDir, a new archive file will be created (see ArchiveDir in the slurmdbd.conf man page), so the old file will not be overwritten and these files will have duplicate records.</p>

<p>Archive files from the current or any prior Slurm release may be loaded through <b>archive load</b>.</p>
 <dl> 
<dt><b>File</b>=</dt> 
<dd>File to load into database. The specified file must exist on the slurmdbd host, which is not necessarily the machine running the command.</dd>
</dl>
<dl> 
<dt><b>Insert</b>=</dt> 
<dd>SQL to insert directly into the database. This should be used very cautiously since this is writing your sql into the database.</dd>
</dl>  <h2>PERFORMANCE</h2>
<p>Executing <b>sacctmgr</b> sends a remote procedure call to <b>slurmdbd</b>. If enough calls from <b>sacctmgr</b> or other Slurm client commands that send remote procedure calls to the <b>slurmdbd</b> daemon come in at once, it can result in a degradation of performance of the <b>slurmdbd</b> daemon, possibly resulting in a denial of service.</p>
<p>Do not run <b>sacctmgr</b> or other Slurm client commands that send remote procedure calls to <b>slurmdbd</b> from loops in shell scripts or other programs. Ensure that programs limit calls to <b>sacctmgr</b> to the minimum necessary for the information you are trying to gather.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>Some <b>sacctmgr</b> options may be set via environment variables. These environment variables, along with their corresponding options, are listed below. (Note: Command line options will always override these settings.)</p>

<dl> 
<dt><b>SLURM_CONF</b></dt> 
<dd>The location of the Slurm configuration file.</dd>
</dl>
<dl> 
<dt><b>SLURM_DEBUG_FLAGS</b></dt> 
<dd>Specify debug flags for sacctmgr to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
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
<dt><b>SLURM_YAML</b></dt> 
<dd>Control YAML serialization:</dd>
</dl> <dl> 
<dt><b>compact</b> Output YAML as compact as possible.</dt> 

</dl>
<dl> 
<dt><b>pretty</b> Output YAML in pretty format to make it more readable.</dt> 

</dl> <h2>EXAMPLES</h2>
<p><b>NOTE</b>: There is an order to set up accounting associations. You must define clusters before you add accounts and you must add accounts before you can add users.</p>

<pre>$ sacctmgr create cluster tux
$ sacctmgr create account name=science fairshare=50
$ sacctmgr create account name=chemistry parent=science fairshare=30
$ sacctmgr create account name=physics parent=science fairshare=20
$ sacctmgr create user name=adam cluster=tux account=physics fairshare=10
$ sacctmgr delete user name=adam cluster=tux account=physics
$ sacctmgr delete user name=adam cluster=tux account=science partition=\&quot;\&quot;
$ sacctmgr delete account name=physics cluster=tux
$ sacctmgr modify user where name=adam cluster=tux account=physics set maxjobs=2 maxwall=30:00
$ sacctmgr add user brian account=chemistry
$ sacctmgr list associations cluster=tux format=Account,Cluster,User,Fairshare tree withd
$ sacctmgr list transactions Action=&quot;Add Users&quot; Start=11/03-10:30:00 format=Where,Time
$ sacctmgr dump cluster=tux file=tux_data_file
$ sacctmgr load tux_data_file</pre>
<p>A user's account can not be changed directly. A new association needs to be created for the user with the new account. Then the association with the old account can be deleted.</p>
<p>When modifying an object placing the key words 'set' and the optional 'where' is critical to perform correctly below are examples to produce correct results. As a rule of thumb anything you put in front of the set will be used as a quantifier. If you want to put a quantifier after the key word 'set' you should use the key word 'where'. The following is wrong:</p>

<pre>$ sacctmgr modify user name=adam set fairshare=10 cluster=tux</pre>
<p>This will produce an error as the above line reads modify user adam set fairshare=10 and cluster=tux. Either of the following is correct:</p>

<pre>$ sacctmgr modify user name=adam cluster=tux set fairshare=10
$ sacctmgr modify user name=adam set fairshare=10 where cluster=tux</pre>
<p>When changing qos for something only use the '=' operator when wanting to explicitly set the qos to something. In most cases you will want to use the '+=' or '-=' operator to either add to or remove from the existing qos already in place.</p>
<p>If a user already has qos of normal,standby for a parent or it was explicitly set you should use qos+=expedite to add this to the list in this fashion.</p>
<p>If you are looking to only add the qos expedite to only a certain account and or cluster you can do that by specifying them in the sacctmgr line.</p>

<pre>$ sacctmgr modify user name=adam set qos+=expedite</pre>
<p>or</p>

<pre>$ sacctmgr modify user name=adam acct=this cluster=tux set qos+=expedite</pre>
<p>Let's give an example how to add QOS to user accounts. List all available QOSs in the cluster.</p>

<pre>$ sacctmgr show qos format=name
       Name
  ---------
     normal
   expedite</pre>
<p>List all the associations in the cluster.</p>

<pre>$ sacctmgr show assoc format=cluster,account,qos
   Cluster     Account                  QOS
  --------  ---------- --------------------
     zebra        root               normal
     zebra        root               normal
     zebra           g               normal
     zebra          g1               normal</pre>
<p>Add the QOS expedite to account G1 and display the result. Using the operator += the QOS will be added together with the existing QOS to this account.</p>

<pre>$ sacctmgr modify account name=g1 set qos+=expedite
$ sacctmgr show assoc format=cluster,account,qos
   Cluster     Account                  QOS
  --------  ---------- --------------------
     zebra        root               normal
     zebra        root               normal
     zebra           g               normal
     zebra          g1      expedite,normal</pre>
<p>Now set the QOS expedite as the only QOS for the account G and display the result. Using the operator = that expedite is the only usable QOS by account G</p>

<pre>$ sacctmgr modify account name=G set qos=expedite
$ sacctmgr show assoc format=cluster,account,qos
   Cluster     Account                  QOS
  --------  ---------- --------------------
     zebra        root               normal
     zebra        root               normal
     zebra           g             expedite
     zebra          g1      expedite,normal</pre>
<p>If a new account is added under the account G it will inherit the QOS expedite and it will not have access to QOS normal.</p>

<pre>$ sacctmgr add account banana parent=G
$ sacctmgr show assoc format=cluster,account,qos
   Cluster     Account                  QOS
  --------  ---------- --------------------
     zebra        root               normal
     zebra        root               normal
     zebra           g             expedite
     zebra      banana             expedite
     zebra          g1      expedite,normal</pre>
<p>An example of listing trackable resources:</p>

<pre>$ sacctmgr show tres
      Type              Name      ID
---------- ----------------- --------
       cpu                          1
       mem                          2
    energy                          3
      node                          4
   billing                          5
      gres         gpu:tesla     1001
   license               vcs     1002
        bb              cray     1003</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2008-2010 Lawrence Livermore National Security. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>slurm.conf</b>(5), <b>slurmdbd</b>(8)</p>
