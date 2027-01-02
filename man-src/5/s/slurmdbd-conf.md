---
title: "slurmdbd.conf(5)"
name: "slurmdbd-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slurmdbd-conf/"
description: "slurmdbd.conf – Slurm Database Daemon (SlurmDBD) configuration file"
---

<p>slurmdbd.conf – Slurm Database Daemon (SlurmDBD) configuration file</p>
 <h2>DESCRIPTION</h2>
<p><b>slurmdbd.conf</b> is an ASCII file which describes Slurm Database Daemon (SlurmDBD) configuration information. The file will always be located in the same directory as the <b>slurm.conf</b>.</p>
<p>The contents of the file are case insensitive except for the names of nodes and files. Any text following a &quot;#&quot; in the configuration file is treated as a comment through the end of that line. Changes to the configuration file take effect upon restart of SlurmDBD or daemon receipt of the SIGHUP signal unless otherwise noted.</p>
<p>This file should be only on the machine where SlurmDBD executes, owned by the SlurmUser or root, and have permissions set to 600 or 640. If the slurmdbd daemon is started as user root and changes to another user ID, the configuration file will initially be read as user root, but will be read as the other user ID in response to a SIGHUP signal. This file should be protected from unauthorized access since it contains a database password. The overall configuration parameters available include:</p>

<dl> 
<dt><b>AllowNoDefAcct</b></dt> 
<dd>Remove requirement for users to have a default account. Boolean, yes to turn on, no (default) to enforce default accounts.</dd>
</dl>
<dl> 
<dt><b>AllResourcesAbsolute</b></dt> 
<dd>When adding a resource (license) treat allocated/allowed counts as absolute numbers instead of percentage numbers. Boolean, yes to turn on, no (default) to use the numbers as percentages instead.</dd>
</dl>
<dl> 
<dt><b>ArchiveDir</b></dt> 
<dd>If ArchiveScript is not set the slurmdbd will generate a file that can be read in anytime with sacctmgr load filename. This directory is where the file will be placed after a purge event has happened and archive for that element is set to true. Default is /tmp. The format for this files name is $ArchiveDir/$ClusterName_$ArchiveObject_archive_$BeginTimeStamp_$endTimeStamp We limit archive files to <b>MaxPurgeLimit</b> records per file. If more records exist during that time period, they will be written to a new file. Subsequent archive files during the same time period will have &quot;.&lt;number&gt;&quot; appended to the file, for example .2, with the number increasing by one for each file in the same time period.</dd>
</dl>
<dl> 
<dt><b>ArchiveEvents</b></dt> 
<dd>When purging events also archive them. Boolean, yes to archive event data, no otherwise. Default is no.</dd>
</dl>
<dl> 
<dt><b>ArchiveJobs</b></dt> 
<dd>When purging jobs also archive them. Boolean, yes to archive job data, no otherwise. Default is no.</dd>
</dl>
<dl> 
<dt><b>ArchiveJobScript</b></dt> 
<dd>When purging job scripts also archive them. Boolean, yes to archive job script data, no otherwise. Default is to follow <b>ArchiveJobs</b>.</dd>
</dl>
<dl> 
<dt><b>ArchiveJobEnv</b></dt> 
<dd>When purging job environments also archive them. Boolean, yes to archive job environment data, no otherwise. Default is to follow <b>ArchiveJobs</b>.</dd>
</dl>
<dl> 
<dt><b>ArchiveResvs</b></dt> 
<dd>When purging reservations also archive them. Boolean, yes to archive reservation data, no otherwise. Default is no.</dd>
</dl>
<dl> 
<dt><b>ArchiveScript</b></dt> 
<dd>This script can be executed every time a rollup happens (every hour, day and month), depending on the Purge*After options. This script is used to transfer accounting records out of the database into an archive. It is used in place of the internal process used to archive objects. The script is executed with no arguments, and the following environment variables are set.</dd>
</dl> <dl> 
<dt><b>SLURM_ARCHIVE_EVENTS</b></dt> 
<dd>1 for archive events 0 otherwise.</dd>
</dl>
<dl> 
<dt><b>SLURM_ARCHIVE_LAST_EVENT</b></dt> 
<dd>Time of last event start to archive.</dd>
</dl>
<dl> 
<dt><b>SLURM_ARCHIVE_JOBS</b></dt> 
<dd>1 for archive jobs 0 otherwise.</dd>
</dl>
<dl> 
<dt><b>SLURM_ARCHIVE_LAST_JOB</b></dt> 
<dd>Time of last job submit to archive.</dd>
</dl>
<dl> 
<dt><b>SLURM_ARCHIVE_STEPS</b></dt> 
<dd>1 for archive steps 0 otherwise.</dd>
</dl>
<dl> 
<dt><b>SLURM_ARCHIVE_LAST_STEP</b></dt> 
<dd>Time of last step start to archive.</dd>
</dl>
<dl> 
<dt><b>SLURM_ARCHIVE_SUSPEND</b></dt> 
<dd>1 for archive suspend data 0 otherwise.</dd>
</dl>
<dl> 
<dt><b>SLURM_ARCHIVE_TXN</b></dt> 
<dd>1 for archive transaction data 0 otherwise.</dd>
</dl>
<dl> 
<dt><b>SLURM_ARCHIVE_USAGE</b></dt> 
<dd>1 for archive usage data 0 otherwise.</dd>
</dl>
<dl> 
<dt><b>SLURM_ARCHIVE_LAST_SUSPEND</b></dt> 
<dd>Time of last suspend start to archive.</dd>
</dl>
<dl> 
<dt><b>ArchiveSteps</b></dt> 
<dd>When purging steps also archive them. Boolean, yes to archive step data, no otherwise. Default is no.</dd>
</dl>
<dl> 
<dt><b>ArchiveSuspend</b></dt> 
<dd>When purging suspend data also archive it. Boolean, yes to archive suspend data, no otherwise. Default is no.</dd>
</dl>
<dl> 
<dt><b>ArchiveTXN</b></dt> 
<dd>When purging transaction data also archive it. Boolean, yes to archive transaction data, no otherwise. Default is no.</dd>
</dl>
<dl> 
<dt><b>ArchiveUsage</b></dt> 
<dd>When purging usage data (Cluster, Association and WCKey) also archive it. Boolean, yes to archive transaction data, no otherwise. Default is no.</dd>
</dl>
<dl> 
<dt><b>AuthAltTypes</b></dt> 
<dd>Comma-separated list of alternative authentication plugins that the slurmdbd will permit for communication. Acceptable values at present include <b>auth/jwt</b>. <p><b>NOTE</b>: The path to the required jwt_hs256.key must be specified with <b>AuthAltParameters</b>. The jwt_hs256.key should only be visible to the SlurmUser and root. It is not suggested to place the jwt_hs256.key on any nodes other than the machine running <b>slurmctld</b> and the machine running <b>slurmdbd</b>. <b>auth/jwt</b> can be activated by the presence of the <i>SLURM_JWT</i> environment variable. When activated, it will override the default</p> </dd>
</dl>
<dl> 
<dt><b>AuthAltParameters</b></dt> 
<dd>Used to define alternative authentication plugins options. Multiple options may be comma separated.</dd>
</dl> <dl> 
<dt><b>jwks</b>=</dt> 
<dd>Absolute path to JWKS file. Key should be owned by SlurmUser or root, must be readable by SlurmUser, with suggested permissions of 0400. It must not be writable by 'other'. Only RS256 keys are supported, although other key types may be listed in the file. If set, no HS256 key will be loaded by default (and token generation is disabled), although the jwt_key setting may be used to explicitly re-enable HS256 key use (and token generation).</dd>
</dl>
<dl> 
<dt><b>jwt_key</b>=</dt> 
<dd>Absolute path to JWT key file. Key must be HS256. Key should be owned by SlurmUser or root, must be readable by SlurmUser, with suggested permissions of 0400. It must not be accessible by 'other'.</dd>
</dl>
<dl> 
<dt><b>AuthInfo</b></dt> 
<dd>Additional information to be used for authentication of communications with the Slurm control daemon (slurmctld) on each cluster. The interpretation of this option is specific to the configured <b>AuthType</b>. Multiple options may be specified in a comma-delimited list. If not specified, the default authentication information will be used.</dd>
</dl> <dl> 
<dt><b>socket</b></dt> 
<dd>Path name to a MUNGE daemon socket to use (e.g. &quot;socket=/var/run/munge/munge.socket.2&quot;). The default value is &quot;/var/run/munge/munge.socket.2&quot;. Used by <i>auth/munge</i> and <i>cred/munge</i>.</dd>
</dl>
<dl> 
<dt><b>ttl</b></dt> 
<dd>Credential lifetime, in seconds (e.g. &quot;ttl=300&quot;). The default value is dependent upon the MUNGE installation, but is typically 300 seconds.</dd>
</dl>
<dl> 
<dt><b>use_client_ids</b></dt> 
<dd>Allow the <i>auth/slurm</i> plugin to authenticate users without relying on the user information from LDAP or the operating system.</dd>
</dl>
<dl> 
<dt><b>AuthType</b></dt> 
<dd>Define the authentication method for communications between Slurm components. SlurmDBD must be terminated prior to changing the value of <b>AuthType</b> and later restarted. This should match the <b>AuthType</b> used in slurm.conf. Acceptable values at present:</dd>
</dl> <dl> 
<dt><b>auth/munge</b></dt> 
<dd>Indicates that MUNGE is to be used (default). (See &quot;https://dun.github.io/munge/&quot; for more information).</dd>
</dl>
<dl> 
<dt><b>auth/slurm</b></dt> 
<dd>Use Slurm's internal authentication plugin.</dd>
</dl>
<dl> 
<dt><b>CommitDelay</b></dt> 
<dd>How many seconds between commits on a connection from a Slurmctld. This speeds up inserts into the database dramatically. If you are running a very high throughput of jobs you should consider setting this. In testing, 1 second improves the slurmdbd performance dramatically and reduces overhead. There is a small probability of data loss though since this creates a window in which if the slurmdbd exits abnormally for any reason the data not committed could be lost. While this situation should be very rare, it does present an extremely small risk, but may be the only way to run in extremely heavy environments. In all honesty, the risk is quite low, but still present.</dd>
</dl>
<dl> 
<dt><b>CommunicationParameters</b></dt> 
<dd>Comma separated options identifying communication options.</dd>
</dl> <dl> 
<dt><b>DisableIPv4</b></dt> 
<dd>Disable IPv4 only operation for the slurmdbd. This should also be set in your <b>slurm.conf</b> file.</dd>
</dl>
<dl> 
<dt><b>EnableIPv6</b></dt> 
<dd>Enable using IPv6 addresses for the slurmdbd. When using both IPv4 and IPv6, address family preferences will be based on your /etc/gai.conf file. This should also be set in your <b>slurm.conf</b> file.</dd>
</dl>
<dl> 
<dt><b>keepaliveinterval</b>=Specifies the interval, in seconds, between keepalive probes on idle</dt> 
<dd>connections. This affects most outgoing connections from the slurmdbd (e.g. between the primary and backup, or from the slurmdbd to the slurmctld). The default value is 30 seconds.</dd>
</dl>
<dl> 
<dt><b>keepaliveprobes</b>=Specifies the number of unacknowledged keepalive probes sent before considering</dt> 
<dd>a connection broken. This affects most outgoing connections from the slurmdbd (e.g. between the primary and backup, or from the slurmdbd to the slurmctld). The default value is 3.</dd>
</dl>
<dl> 
<dt><b>keepalivetime</b>=Specifies how long, in seconds, a connection must be idle before starting to</dt> 
<dd>send keepalive probes as well as how long to delay closing a connection to process messages still in the queue. This affects most outgoing connections from the slurmdbd (e.g. between the primary and backup, or from the slurmdbd to the slurmctld). The default value is 30 seconds.</dd>
</dl>
<dl> 
<dt><b>DbdAddr</b></dt> 
<dd>Name that <b>DbdHost</b> should be referred to in establishing a communications path. This name will be used as an argument to the getaddrinfo() function for identification. For example, &quot;elx0000&quot; might be used to designate the Ethernet address for node &quot;lx0000&quot;. By default the <b>DbdAddr</b> will be identical in value to <b>DbdHost</b>.</dd>
</dl>
<dl> 
<dt><b>DbdBackupHost</b></dt> 
<dd>The short, or long, name of the machine where the backup Slurm Database Daemon is executed (i.e. the name returned by the command &quot;hostname -s&quot;). This host must have access to the same underlying database specified by the 'Storage' options mentioned below.</dd>
</dl>
<dl> 
<dt><b>DbdHost</b></dt> 
<dd>The short, or long, name of the machine where the Slurm Database Daemon is executed (i.e. the name returned by the command &quot;hostname -s&quot;). This value must be specified.</dd>
</dl>
<dl> 
<dt><b>DbdPort</b></dt> 
<dd>The port number that the Slurm Database Daemon (slurmdbd) listens to for work. The default value is SLURMDBD_PORT as established at system build time. If no value is explicitly specified, it will be set to 6819. This value must be equal to the <b>AccountingStoragePort</b> parameter in the slurm.conf file.</dd>
</dl>
<dl> 
<dt><b>DebugFlags</b></dt> 
<dd>Defines specific subsystems which should provide more detailed event logging. Multiple subsystems can be specified with comma separators. Most DebugFlags will result in additional logging messages for the identified subsystems if <b>DebugLevel</b> is at 'verbose' or higher. More logging may impact performance. Valid subsystems available today (with more to come) include:</dd>
</dl> <dl> 
<dt><b>AuditRPCs</b></dt> 
<dd>For all inbound RPCs to slurmdbd, print the originating address, authenticated user, and RPC type before the connection is processed.</dd>
</dl>
<dl> 
<dt><b>DB_ARCHIVE</b></dt> 
<dd>SQL statements/queries when dealing with archiving and purging the database.</dd>
</dl>
<dl> 
<dt><b>DB_ASSOC</b></dt> 
<dd>SQL statements/queries when dealing with associations in the database.</dd>
</dl>
<dl> 
<dt><b>DB_EVENT</b></dt> 
<dd>SQL statements/queries when dealing with (node) events in the database.</dd>
</dl>
<dl> 
<dt><b>DB_JOB</b></dt> 
<dd>SQL statements/queries when dealing with jobs in the database.</dd>
</dl>
<dl> 
<dt><b>DB_QOS</b></dt> 
<dd>SQL statements/queries when dealing with QOS in the database.</dd>
</dl>
<dl> 
<dt><b>DB_QUERY</b></dt> 
<dd>SQL statements/queries when dealing with transactions and such in the database.</dd>
</dl>
<dl> 
<dt><b>DB_RESERVATION</b></dt> 
<dd>SQL statements/queries when dealing with reservations in the database.</dd>
</dl>
<dl> 
<dt><b>DB_RESOURCE</b></dt> 
<dd>SQL statements/queries when dealing with resources like licenses in the database.</dd>
</dl>
<dl> 
<dt><b>DB_STEP</b></dt> 
<dd>SQL statements/queries when dealing with steps in the database.</dd>
</dl>
<dl> 
<dt><b>DB_TRES</b></dt> 
<dd>SQL statements/queries when dealing with trackable resources in the database.</dd>
</dl>
<dl> 
<dt><b>DB_USAGE</b></dt> 
<dd>SQL statements/queries when dealing with usage queries and inserts in the database.</dd>
</dl>
<dl> 
<dt><b>DB_WCKEY</b></dt> 
<dd>SQL statements/queries when dealing with wckeys in the database.</dd>
</dl>
<dl> 
<dt><b>FEDERATION</b></dt> 
<dd>SQL statements/queries when dealing with federations in the database.</dd>
</dl>
<dl> 
<dt><b>Network</b></dt> 
<dd>Network details.</dd>
</dl>
<dl> 
<dt><b>NetworkRaw</b></dt> 
<dd>Dump raw hex values of key Network communications.</dd>
</dl>
<dl> 
<dt><b>thread</b></dt> 
<dd>Thread and work management.</dd>
</dl>
<dl> 
<dt><b>TLS</b></dt> 
<dd>TLS plugin</dd>
</dl>
<dl> 
<dt><b>DebugLevel</b></dt> 
<dd>The level of detail to provide the Slurm Database Daemon's logs. The default value is <b>info</b>.</dd>
</dl> <dl> 
<dt><b>quiet</b></dt> 
<dd>Log nothing</dd>
</dl>
<dl> 
<dt><b>fatal</b></dt> 
<dd>Log only fatal errors</dd>
</dl>
<dl> 
<dt><b>error</b></dt> 
<dd>Log only errors</dd>
</dl>
<dl> 
<dt><b>info</b></dt> 
<dd>Log errors and general informational messages</dd>
</dl>
<dl> 
<dt><b>verbose</b></dt> 
<dd>Log errors and verbose informational messages</dd>
</dl>
<dl> 
<dt><b>debug</b></dt> 
<dd>Log errors and verbose informational messages and debugging messages</dd>
</dl>
<dl> 
<dt><b>debug2</b></dt> 
<dd>Log errors and verbose informational messages and more debugging messages</dd>
</dl>
<dl> 
<dt><b>debug3</b></dt> 
<dd>Log errors and verbose informational messages and even more debugging messages</dd>
</dl>
<dl> 
<dt><b>debug4</b></dt> 
<dd>Log errors and verbose informational messages and even more debugging messages</dd>
</dl>
<dl> 
<dt><b>debug5</b></dt> 
<dd>Log errors and verbose informational messages and even more debugging messages</dd>
</dl>
<dl> 
<dt><b>DebugLevelSyslog</b></dt> 
<dd>The slurmdbd daemon will log events to the syslog file at the specified level of detail. If not set, the slurmdbd daemon will log to syslog at level <b>fatal</b>, unless there is no <b>LogFile</b> and it is running in the background, in which case it will log to syslog at the level specified by <b>DebugLevel</b> (at <b>fatal</b> in the case that <b>DebugLevel</b> is set to <b>quiet</b>) or it is run in the foreground, when it will be set to quiet.</dd>
</dl> <dl> 
<dt><b>quiet</b></dt> 
<dd>Log nothing</dd>
</dl>
<dl> 
<dt><b>fatal</b></dt> 
<dd>Log only fatal errors</dd>
</dl>
<dl> 
<dt><b>error</b></dt> 
<dd>Log only errors</dd>
</dl>
<dl> 
<dt><b>info</b></dt> 
<dd>Log errors and general informational messages</dd>
</dl>
<dl> 
<dt><b>verbose</b></dt> 
<dd>Log errors and verbose informational messages</dd>
</dl>
<dl> 
<dt><b>debug</b></dt> 
<dd>Log errors and verbose informational messages and debugging messages</dd>
</dl>
<dl> 
<dt><b>debug2</b></dt> 
<dd>Log errors and verbose informational messages and more debugging messages</dd>
</dl>
<dl> 
<dt><b>debug3</b></dt> 
<dd>Log errors and verbose informational messages and even more debugging messages</dd>
</dl>
<dl> 
<dt><b>debug4</b></dt> 
<dd>Log errors and verbose informational messages and even more debugging messages</dd>
</dl>
<dl> 
<dt><b>debug5</b></dt> 
<dd>Log errors and verbose informational messages and even more debugging messages</dd>
<dd><b>NOTE</b>: By default, Slurm's systemd service file starts the slurmdbd daemon in the foreground with the -D option. This means that systemd will capture stdout/stderr output and print that to syslog, independent of Slurm printing to syslog directly. To prevent systemd from doing this, add &quot;StandardOutput=null&quot; and &quot;StandardError=null&quot; to the respective service files or override files.</dd></dl>
<dl> 
<dt><b>DefaultQOS</b></dt> 
<dd>When adding a new cluster this will be used as the qos for the cluster unless something is explicitly set by the admin with the create.</dd>
</dl>
<dl> 
<dt><b>DisableArchiveCommands</b></dt> 
<dd>Disable the ability to run sacctmgr archive commands.</dd>
</dl>
<dl> 
<dt><b>DisableCoordDBD</b></dt> 
<dd>Disable the coordinator status in all slurmdbd interactions. <p>When this is set, a coordinator may not do the following in slurmdbd as they relate to the account(s) they coordinate:</p> <p>Add accounts <br/> Add/Modify/Remove associations <br/> Add/Remove coordinators <br/> Add/Modify/Remove users</p> <p>Boolean, yes to turn on, no (default) to recognize coordinator status in all slurmdbd interactions.</p> </dd>
</dl>
<dl> 
<dt><b>DisableRollups</b></dt> 
<dd>Disable automatic rollups of job usage data. This will prevent sreport from having any usage data to show but will reduce load on the database. Re-enabling rollups will not generate any previously skipped rollups. Accepted values are yes or no. The default value is no.</dd>
</dl>
<dl> 
<dt><b>HashPlugin</b></dt> 
<dd>Identifies the type of hash plugin to use for network communication. Acceptable values include:  </dd>
</dl> <dl> 
<dt><b>hash/k12</b></dt> 
<dd>Hashes are generated by the KangorooTwelve cryptographic hash function. This is the default.</dd>
</dl>
<dl> 
<dt><b>hash/sha3</b></dt> 
<dd>Hashes are generated by the SHA-3 cryptographic hash function.</dd>
<dd> <p><b>NOTE</b>: Make sure that HashPlugin has the same value both in slurm.conf and in slurmdbd.conf.</p>  </dd></dl>
<dl> 
<dt><b>LogFile</b></dt> 
<dd>Fully qualified pathname of a file into which the Slurm Database Daemon's logs are written. The default value is none (performs logging via syslog). <br/> See the section <b>LOGGING</b> in the slurm.conf man page if a pathname is specified.</dd>
</dl>
<dl> 
<dt><b>LogTimeFormat</b></dt> 
<dd>Format of the timestamp in slurmdbd log files. Accepted format values include &quot;iso8601&quot;, &quot;iso8601_ms&quot;, &quot;rfc5424&quot;, &quot;rfc5424_ms&quot;, &quot;rfc3339&quot;, &quot;clock&quot;, &quot;short&quot; and &quot;thread_id&quot;. The values ending in &quot;_ms&quot; differ from the ones without in that fractional seconds with millisecond precision are printed. The default value is &quot;iso8601_ms&quot;. The &quot;rfc5424&quot; formats are the same as the &quot;iso8601&quot; formats except that the timezone value is also shown. The &quot;clock&quot; format shows a timestamp in microseconds retrieved with the C standard clock() function. The &quot;short&quot; format is a short date and time format. The &quot;thread_id&quot; format shows the timestamp in the C standard ctime() function form without the year but including the microseconds, the daemon's process ID and the current thread name and ID.</dd>
</dl>
<dl> 
<dt><b>MaxPurgeLimit</b></dt> 
<dd>When archiving and purging records, limit each individual operation to this many rows. The operations will then repeat until all targeted rows are processed. This limit ensures that locks will periodically be released, allowing other database operations to occur. A lower limit will release locks more frequently, which may improve system responsiveness while purging records from large tables. However, a lower limit will also increase the total amount of time required to complete the purge. In most cases it is not recommended to set a higher limit than default. Default value is 50000.</dd>
</dl>
<dl> 
<dt><b>MaxQueryTimeRange</b></dt> 
<dd>Return an error if a query is against too large of a time span, to prevent ill-formed queries from causing performance problems within SlurmDBD. Default value is INFINITE which allows any queries to proceed. Accepted time formats are the same as the MaxTime option in slurm.conf. Operator and higher privileged users are exempt from this restriction. Note that queries which attempt to return over 3GiB of data will still fail to complete with ESLURM_RESULT_TOO_LARGE.</dd>
</dl>
<dl> 
<dt><b>MessageTimeout</b></dt> 
<dd>Time permitted for a round-trip communication to complete in seconds. Default value is 10 seconds.</dd>
</dl>
<dl> 
<dt><b>Parameters</b></dt> 
<dd>Contains arbitrary comma separated parameters used to alter the behavior of the slurmdbd.</dd>
</dl> <dl> 
<dt><b>PreserveCaseUser</b></dt> 
<dd>When defining users, preserve case on the username. Otherwise, the name is forced to lowercase.</dd> 
<dt><b>PreserveCaseResource</b></dt> 
<dd>When defining resources, preserve case on the resource name. Otherwise, the name is forced to lowercase.</dd>
</dl>
<dl> 
<dt><b>PidFile</b></dt> 
<dd>Fully qualified pathname of a file into which the Slurm Database Daemon may write its process ID. This may be used for automated signal processing. The default value is &quot;/var/run/slurmdbd.pid&quot;.</dd>
</dl>
<dl> 
<dt><b>PluginDir</b></dt> 
<dd>Identifies the places in which to look for Slurm plugins. This is a colon-separated list of directories, like the PATH environment variable. The default value is the prefix given at configure time + &quot;/lib/slurm&quot;.</dd>
</dl>
<dl> 
<dt><b>PrivateData</b></dt> 
<dd>This controls what type of information is hidden from regular users. By default, all information is visible to all users. User <b>SlurmUser</b>, <b>root</b>, and users with AdminLevel=Admin can always view all information. Multiple values may be specified with a comma separator. Acceptable values include:</dd>
</dl> <dl> 
<dt><b>accounts</b></dt> 
<dd>prevents users from viewing any account definitions unless they are coordinators of them.</dd>
</dl>
<dl> 
<dt><b>events</b></dt> 
<dd>prevents users from viewing event information unless they have operator status or above.</dd>
</dl>
<dl> 
<dt><b>jobs</b></dt> 
<dd>prevents users from viewing job records belonging to other users unless they are coordinators of the account running the job when using sacct.</dd>
</dl>
<dl> 
<dt><b>reservations</b></dt> 
<dd>restricts getting reservation information to users with operator status and above.</dd>
</dl>
<dl> 
<dt><b>usage</b></dt> 
<dd>prevents users from viewing usage of any other user. This applies to sreport.</dd>
</dl>
<dl> 
<dt><b>users</b></dt> 
<dd>prevents users from viewing information of any user other than themselves, this also makes it so users can only see associations they deal with. Coordinators can see associations of all users in the account they are coordinator of, but can only see themselves when listing users.</dd>
</dl>
<dl> 
<dt><b>PurgeEventAfter</b></dt> 
<dd>Automatically purge cluster event records older than the stated time. This includes node down times and such. Units are months (default), days, or hours. The purge occurs at the start of each month, day, or hour, depending on which unit is used. For example, the values &quot;2months&quot; and &quot;60days&quot; would affect roughly the same records, but the latter would execute the purge daily instead of monthly. If not set (default), then event records are never purged.</dd>
</dl>
<dl> 
<dt><b>PurgeJobAfter</b></dt> 
<dd>Automatically purge job records older than the stated time (based on end time). Aggregated information will be preserved to &quot;PurgeUsageAfter&quot;. Units are months (default), days, or hours. The purge occurs at the start of each month, day, or hour, depending on which unit is used. For example, the values &quot;2months&quot; and &quot;60days&quot; would affect roughly the same records, but the latter would execute the purge daily instead of monthly. If not set (default), then job records are never purged. <p><b>NOTE</b>: This includes job scripts and job environments if their specific purge options (<b>PurgeJobScriptAfter</b> and <b>PurgeJobEnvAfter</b>) are not set.</p> </dd>
</dl>
<dl> 
<dt><b>PurgeJobScriptAfter</b></dt> 
<dd>Automatically purge job script records older than the stated time (based on end time). Units are months (default), days, or hours. The purge occurs at the start of each month, day, or hour, depending on which unit is used. For example, the values &quot;2months&quot; and &quot;60days&quot; would affect roughly the same records, but the latter would execute the purge daily instead of monthly. If not set (default), then job script records are purged according to <b>PurgeJobAfter</b>.</dd>
</dl>
<dl> 
<dt><b>PurgeJobEnvAfter</b></dt> 
<dd>Automatically purge job environment records older than the stated time (based on end time). Units are months (default), days, or hours. The purge occurs at the start of each month, day, or hour, depending on which unit is used. For example, the values &quot;2months&quot; and &quot;60days&quot; would affect roughly the same records, but the latter would execute the purge daily instead of monthly. If not set (default), then job environment records are purged according to <b>PurgeJobAfter</b>.</dd>
</dl>
<dl> 
<dt><b>PurgeResvAfter</b></dt> 
<dd>Automatically purge reservation records older than the stated time (based on end time). Aggregated information will be preserved to &quot;PurgeUsageAfter&quot;. Units are months (default), days, or hours. The purge occurs at the start of each month, day, or hour, depending on which unit is used. For example, the values &quot;2months&quot; and &quot;60days&quot; would affect roughly the same records, but the latter would execute the purge daily instead of monthly. If not set (default), then reservation records are never purged.</dd>
</dl>
<dl> 
<dt><b>PurgeStepAfter</b></dt> 
<dd>Automatically purge job step records older than the stated time (based on end time). Aggregated information will be preserved to &quot;PurgeUsageAfter&quot;. Units are months (default), days, or hours. The purge occurs at the start of each month, day, or hour, depending on which unit is used. For example, the values &quot;2months&quot; and &quot;60days&quot; would affect roughly the same records, but the latter would execute the purge daily instead of monthly. If not set (default), then job step records are never purged.</dd>
</dl>
<dl> 
<dt><b>PurgeSuspendAfter</b></dt> 
<dd>Automatically purge job suspend records older than the stated time (based on end time). Aggregated information will be preserved to &quot;PurgeUsageAfter&quot;. Units are months (default), days, or hours. The purge occurs at the start of each month, day, or hour, depending on which unit is used. For example, the values &quot;2months&quot; and &quot;60days&quot; would affect roughly the same records, but the latter would execute the purge daily instead of monthly. If not set (default), then suspend records are never purged.</dd>
</dl>
<dl> 
<dt><b>PurgeTXNAfter</b></dt> 
<dd>Automatically purge transaction records older than the stated time. Units are months (default), days, or hours. The purge occurs at the start of each month, day, or hour, depending on which unit is used. For example, the values &quot;2months&quot; and &quot;60days&quot; would affect roughly the same records, but the latter would execute the purge daily instead of monthly. If not set (default), then transaction records are never purged.</dd>
</dl>
<dl> 
<dt><b>PurgeUsageAfter</b></dt> 
<dd>Automatically purge usage records (Cluster, Association, QOS and WCKey) older than the stated time (based on creation or last modified time). These tables are the source for reports generated by the sreport(1) command. Units are months (default), days, or hours. The purge occurs at the start of each month, day, or hour, depending on which unit is used. For example, the values &quot;2months&quot; and &quot;60days&quot; would affect roughly the same records, but the latter would execute the purge daily instead of monthly. If not set (default), then usage records are never purged.</dd>
</dl>
<dl> 
<dt><b>SlurmUser</b></dt> 
<dd>The name of the user that the <b>slurmdbd</b> daemon executes as. This user should match the SlurmUser used for all instances of slurmctld that report to slurmdbd. It must exist on the machine executing the Slurm Database Daemon and have the same UID as the hosts on which <b>slurmctld</b> executes. For security purposes, a user other than &quot;root&quot; is recommended. The default value is &quot;root&quot;. <p><b>NOTE</b>: If the SlurmUser for slurmctld is root you can still use a non-root SlurmUser for slurmdbd (in any other case, both SlurmUsers should match) by explicitly setting the user's AdminLevel to Admin. After adding a user in this way, you must restart slurmctld.</p> </dd>
</dl>
<dl> 
<dt><b>StorageBackupHost</b></dt> 
<dd>Define the name of the backup host the database is running where we are going to store the data. This can be viewed as a backup solution when the StorageHost is not responding. It is up to the backup solution to enforce the coherency of the accounting information between the two hosts. With clustered database solutions (active/passive HA), you would not need to use this feature. Can be a UNIX socket, e.g., &quot;unix:/path/to/socket&quot;. Default is none.</dd>
</dl>
<dl> 
<dt><b>StorageHost</b></dt> 
<dd>Define the name of the host the database is running where we are going to store the data. This can be the host on which slurmdbd executes, but for larger systems, we recommend keeping the database on a separate machine. Can be a UNIX socket, e.g., &quot;unix:/path/to/socket&quot;. Default is &quot;localhost&quot;.</dd>
</dl>
<dl> 
<dt><b>StorageLoc</b></dt> 
<dd>Specify the name of the database as the location where accounting records are written. Defaults to &quot;slurm_acct_db&quot;.</dd>
</dl>
<dl> 
<dt><b>StorageParameters</b></dt> 
<dd>Comma separated list of key-value pair parameters.</dd>
</dl> <dl> 
<dt><b>SSL_CERT</b></dt> 
<dd>The path name of the client public key certificate file.</dd>
</dl>
<dl> 
<dt><b>SSL_CA</b></dt> 
<dd>The path name of the Certificate Authority (CA) certificate file.</dd>
</dl>
<dl> 
<dt><b>SSL_CAPATH</b></dt> 
<dd>The path name of the directory that contains trusted SSL CA certificate files.</dd>
</dl>
<dl> 
<dt><b>SSL_KEY</b></dt> 
<dd>The path name of the client private key file.</dd>
</dl>
<dl> 
<dt><b>SSL_CIPHER</b></dt> 
<dd>The list of permissible ciphers for SSL encryption.</dd>
</dl>
<dl> 
<dt><b>token_duration</b></dt> 
<dd>Duration in seconds to cache generated database passwords before requesting a new one from the StoragePassScript. Typically the token should refresh prior to actual expiration; upon token generation failure the cached token will continue to be used to avoid transient generation failures from causing connection failures. Default value is 300 seconds (5 minutes).</dd>
</dl>
<dl> 
<dt><b>StoragePass</b></dt> 
<dd>Define the password used to gain access to the database to store the job accounting data. The '#' character is not permitted in a password.</dd>
</dl>
<dl> 
<dt><b>StoragePassScript</b></dt> 
<dd>Absolute path to an executable script that generates ephemeral authentication tokens for database connections which are used instead of <b>StoragePass</b>. The script must output the password/token to stdout and exit with status 0 on success. This allows dynamic password generation, instead of storing static credentials in configuration files. The script must be owned and executable by SlurmUser.</dd>
<dd>Environment variables provided to the script:</dd></dl> <dl> 
<dt><b>SLURM_STORAGE_HOSTNAME</b></dt> 
<dd>Database hostname</dd> 
<dt><b>SLURM_STORAGE_PORT</b></dt> 
<dd>Database port number</dd> 
<dt><b>SLURM_STORAGE_USER</b></dt> 
<dd>Database username</dd>
<dd>Expected output format: <br/> <b>TOKEN=</b><i>&lt;authentication_token&gt;</i></dd> 
 
<dd>The script must exit with status 0 on success, non-zero on failure. Any output to stderr will be logged as an error. If there is a backup host specified, the script will still be provided the main hostname and the same token is used for both hosts.</dd></dl>
<dl> 
<dt><b>StoragePort</b></dt> 
<dd>The port number that the Slurm Database Daemon (slurmdbd) communicates with the database. Default is 3306.</dd>
</dl>
<dl> 
<dt><b>StorageType</b></dt> 
<dd>Define the accounting storage mechanism type. Acceptable values at present include &quot;accounting_storage/mysql&quot;. The value &quot;accounting_storage/mysql&quot; indicates that accounting records should be written to a MySQL or MariaDB database specified by the <b>StorageLoc</b> parameter. This value must be specified.</dd>
</dl>
<dl> 
<dt><b>StorageUser</b></dt> 
<dd>Define the name of the user we are going to connect to the database with to store the job accounting data. If no value is specified, the user that started the slurmdbd will be used.</dd>
</dl>
<dl> 
<dt><b>TCPTimeout</b></dt> 
<dd>Time permitted for TCP connection to be established. Default value is 2 seconds.</dd>
</dl>
<dl> 
<dt><b>TLSParameters</b></dt> 
<dd>Comma-separated options identifying TLS options. Supported values include:</dd>
</dl> <dl> 
<dt><b>ca_cert_file=</b></dt> 
<dd>Path of certificate authority (CA) certificate. Must exist on all hosts and be accessible by all Slurm components. File permissions must be 644, and owned by SlurmUser/root. <p>Default path is &quot;ca_cert.pem&quot; in the Slurm configuration directory</p> </dd>
</dl>
<dl> 
<dt><b>dbd_cert_file=</b></dt> 
<dd>Path of certificate used by slurmdbd. Must chain to <b>ca_cert_file</b>. Should only exist on host running slurmdbd. File permissions must be 600, and owned by SlurmUser. <p>Default path is &quot;dbd_cert.pem&quot; in the Slurm configuration directory</p> </dd>
</dl>
<dl> 
<dt><b>dbd_cert_key_file=</b></dt> 
<dd>Path of private key that accompanies <b>dbd_cert_file</b>. Should only exist on host running slurmdbd. File permissions must be 600, and owned by SlurmUser. <p>Default path is &quot;dbd_cert_key.pem&quot; in the Slurm configuration directory</p> </dd>
</dl>
<dl> 
<dt><b>load_system_certificates</b></dt> 
<dd>Load certificates found in default system locations (e.g. /etc/ssl) into trust store. <p>Default is to not load system certificates, and to rely solely on <b>ca_cert_file</b> to establish trust.</p> </dd>
</dl>
<dl> 
<dt><b>security_policy_version=</b></dt> 
<dd>Security policy version used by s2n. See s2n documentation for more details. Default security policy is &quot;20230317&quot;, which is FIPS compliant and includes TLS 1.3.</dd>
</dl>
<dl> 
<dt><b>TLSType</b></dt> 
<dd>Specify the TLS implementation that will be used. When set to a TLS plugin, <b>slurmdbd</b> requires TLS on inbound connections and closes any that is not TLS wrapped. Refer to the TLS guide for more details: &lt;https://slurm.schedmd.com/tls.html&gt; Defaults to <b>tls/none</b>. <br/> Acceptable values at present:</dd>
</dl> <dl> 
<dt><b>tls/none</b></dt> 
<dd>No TLS. This is the default.</dd>
</dl>
<dl> 
<dt><b>tls/s2n</b></dt> 
<dd>Use the s2n TLS plugin.</dd>
</dl>
<dl> 
<dt><b>TrackSlurmctldDown</b></dt> 
<dd>Boolean yes or no. If set the slurmdbd will mark all idle resources on the cluster as down when a slurmctld disconnects or is no longer reachable. The default is no.</dd>
</dl>
<dl> 
<dt><b>TrackWCKey</b></dt> 
<dd>Boolean yes or no. Used to set display and track of the Workload Characterization Key. Must be set to track wckey usage. This must be set to generate rolled up usage tables from WCKeys. <b>NOTE</b>: If TrackWCKey is set here and not in your various slurm.conf files all jobs will be attributed to their default WCKey.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>#
# Sample /etc/slurmdbd.conf
#
ArchiveEvents=yes
ArchiveJobs=yes
ArchiveResvs=yes
ArchiveSteps=no
ArchiveSuspend=no
ArchiveTXN=no
ArchiveUsage=no
#ArchiveScript=/usr/sbin/slurm.dbd.archive
AuthInfo=/var/run/munge/munge.socket.2
AuthType=auth/munge
DbdHost=db_host
DebugLevel=info
PurgeEventAfter=1month
PurgeJobAfter=12month
PurgeResvAfter=1month
PurgeStepAfter=1month
PurgeSuspendAfter=1month
PurgeTXNAfter=12month
PurgeUsageAfter=24month
LogFile=/var/log/slurmdbd.log
PidFile=/var/run/slurmdbd.pid
SlurmUser=slurm_mgr
StoragePass=password_to_database
StorageType=accounting_storage/mysql
StorageUser=database_mgr</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2008-2010 Lawrence Livermore National Security. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>FILES</h2>
<p>/etc/slurmdbd.conf</p>
 <h2>SEE ALSO</h2>
<p><b>slurm.conf</b>(5), <b>slurmctld</b>(8), <b>slurmdbd</b>(8) <b>syslog</b> (2)</p>
