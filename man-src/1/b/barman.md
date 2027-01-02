---
title: "barman(1)"
name: "barman"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman/"
description: "barman – Barman Commands"
---

<p>barman – Barman Commands</p>
<p>Barman has a command-line interface named <b>barman</b>, which is used basically to interact with Barman's backend.</p>
<p>Before jumping into each of the sub-commands of <b>barman</b>, be aware that <b>barman</b> has global options available for all of the sub-commands. These options can modify the behavior of the sub-commands and can be used as follows:</p> <h2>BARMAN</h2> <h3>Synopsis</h3> 
<pre>barman
    [ { -c | --config } CONFIG ]
    [ { --color | --colour } { never | always | auto } ]
    [ { -d | --debug } ]
    [ { -f | --format } { json | console } ]
    [ { -h | --help } ]
    [ --log-level { NOTSET | DEBUG | INFO | WARNING | ERROR | CRITICAL } ]
    [ { -q | --quiet } ]
    [ { -v | --version } ]
    [ SUBCOMMAND ]
</pre>
<p><b>Note:</b></p> <p>This is the syntax for the synopsis:</p>
<ul> <li>Options between square brackets are optional.</li> <li>Options between curly brackets represent a choose one of set operation.</li> <li>Options with <b>[ ... ]</b> can be specified multiple times.</li> <li>Things written in uppercase represent a literal that should be given a value to.</li>
</ul>
<p>We will use this same syntax when describing <b>barman</b> sub-commands in the following sections.</p>
<p>Also, when describing sub-commands in the following sections, the commands' synopsis should be seen as a replacement for the <b>SUBCOMMAND</b>.</p>
<h3>Parameters</h3> <dl> 
<dt><b><b>-c</b> / <b>--config CONFIG</b></b></dt> 
<dd>Specify the configuration file to be used. Defaults to <b>/etc/barman.conf</b> if not provided.</dd> 
<dt><b><b>--color</b> / <b>--colour { never | always | auto }</b></b></dt> 
<dd>Control whether to use colors in the output. The default is <b>auto</b>. Options are:</dd>
</dl> <ul> <li><b>never</b>: Do not use color.</li> <li><b>always</b>: Always use color.</li> <li><b>auto</b>: Use color if the output is to a terminal.</li>
</ul>
<dl> 
<dt><b><b>-d</b> / <b>--debug</b></b></dt> 
<dd>Enable debug output. Default is <b>false</b>. Provides detailed logging information for troubleshooting.</dd> 
<dt><b><b>-f</b> / <b>--format { json | console }</b></b></dt> 
<dd>Specify the output format. Options are:</dd>
</dl> <ul> <li><b>json</b>: Output in JSON format.</li> <li><b>console</b>: Output in human-readable format (default).</li>
</ul>
<dl> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--log-level { NOTSET | DEBUG | INFO | WARNING | ERROR | CRITICAL }</b></b></dt> 
<dd>Override the default logging level. Options are:</dd>
</dl> <ul> <li><b>NOTSET</b>: This is the default level when no specific logging level is set. It essentially means &quot;no filtering&quot; of log messages, allowing all messages to be processed according to the levels that are set in the configuration.</li> <li><b>DEBUG</b>: This level is used for detailed, diagnostic information, often useful for developers when diagnosing problems. It includes messages that are more granular and detailed, intended to help trace the execution of the program.</li> <li><b>INFO</b>: This level provides general information about the application's normal operation. It's used for messages that indicate the progress of the application or highlight key points in the execution flow that are useful but not indicative of any issues.</li> <li><b>WARNING</b>: This level indicates that something unexpected happened or that there might be a potential problem. It's used for messages that are not critical but could be of concern, signaling that attention might be needed.</li> <li><b>ERROR</b>: This level is used when an error occurs that prevents a particular operation from completing successfully. It's used to indicate significant issues that need to be addressed but do not necessarily stop the application from running.</li> <li><b>CRITICAL</b>: This is the highest level of severity, indicating a serious error that has likely caused the application to terminate or will have severe consequences if not addressed immediately. It's used for critical issues that demand urgent attention.</li>
</ul>
<dl> 
<dt><b><b>-q</b> / <b>--quiet</b></b></dt> 
<dd>Suppress all output. Useful for cron jobs or automated scripts.</dd> 
<dt><b><b>-v</b> / <b>--version</b></b></dt> 
<dd>Show the program version number and exit.</dd>
</dl><h2>SHORTCUTS</h2>
<p>For some commands, you can use the following shortcuts or aliases to identify a backup for a given server. Specifically, the <b>all</b> shortcut can be used to identify all servers:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>all</b></td> <td>All available servers</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>first/oldest</b></td> <td>Oldest available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last/latest</b></td> <td>Most recent available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last-full/latest-full</b></td> <td>Most recent full backup taken with methods <b>rsync</b> or <b>postgres</b>.</td> </tr> <tr> <td style="border-right-style: solid;"><b>last-failed</b></td> <td>Most recent backup that failed, in chronological order.</td> </tr>
</table> <h2>EXIT STATUSES</h2>
<p>Status code <b>0</b> means <b>success</b>, while status code <b>Non-Zero</b> means <b>failure</b>.</p> <h2>SUB-COMMANDS</h2>
<p><b>barman</b> exposes several handy operations. This section is intended to describe each of them.</p>
<p>In the following sections you can find a description of each command implemented by <b>barman</b>. Some of these commands may have more detailed information in another main section in this documentation. If that is the case, a reference is provided to help you quickly navigate to it.</p> <h3><b>barman</b> <b>archive-wal</b></h3> <h3>Synopsis</h3> 
<pre>archive-wal
    [ { -h | --help } ]
    SERVER_NAME
</pre>
<h3>Description</h3>
<p>Fetch WAL files received from either the standard <b>archive_command</b> or streaming replication with <b>pg_receivewal</b> and store them in the server's WAL archive. If you have enabled <b>compression</b> in the configuration file, the WAL files will be compressed before they are archived.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h3><b>barman</b> <b>backup</b></h3> <h3>Synopsis</h3> 
<pre>backup
    [ --bwlimit KBPS ]
    [ --cloud-staging-directory PATH ]
    [ --cloud-staging-max-size SIZE ]
    [ { -h | --help } ]
    [ --incremental BACKUP_ID ]
    [ --immediate-checkpoint ]
    [ { -j | --jobs } PARALLEL_WORKERS ]
    [ --jobs-start-batch-period PERIOD ]
    [ --jobs-start-batch-size SIZE ]
    [ --keepalive-interval SECONDS ]
    [ --manifest ]
    [ --name NAME ]
    [ --no-immediate-checkpoint ]
    [ --no-manifest ]
    [ --no-retry ]
    [ --retry-sleep SECONDS ]
    [ --retry-times NUMBER ]
    [ --reuse-backup { off | copy | link } ]
    [ { --wait | -w } ]
    [ --wait-timeout SECONDS ]
    SERVER_NAME [ SERVER_NAME ... ]
</pre>
<h3>Description</h3>
<p>Execute a PostreSQL server backup. Barman will use the parameters specified in the Global and Server configuration files. Specify <b>all</b> shortcut instead of the server name to execute backups from all servers configured in the Barman node. You can also specify multiple server names in sequence to execute backups for specific servers.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node.</dd> 
<dt><b><b>--bwlimit</b></b></dt> 
<dd>Specify the maximum transfer rate in kilobytes per second. A value of 0 indicates no limit. This setting overrides the <b>bandwidth_limit</b> configuration option.</dd> 
<dt><b><b>--cloud-staging-directory</b></b></dt> 
<dd>A staging directory for when sending backups to a cloud object storage using <b>backup_method = postgres</b>. It is used as a temporary location for storing chunks of the backup before they are sent to the cloud. Defaults to <b>/tmp/barman/cloud-staging</b>.</dd> 
<dt><b><b>--cloud-staging-max-size</b></b></dt> 
<dd>The maximum size that <b>--cloud-staging-directory</b> can grow to before Barman stops generating new backup chunks. This is used to prevent the staging directory from growing in case the speed of uploading chunks does not keep up with the speed of streaming them from Postgres. The default value is <b>30Gi</b>. <p>Extremely low values are discouraged as they may lead to performance degradation. We recommend a minimum of at least <b>10Gi</b>. The optimal value will depend on the transfer speed of the backup to Barman and from Barman to the cloud, as well as the size of the backup.</p> <p>The accepted format is <b>n{k|Ki|M|Mi|G|Gi|T|Ti}</b> and case-sensitive, where <b>n</b> is an integer greater than zero, with an optional SI or IEC suffix. k stands for kilo with k = 1000, while Ki stands for kilobytes Ki = 1024. The rest of the options have the same reasoning for greater units of measure.</p> </dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--incremental</b></b></dt> 
<dd>Execute a block-level incremental backup. You must provide a <b>BACKUP_ID</b> or a shortcut to a previous backup, which will serve as the parent backup for the incremental backup. <p><b>Note:</b></p> </dd>
</dl> <p>The backup to be and the parent backup must have <b>backup_method=postgres</b>.</p><dl> 
<dt><b><b>--immediate-checkpoint</b></b></dt> 
<dd>Forces the initial checkpoint to be executed as soon as possible, overriding any value set for the <b>immediate_checkpoint</b> parameter in the configuration file.</dd> 
<dt><b><b>-j</b> / <b>--jobs</b></b></dt> 
<dd>Specify the number of parallel workers to use for copying files during the backup. This setting overrides the <b>parallel_jobs</b> parameter if it's specified in the configuration file.</dd> 
<dt><b><b>--jobs-start-batch-period</b></b></dt> 
<dd>Specify the time period, in seconds, for starting a single batch of jobs. This value overrides the <b>parallel_jobs_start_batch_period</b> parameter if it is set in the configuration file. The default is <b>1</b> second.</dd> 
<dt><b><b>--jobs-start-batch-size</b></b></dt> 
<dd>Specify the maximum number of parallel workers to initiate in a single batch. This value overrides the <b>parallel_jobs_start_batch_size</b> parameter if it is defined in the configuration file. The default is <b>10</b> workers.</dd> 
<dt><b><b>--keepalive-interval</b></b></dt> 
<dd>Specify an interval, in seconds, for sending a heartbeat query to the server to keep the libpq connection active during a Rsync backup. The default is <b>60</b> seconds. A value of <b>0</b> disables the heartbeat.</dd> 
<dt><b><b>--manifest</b></b></dt> 
<dd>Forces the creation of a backup manifest file upon completing a backup. Overrides the <b>autogenerate_manifest</b> parameter from the configuration file. Applicable only to rsync backup strategy.</dd> 
<dt><b><b>--name</b></b></dt> 
<dd>Specify a friendly name for this backup which can be used in place of the backup ID in barman commands.</dd> 
<dt><b><b>--no-immediate-checkpoint</b></b></dt> 
<dd>Forces the backup to wait for the checkpoint to be executed overriding any value set for the <b>immediate_checkpoint</b> parameter in the configuration file.</dd> 
<dt><b><b>--no-manifest</b></b></dt> 
<dd>Disables the automatic creation of a backup manifest file upon completing a backup. This setting overrides the <b>autogenerate_manifest</b> parameter from the configuration file and applies only to rsync backup strategy.</dd> 
<dt><b><b>--no-retry</b></b></dt> 
<dd>There will be no retry in case of an error. It is the same as setting <b>--retry-times 0</b>.</dd> 
<dt><b><b>--retry-sleep</b></b></dt> 
<dd>Specify the number of seconds to wait after a failed copy before retrying. This setting applies to both backup and recovery operations and overrides the <b>basebackup_retry_sleep</b> parameter if it is defined in the configuration file.</dd> 
<dt><b><b>--retry-times</b></b></dt> 
<dd>Specify the number of times to retry the base backup copy in case of an error. This applies to both backup and recovery operations and overrides the <b>basebackup_retry_times</b> parameter if it is set in the configuration file.</dd> 
<dt><b><b>--reuse-backup</b></b></dt> 
<dd>Overrides the behavior of the <b>reuse_backup</b> option configured in the configuration file. The possible values are:</dd>
</dl> <ul> <li><b>off</b>: Do not reuse the last available backup.</li> <li><b>copy</b>: Reuse the last available backup for a server and create copies of unchanged files (reduces backup time).</li> <li><b>link</b> (default): Reuse the last available backup for a server and create hard links to unchanged files (saves both backup time and space).</li>
</ul>
<p><b>Note:</b></p> <p>This will only have any effect if the last available backup was executed with <b>backup_method=rsync</b>.</p><dl> 
<dt><b><b>--wait</b> / <b>-w</b></b></dt> 
<dd>Wait for all necessary WAL files required by the base backup to be archived.</dd> 
<dt><b><b>--wait-timeout</b></b></dt> 
<dd>Specify the duration, in seconds, to wait for the required WAL files to be archived before timing out.</dd>
</dl><h3>Shortcuts</h3>
<p>Use shortcuts instead of <b>SERVER_NAME</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>all</b></td> <td>All available servers</td> </tr>
</table> <h3><b>barman</b> <b>check-backup</b></h3> <h3>Synopsis</h3> 
<pre>check-backup
    [ { -h | --help } ]
    SERVER_NAME BACKUP_ID
</pre>
<h3>Description</h3>
<p>Check that all necessary WAL files for verifying the consistency of a physical backup are properly archived. This command is automatically executed by the cron job and at the end of each backup operation. You can use a shortcut instead of <b>BACKUP_ID</b>.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node.</dd> 
<dt><b><b>BACKUP_ID</b></b></dt> 
<dd>Id of the backup in barman catalog.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h3>Shortcuts</h3>
<p>Use shortcuts instead of <b>BACKUP_ID</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>first/oldest</b></td> <td>Oldest available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last/latest</b></td> <td>Most recent available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last-full/latest-full</b></td> <td>Most recent full backup taken with methods <b>rsync</b> or <b>postgres</b>.</td> </tr> <tr> <td style="border-right-style: solid;"><b>last-failed</b></td> <td>Most recent backup that failed, in chronological order.</td> </tr>
</table> <h3><b>barman</b> <b>check</b></h3> <h3>Synopsis</h3> 
<pre>check
    [ { -h | --help } ]
    [ --nagios ]
    SERVER_NAME [ SERVER_NAME ... ]
</pre>
<h3>Description</h3>
<p>Display status information about a server, such as SSH connection, Postgres version, configuration and backup directories, archiving and streaming processes, replication slots, and more. Use <b>all</b> as shortcut to show diagnostic information for all configured servers.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--nagios</b></b></dt> 
<dd>Nagios plugin compatible output.</dd>
</dl><h3>Shortcuts</h3>
<p>Use shortcuts instead of <b>SERVER_NAME</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>all</b></td> <td>All available servers</td> </tr>
</table> <h3><b>barman</b> <b>cloud-wal-archive</b></h3> <h3>Synopsis</h3> 
<pre>cloud-wal-archive
    [ { -h | --help } ]
    [ { -p | --parallel } PARALLEL ]
    SERVER_NAME WAL_PATH
</pre>
<h3>Description</h3>
<p>Push a WAL file from the local disk to a configured cloud object storage. This command is intended to be used in the <b>archive_command</b> of a Postgres server when using the <b>local-to-cloud</b> backup method for taking base backups.</p>
<p><b>Note:</b></p> <p>The compression algorithm and level used for the WAL files can be configured in the Barman server configuration file. If not specified, the WAL file will be uploaded without compression.</p><h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>The name of the Postgres server for which the WAL file is being archived.</dd> 
<dt><b><b>WAL_PATH</b></b></dt> 
<dd>The value of the <b>%p</b> keyword (according to <b>archive_command</b>).</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>-p</b> / <b>--parallel</b></b></dt> 
<dd>Number of WALs to archive in parallel. When set to a value greater than <b>1</b>, up to <b>parallel - 1</b> additional WAL files that are ready in <b>pg_wal/archive_status</b> are uploaded concurrently in background processes after the primary WAL has been successfully archived. This can reduce WAL archival backlog during periods of high WAL generation. Defaults to the <b>cloud_wal_archive_parallel</b> server configuration value, which itself defaults to <b>0</b> (disabled).</dd>
</dl><h3><b>barman</b> <b>cloud-wal-restore</b></h3> <h3>Synopsis</h3> 
<pre>cloud-wal-restore
    [ { -h | --help } ]
    [ { -p | --parallel } PARALLEL ]
    [ --spool-dir SPOOL_DIR ]
    SERVER_NAME WAL_NAME WAL_DEST
</pre>
<h3>Description</h3>
<p>Pull a WAL file from a configured cloud object storage to the local disk. This command is intended to be used as <b>restore_command</b> in Postgres when restoring WALs from a cloud object storage.</p>
<p>This command requires the server to have cloud storage configured via <b>wals_directory</b> pointing to a cloud URL (e.g., <b>s3://barman/wals</b>).</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>The name of the Postgres server for which the WAL file is being restored.</dd> 
<dt><b><b>WAL_NAME</b></b></dt> 
<dd>The value of the <b>%f</b> keyword (according to <b>restore_command</b>).</dd> 
<dt><b><b>WAL_DEST</b></b></dt> 
<dd>The value of the <b>%p</b> keyword (according to <b>restore_command</b>).</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit.</dd> 
<dt><b><b>-p</b> / <b>--parallel</b></b></dt> 
<dd>Specifies the number of WAL files to peek and download in parallel. When set to a value greater than <b>1</b>, fetches the requested WAL file along with the next <b>N - 1</b> files simultaneously. The additional files are staged in the spool directory so that subsequent restore requests can be served immediately from local storage. Default is <b>0</b> (disabled).</dd> 
<dt><b><b>--spool-dir</b></b></dt> 
<dd>Directory used for staging extra WALs fetched when using <b>--parallel</b>. Default is <b>/var/tmp/walrestore</b>.</dd>
</dl><p><b>Tip:</b></p> <p>When using <b>--parallel</b> and both the <b>pg_wal</b> directory and the spool directory are on the same filesystem, WAL files are served faster because they are renamed rather than copied.</p><h3><b>barman</b> <b>config-switch</b></h3> <h3>Synopsis</h3> 
<pre>config-switch
    [ { -h | --help } ]
    SERVER_NAME { --reset | MODEL_NAME }
</pre>
<h3>Description</h3>
<p>Apply a set of configuration overrides from the model to a server in Barman. The final configuration will combine or override the server's existing settings with the ones specified in the model. You can reset the server configurations with the <b>--reset</b> argument.</p>
<p><b>Note:</b></p> <p>Only one model can be active at a time for a given server.</p><h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node.</dd> 
<dt><b><b>MODEL_NAME</b></b></dt> 
<dd>Name of the model.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--reset</b></b></dt> 
<dd>Reset the server's configurations.</dd>
</dl><h3><b>barman</b> <b>config-update</b></h3> <h3>Synopsis</h3> 
<pre>config-update
    [ { -h | --help } ]
    STRING
</pre>
<h3>Description</h3>
<p>Create or update the configurations for servers and/or models in Barman. The parameter should be a JSON string containing an array of documents. Each document must include a <b>scope</b> key, which can be either server or model, and either a <b>server_name</b> or <b>model_name</b> key, depending on the scope value. Additionally, the document should include other keys representing Barman configuration options and their desired values.</p>
<p><b>Note:</b></p> <p>The barman <b>config-update</b> command writes configuration options to a file named <b>.barman.auto.conf</b>, located in the <b>barman_home</b> directory. This configuration file has higher precedence and will override values from the global Barman configuration file (usually <b>/etc/barman.conf</b>) and from any included files specified in <b>configuration_files_directory</b> (typically files in <b>/etc/barman.d</b>). Be aware of this if you decide to manually modify configuration options in those files later.</p><h3>Parameters</h3> <dl> 
<dt><b><b>STRING</b></b></dt> 
<dd>List of JSON formatted string.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h3>Example</h3>
<p><b>JSON_STRING='[{“scope”: “server”, “server_name”: “my_server”, “archiver”:</b> <b>“on”, “streaming_archiver”: “off”}]'</b></p> <h3><b>barman</b> <b>cron</b></h3> <h3>Synopsis</h3> 
<pre>cron
    [ { -h | --help } ]
    [ --keep-descriptors ]
</pre>
<h3>Description</h3>
<p>Carry out maintenance tasks, such as enforcing retention policies or managing WAL files.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--keep-descriptors</b></b></dt> 
<dd>Keep the ^stdout^ and ^stderr^ streams of the Barman subprocesses connected to the main process. This is especially useful for Docker-based installations.</dd>
</dl><h3><b>barman</b> <b>delete</b></h3> <h3>Synopsis</h3> 
<pre>delete
    [ { -h | --help } ]
    SERVER_NAME BACKUP_ID
</pre>
<h3>Description</h3>
<p>Delete the specified backup. You can use a shortcut instead of <b>BACKUP_ID</b>.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>BACKUP_ID</b></b></dt> 
<dd>Id of the backup in barman catalog.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h3>Shortcuts</h3>
<p>Use shortcuts instead of <b>BACKUP_ID</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>first/oldest</b></td> <td>Oldest available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last/latest</b></td> <td>Most recent available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last-full/latest-full</b></td> <td>Most recent full backup taken with methods <b>rsync</b> or <b>postgres</b>.</td> </tr> <tr> <td style="border-right-style: solid;"><b>last-failed</b></td> <td>Most recent backup that failed, in chronological order.</td> </tr>
</table> <h3><b>barman</b> <b>diagnose</b></h3> <h3>Synopsis</h3> 
<pre>diagnose
    [ { -h | --help } ]
    [ --show-config-source ]
</pre>
<h3>Description</h3>
<p>Display diagnostic information about the Barman node, which is the server where Barman is installed, as well as all configured Postgres servers. This includes details such as global configuration, SSH version, Python version, rsync version, the current configuration and status of all servers, and many more.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--show-config-source</b></b></dt> 
<dd>Include the source file which provides the effective value for each configuration option.</dd>
</dl><h3><b>barman</b> <b>export-backup</b></h3> <h3>Synopsis</h3> 
<pre>export-backup
    [ { -h | --help } ]
    [ --compression { gzip | bzip2 | xz } ]
    [ --compression-level COMPRESSION_LEVEL ]
    SERVER_NAME BACKUP_ID OUTPUT_DIRECTORY
</pre>
<h3>Description</h3>
<p>Export the specified backup as a single tarball, suitable for hand-off to an external archival system. The tarball is self-contained: it bundles the backup data files, any tablespaces, the WAL segments required to bring the backup to a consistent state, and the Barman metadata needed to re-register the backup with barman import-backup later.</p>
<p>The generated file is named using the pattern <b>backup-export-SERVER_NAME-BACKUP_ID-TIMESTAMP-CHECKSUM.tar[.gz|.bz2|.xz]</b>. The filename is part of the integrity contract — do not rename the tarball, or barman import-backup will refuse it.</p>
<p>Only full backups in <b>DONE</b> state on a server using local storage can be exported. See Backup export and import for the full feature description.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node.</dd> 
<dt><b><b>BACKUP_ID</b></b></dt> 
<dd>Id of the backup in barman catalog.</dd> 
<dt><b><b>OUTPUT_DIRECTORY</b></b></dt> 
<dd>Existing directory where the exported tarball will be written. Must be writable and executable by the user running Barman.</dd> 
<dt><b><b>--compression {gzip | bzip2 | xz}</b></b></dt> 
<dd>Compress the outer tarball using the given algorithm. By default the tarball is not compressed. Compression applies only to the outer tarball; data files and WAL segments stored inside are not recompressed, and any pre-existing WAL compression is preserved through the associated <b>xlog.db</b> metadata.</dd> 
<dt><b><b>--compression-level COMPRESSION_LEVEL</b></b></dt> 
<dd>Compression level to pass to the chosen algorithm. Valid levels are <b>1</b>-<b>9</b> for <b>gzip</b> and <b>bzip2</b>, and <b>0</b>-<b>9</b> for <b>xz</b>. Defaults to the algorithm's own default level. Requires <b>--compression</b> to be set. <p><b>Note:</b></p> </dd>
</dl> <p>Passing an explicit <b>--compression-level</b> requires Python 3.12 or newer for <b>gzip</b>/<b>bzip2</b> and Python 3.14 or newer for <b>xz</b>. On older interpreters the option is accepted, a warning is emitted, and the algorithm's default level is used instead.</p><h3><b>barman</b> <b>generate-manifest</b></h3> <h3>Synopsis</h3> 
<pre>generate-manifest
    [ { -h | --help } ]
    SERVER_NAME BACKUP_ID
</pre>
<h3>Description</h3>
<p>Generates a <b>backup_manifest</b> file for a backup. You can use a shortcut instead of <b>BACKUP_ID</b>.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>BACKUP_ID</b></b></dt> 
<dd>Id of the backup in barman catalog.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h3>Shortcuts</h3>
<p>Use shortcuts instead of <b>BACKUP_ID</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>first/oldest</b></td> <td>Oldest available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last/latest</b></td> <td>Most recent available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last-full/latest-full</b></td> <td>Most recent full backup taken with methods <b>rsync</b> or <b>postgres</b>.</td> </tr> <tr> <td style="border-right-style: solid;"><b>last-failed</b></td> <td>Most recent backup that failed, in chronological order.</td> </tr>
</table> <h3><b>barman</b> <b>get-wal</b></h3> <h3>Synopsis</h3> 
<pre>get-wal
    [ { --bzip | -j } ]
    [ { --gzip | -z | -x } ]
    [ { -h | --help } ]
    [ --keep-compression ]
    [ { --output-directory | -o } OUTPUT_DIRECTORY ]
    [ { --peek | -p } VALUE ]
    [ { -P | --partial } ]
    [ { -t | --test } ]
    SERVER_NAME WAL_NAME
</pre>
<h3>Description</h3>
<p>Retrieve a WAL file from the xlog archive of a specified server. By default, if the requested WAL file is found, it is returned as uncompressed content to <b>STDOUT</b>.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>WAL_NAME</b></b></dt> 
<dd>Id of the backup in barman catalog.</dd> 
<dt><b><b>--bzip2</b> / <b>-j</b></b></dt> 
<dd>Output will be compressed using bzip2.</dd> 
<dt><b><b>--gzip</b> / <b>-z</b> / <b>-x</b></b></dt> 
<dd>Output will be compressed using gzip.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--keep-compression</b></b></dt> 
<dd>Do not decompress the file content. The output will be the original compressed file.</dd> 
<dt><b><b>--output-directory</b> / <b>-o</b></b></dt> 
<dd>Destination directory where barman will store the WAL file.</dd> 
<dt><b><b>--peek</b> / <b>-p</b></b></dt> 
<dd>Specify an integer value greater than or equal to 1 to retrieve WAL files from the specified WAL file up to the value specified by this parameter. When using this option, <b>get-wal</b> returns a list of zero to the specified WAL segment names, with one name per row.</dd> 
<dt><b><b>-P</b> / <b>--partial</b></b></dt> 
<dd>Additionally, collect partial WAL files (.partial).</dd> 
<dt><b><b>-t</b> / <b>--test</b></b></dt> 
<dd>Test both the connection and configuration of the specified Postgres server in Barman for WAL retrieval. When this option is used, the required <b>WAL_NAME</b> argument is disregarded.</dd>
</dl><p><b>Warning:</b></p> <p><b>-z</b> / <b>--gzip</b> and <b>-j</b> / <b>--bzip2</b> options are deprecated and will be removed in the future. For WAL compression, please make sure to enable it directly on the Barman server via the <b>compression</b> configuration option.</p><h3><b>barman</b> <b>import-backup</b></h3> <h3>Synopsis</h3> 
<pre>import-backup
    [ { -h | --help } ]
    SERVER_NAME INPUT_TARBALL
</pre>
<h3>Description</h3>
<p>Register a previously exported backup tarball back into the Barman catalog of <b>SERVER_NAME</b>. The tarball is expected to be the output of barman export-backup (or a file restored to disk verbatim by an external archival system from such an export). After a successful import, the backup is fully usable: it appears in barman list-backups, its metadata is available via barman show-backup, and it can be restored with barman restore.</p>
<p>Imported backups are automatically protected from retention by applying the <b>KEEP:STANDALONE</b> annotation (see barman keep). If you want the imported backup to participate in retention again, remove the annotation explicitly.</p>
<p>Import is performed atomically: the tarball is extracted into a staging directory under <b>basebackups_directory</b>, verified end-to-end, and only then moved into place. If any step fails, the staging area is cleaned up and the catalog and WAL archive are left untouched. See this section Backup export and import for the full feature description.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node.</dd> 
<dt><b><b>INPUT_TARBALL</b></b></dt> 
<dd>Path to the export tarball to import.</dd>
</dl><h3><b>barman</b> <b>keep</b></h3> <h3>Synopsis</h3> 
<pre>keep
    [ { -h | --help } ]
    { { -r | --release } | { -s | --status } | --target { full | standalone } }
    SERVER_NAME BACKUP_ID
</pre>
<h3>Description</h3>
<p>Mark the specified backup with a <b>target</b> as an archival backup to be retained indefinitely, overriding any active retention policies. You can also check the keep <b>status</b> of a backup and <b>release</b> the keep mark from a backup. You can use a shortcut instead of <b>BACKUP_ID</b>.</p>
<p><b>Note:</b></p> <p>Incremental backups are not eligible for the <b>keep</b> command. This restriction exists because incremental backups rely on their parent backups and cannot be used on their own for recovery. Keeping an incremental without its base would serve no purpose, as it is unusable independently.</p><p>If you attempt to apply keep to an incremental backup, Barman will return an error indicating that incremental backups cannot be kept.</p>
<p><b>Only the full base backup —the one that starts the backup chain— can be marked with</b> <b>keep.</b></p>
<h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>BACKUP_ID</b></b></dt> 
<dd>Id of the backup in barman catalog.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>-r</b> / <b>--release</b></b></dt> 
<dd>Release the keep mark from this backup. This will remove its archival status and make it available for deletion, either directly or by retention policy.</dd> 
<dt><b><b>-s</b> / <b>--status</b></b></dt> 
<dd>Report the archival status of the backup. The status will be either <b>full</b> or <b>standalone</b> for archival backups, or <b>nokeep</b> for backups that have not been designated as archival.</dd> 
<dt><b><b>--target</b></b></dt> 
<dd>Define the recovery target for the archival backup. The possible values are:</dd>
</dl> <ul> <li><b>full</b>: The backup can be used to recover to the most recent point in time. To support this, Barman will keep all necessary WALs to maintain the backup's consistency as well as any subsequent WALs.</li> <li><b>standalone</b>: The backup can only be used to restore the server to its state at the time of the backup. Barman will retain only the WALs required to ensure the backup's consistency.</li>
</ul>
<h3>Shortcuts</h3>
<p>Use shortcuts instead of <b>BACKUP_ID</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>first/oldest</b></td> <td>Oldest available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last/latest</b></td> <td>Most recent available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last-full/latest-full</b></td> <td>Most recent full backup taken with methods <b>rsync</b> or <b>postgres</b>.</td> </tr> <tr> <td style="border-right-style: solid;"><b>last-failed</b></td> <td>Most recent backup that failed, in chronological order.</td> </tr>
</table> <h3><b>barman</b> <b>list-backups</b></h3> <h3>Synopsis</h3> 
<pre>list-backups
    [ { -h | --help } ]
    [ --minimal ]
    SERVER_NAME
</pre>
<h3>Description</h3>
<p>Display the available backups for a server. This command is useful for retrieving both the backup ID and the backup type. You can find details about this command in Catalog usage.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--minimal</b></b></dt> 
<dd>Machine readable output.</dd>
</dl><h3>Shortcuts</h3>
<p>Use shortcuts instead of <b>SERVER_NAME</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>all</b></td> <td>All available servers</td> </tr>
</table> <h3><b>barman</b> <b>list-files</b></h3> <h3>Synopsis</h3> 
<pre>list-files
    [ { -h | --help } ]
    [ --target { data | full | standalone | wal } ]
    [ --list-empty-directories ]
    SERVER_NAME BACKUP_ID
</pre>
<h3>Description</h3>
<p>List all files in a specific backup. You can use a shortcut instead of <b>BACKUP_ID</b>.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>BACKUP_ID</b></b></dt> 
<dd>Id of the backup in barman catalog.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--target</b></b></dt> 
<dd>Define specific files to be listed. The possible values are:</dd>
</dl> <ul> <li><b>standalone</b> (default): List the base backup files, including required WAL files.</li> <li><b>data</b>: List just the data files.</li> <li><b>wal</b>: List all the WAL files between the start of the base backup and the end of the log or the start of the following base backup (depending on whether the specified base backup is the most recent one available).</li> <li><b>full</b>: same as <b>data</b> + <b>wal</b>.</li>
</ul>
<dl> 
<dt><b><b>--list-empty-directories</b></b></dt> 
<dd>Add empty directories to the listing.</dd>
</dl><h3>Shortcuts</h3>
<p>Use shortcuts instead of <b>BACKUP_ID</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>first/oldest</b></td> <td>Oldest available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last/latest</b></td> <td>Most recent available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last-full/latest-full</b></td> <td>Most recent full backup taken with methods <b>rsync</b> or <b>postgres</b>.</td> </tr> <tr> <td style="border-right-style: solid;"><b>last-failed</b></td> <td>Most recent backup that failed, in chronological order.</td> </tr>
</table> <h3><b>barman</b> <b>list-processes</b></h3> <h3>Synopsis</h3> 
<pre>list-processes
    [ { -h | --help } ]
    SERVER_NAME
</pre>
<h3>Description</h3>
<p>The <b>list-processes</b> sub-command outputs all active subprocesses for a Postgres server. It displays the process identifier (PID) and the corresponding barman task for each active subprocess.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the Postgres server for which to list active subprocesses.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Displays a help message and exits.</dd>
</dl><h3><b>barman</b> <b>list-servers</b></h3> <h3>Synopsis</h3> 
<pre>list-servers
    [ { -h | --help } ]
    [ --minimal ]
</pre>
<h3>Description</h3>
<p>Display all configured servers along with their descriptions.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--minimal</b></b></dt> 
<dd>Machine readable output.</dd>
</dl><h3><b>barman</b> <b>lock-directory-cleanup</b></h3> <h3>Synopsis</h3> 
<pre>lock-directory-cleanup
    [ { -h | --help } ]
</pre>
<h3>Description</h3>
<p>Automatically removes unused lock files from the <b>barman_lock_directory</b>.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h3><b>barman</b> <b>put-wal</b></h3> <h3>Synopsis</h3> 
<pre>put-wal
    [ { -h | --help } ]
    [ { -t | --test } ]
    SERVER_NAME
</pre>
<h3>Description</h3>
<p>Receive a WAL file from a remote server and securely save it into the server incoming directory. The WAL file should be provided via <b>STDIN</b>, encapsulated in a tar stream along with a <b>SHA256SUMS</b> or <b>MD5SUMS</b> file for validation (<b>sha256</b> is the default hash algorithm, but the user can choose <b>md5</b> when setting the <b>archive-command</b> via <b>barman-wal-archive</b>). This command is intended to be executed via SSH from a remote <b>barman-wal-archive</b> utility (included in the barman-cli package). Avoid using this command directly unless you fully manage the content of the files.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>-t</b> / <b>--test</b></b></dt> 
<dd>Test both the connection and configuration of the specified Postgres server in Barman for WAL retrieval.</dd>
</dl><h3><b>barman</b> <b>rebuild-xlogdb</b></h3> <h3>Synopsis</h3> 
<pre>rebuild-xlogdb
    [ { -h | --help } ]
    SERVER_NAME [ SERVER_NAME ... ]
</pre>
<h3>Description</h3>
<p>Rebuild the WAL file metadata for a server (or for all servers using the <b>all</b> shortcut) based on the disk content. The WAL archive metadata is stored in the <b>xlog.db</b> file, with each Barman server maintaining its own copy.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h3>Shortcuts</h3>
<p>Use shortcuts instead of <b>SERVER_NAME</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>all</b></td> <td>All available servers</td> </tr>
</table> <h3><b>barman</b> <b>recover</b></h3>
<p><b>Note:</b></p> <p>This command is deprecated. Use the barman restore command instead.</p><h3><b>barman</b> <b>receive-wal</b></h3> <h3>Synopsis</h3> 
<pre>receive-wal
    [ --create-slot ]
    [ --if-not-exists ]
    [ --drop-slot ]
    [ { -h | --help } ]
    [ --reset ]
    [ --stop ]
    SERVER_NAME
</pre>
<h3>Description</h3>
<p>Initiate the streaming of transaction logs for a server. This process uses <b>pg_receivewal</b> or <b>pg_receivexlog</b> to receive WAL files from Postgres servers via the streaming protocol.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node.</dd> 
<dt><b><b>--create-slot</b></b></dt> 
<dd>Create the physical replication slot configured with the <b>slot_name</b> configuration parameter.</dd> 
<dt><b><b>--if-not-exists</b></b></dt> 
<dd>Do not error out when <b>--create-slot</b> is specified and a slot with the specified name already exists.</dd> 
<dt><b><b>--drop-slot</b></b></dt> 
<dd>Drop the physical replication slot configured with the <b>slot_name</b> configuration parameter.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--reset</b></b></dt> 
<dd>Reset the status of <b>receive-wal</b>, restarting the streaming from the current WAL file of the server.</dd> 
<dt><b><b>--stop</b></b></dt> 
<dd>Stop the process for the server.</dd>
</dl><p><b>Warning:</b></p> <p>The <b>--stop</b> option for the <b>barman receive-wal</b> command will be obsoleted in a future release. Users should favor using the terminate-process command instead, which is the new way of handling this feature.</p><h3><b>barman</b> <b>restore</b></h3> <h3>Synopsis</h3> 
<pre>restore
    [ --aws-region AWS_REGION } ]
    [ --azure-resource-group AZURE_RESOURCE_GRP ]
    [ --bwlimit KBPS ]
    [ --exclusive ]
    [ --gcp-zone GCP_ZONE ]
    [ { --get-wal | --no-get-wal } ]
    [ { -h | --help } ]
    [ { -j | --jobs } PARALLEL_WORKERS ]
    [ --jobs-start-batch-period SECONDS ]
    [ --jobs-start-batch-size NUMBER ]
    [ --local-staging-path PATH ]
    [ { --network-compression | --no-network-compression } ]
    [ --no-retry ]
    [ --partial-wal ]
    [ --recovery-conf-filename FILENAME ]
    [ --recovery-staging-path PATH ]
    [ --staging-path STAGING_PATH ]
    [ --staging-location STAGING_LOCATION ]
    [ --combine-mode COMBINE_MODE ]
    [ --remote-ssh-command STRING ]
    [ --restore-command COMMAND ]
    [ --retry-sleep SECONDS ]
    [ --retry-times NUMBER ]
    [ --snapshot-recovery-instance INSTANCE_NAME ]
    [ --snapshot-recovery-zone GCP_ZONE ]
    [ --standby-mode ]
    [ --tablespace NAME:LOCATION [ --tablespace NAME:LOCATION ... ] ]
    [ --target-action { pause | shutdown | promote } ]
    [ --target-immediate ]
    [ --target-lsn LSN ]
    [ --target-name RESTORE_POINT_NAME ]
    [ --target-time TIMESTAMP ]
    [ --target-tli TLI ]
    [ --target-xid XID ]
    [ --staging-wal-directory ]
    SERVER_NAME BACKUP_ID DESTINATION_DIR
</pre>
<h3>Description</h3>
<p>Execute a PostreSQL server restore operation. Barman will restore the backup from a server in the destination directory. The restoration can be performed locally (on the barman node itself) or remotely (on another machine accessible via SSH). The location is determined by whether or not the <b>--remote-ssh-command</b> option is used. More information on this command can be found in the Recovery section. You can use a shortcut instead of <b>BACKUP_ID</b>.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>BACKUP_ID</b></b></dt> 
<dd>Id of the backup in the barman catalog. Use <b>auto</b> to have Barman automatically find the most suitable backup for the restore operation.</dd> 
<dt><b><b>DESTINATION_DIR</b></b></dt> 
<dd>Destination directory to restore the backup.</dd> 
<dt><b><b>--aws-region</b></b></dt> 
<dd>Specify the AWS region where the instance and disks for snapshot recovery are located. This option allows you to override the <b>aws_region</b> value in the Barman configuration.</dd> 
<dt><b><b>--azure-resource-group</b></b></dt> 
<dd>Specify the Azure resource group containing the instance and disks for snapshot recovery. This option allows you to override the <b>azure_resource_group</b> value in the Barman configuration.</dd> 
<dt><b><b>--bwlimit</b></b></dt> 
<dd>Specify the maximum transfer rate in kilobytes per second. A value of <b>0</b> indicates no limit. This setting overrides the <b>bandwidth_limit</b> configuration option.</dd> 
<dt><b><b>--delta-restore</b> / <b>--no-delta-restore</b></b></dt> 
<dd>Enable/disable usage of <b>delta-restore</b> for a delta recovery. Default is based on <b>recovery_options</b> setting.</dd> 
<dt><b><b>--exclusive</b></b></dt> 
<dd>Set target (time, XID or LSN) to be non inclusive.</dd> 
<dt><b><b>--gcp-zone</b></b></dt> 
<dd>Specify the GCP zone where the instance and disks for snapshot recovery are located. This option allows you to override the <b>gcp_zone</b> value in the Barman configuration.</dd> 
<dt><b><b>--get-wal</b> / <b>--no-get-wal</b></b></dt> 
<dd>Enable/disable usage of <b>get-wal</b> for WAL fetching during recovery. Default is based on <b>recovery_options</b> setting. <p><b>Note:</b></p> </dd>
</dl> <p>When <b>wals_directory</b> is configured to use cloud storage (e.g. S3, Azure, GCS), restores always require <b>get-wal</b> for WAL fetching. If you specify <b>--no-get-wal</b> or omit <b>get-wal</b> from <b>recovery_options</b>, Barman will automatically enable <b>get-wal</b> for the restore operation and issue a warning.</p><dl> 
<dt><b><b>--partial-wal</b></b></dt> 
<dd>Copy <b>.partial</b> WAL files to the recovery destination with the <b>.partial</b> suffix stripped. Barman considers two sources: <b>.partial</b> files in the <b>streaming_wals_directory</b> (written by <b>pg_receivewal</b>) and <b>.partial</b> files in the main WAL archive (archived during standby promotion, possibly compressed or encrypted). Only applicable when using <b>--no-get-wal</b>. When <b>--get-wal</b> is used, <b>.partial</b> files are already handled transparently and this option has no effect. The flag also has no effect when <b>--target-immediate</b> is used, since recovery stops at the first consistent state before any partial WAL would be needed. See Partial WAL files during recovery for details.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>-j</b> / <b>--jobs</b></b></dt> 
<dd>Specify the number of parallel workers to use for copying files during the backup. This setting overrides the <b>parallel_jobs</b> parameter if it is specified in the configuration file.</dd> 
<dt><b><b>--jobs-start-batch-period</b></b></dt> 
<dd>Specify the time period, in seconds, for starting a single batch of jobs. This value overrides the <b>parallel_jobs_start_batch_period</b> parameter if it is set in the configuration file. The default is <b>1</b> second.</dd> 
<dt><b><b>--jobs-start-batch-size</b></b></dt> 
<dd>Specify the maximum number of parallel workers to initiate in a single batch. This value overrides the <b>parallel_jobs_start_batch_size</b> parameter if it is defined in the configuration file. The default is <b>10</b> workers.</dd> 
<dt><b><b>--local-staging-path</b></b></dt> 
<dd>Specify path on the Barman host where the chain of backups will be combined before being copied to the destination directory. The contents created within the staging path will be removed upon completion of the restore process. This option is necessary for restoring from block-level incremental backups and has no effect otherwise. <p>Deprecated since version 3.15: <b>--local-staging-path</b> is deprecated and will be removed in a future release. Use <b>--staging-path</b> and <b>--staging-location</b> instead.</p>  </dd> 
<dt><b><b>--network-compression</b> / <b>--no-network-compression</b></b></dt> 
<dd>Enable/disable network compression during remote restore. Default is based on <b>network_compression</b> configuration setting.</dd> 
<dt><b><b>--no-retry</b></b></dt> 
<dd>There will be no retry in case of an error. It is the same as setting <b>--retry-times 0</b>.</dd> 
<dt><b><b>--recovery-conf-filename</b></b></dt> 
<dd>Specify the name of the file where Barman should write recovery options when recovering backups for Postgres versions 12 and later. By default, this is set to <b>postgresql.auto.conf</b>. However, if <b>--recovery-conf-filename</b> is specified, recovery options will be written to the specified value instead. While the default value is suitable for most Postgres installations, this option allows you to specify an alternative location if Postgres is managed by tools that alter the configuration mechanism (for example, if <b>postgresql.auto.conf</b> is symlinked to <b>/dev/null</b>).</dd> 
<dt><b><b>--recovery-staging-path</b></b></dt> 
<dd>Specify a path on the recovery host where files for a compressed backup will be staged before being decompressed to the destination directory. Backups will be staged in their own directory within the staging path, following the naming convention: <b>barman-staging-SERVER_NAME-BACKUP_ID</b>. This staging directory will be removed after the restore process is complete. This option is mandatory for restoring from compressed backups and has no effect otherwise. <p>Deprecated since version 3.15: <b>--recovery-staging-path</b> is deprecated and will be removed in a future release. Use <b>--staging-path</b> and <b>--staging-location</b> instead.</p>  </dd> 
<dt><b><b>--staging-path</b></b></dt> 
<dd>A path where intermediate files are staged during restore. When restoring a compressed backup, it serves as a temporary location for decompression before copying to the final destination. When restoring an incremental backup, it is where backups are combined before copying to the final destination. This location must have enough space to store the decompressed/combined backup.</dd> 
<dt><b><b>--staging-location</b></b></dt> 
<dd>Specifies whether <b>--staging-path</b> is a local or remote path. Valid values are <b>local</b> and <b>remote</b>.</dd> 
<dt><b><b>--combine-mode</b></b></dt> 
<dd>Specifies a copy mode for <b>pg_combinebackup</b> when combining incremental backups during a restore. <p>Options include:</p> </dd>
</dl> <ul> <li><b>copy</b> (default): Use standard file copying when combining incremental backups.</li> <li><b>link</b>: Use hard links when combining incremental backups. Reconstruction of the synthetic backup might be faster (no file copying) and use less disk space.</li> <li><b>clone</b>: Use efficient file cloning (also known as “reflinks” on some systems) instead of copying files to the new data directory, which can result in near-instantaneous copying of the data files.</li> <li><b>copy-file-range</b>: Use the <b>copy_file_range</b> system call for efficient copying. On some file systems this gives results similar to <b>clone</b>, sharing physical disk blocks, while on others it may still copy blocks, but do so via an optimized path.</li>
</ul>
<p>Refer to the pg_combinebackup documentation &lt;https://www.postgresql.org/docs/current/app-pgcombinebackup.html&gt; for more details and restrictions of each mode.</p>
<dl> 
<dt><b><b>--remote-ssh-command</b></b></dt> 
<dd>This option enables remote restore by specifying the secure shell command to execute on a remote host. It functions similarly to the <b>ssh_command</b> server option in the configuration file for remote restore, that is, <b>'ssh USER@SERVER'</b>.</dd> 
<dt><b><b>--restore-command</b></b></dt> 
<dd>Specify a custom restore command to override Barman's default restore_command in the PostgreSQL recovery configuration. While the default restore_command built by Barman is suitable for most cases, this option allows you to specify an alternative command if your setup requires it. Can be used only when running a restore with <b>get-wal</b> mode.</dd> 
<dt><b><b>--retry-sleep</b></b></dt> 
<dd>Specify the number of seconds to wait after a failed copy before retrying. This setting applies to both backup and restore operations and overrides the <b>basebackup_retry_sleep</b> parameter if it is defined in the configuration file.</dd> 
<dt><b><b>--retry-times</b></b></dt> 
<dd>Specify the number of times to retry the base backup copy in case of an error. This applies to both backup and restore operations and overrides the <b>basebackup_retry_times</b> parameter if it is set in the configuration file.</dd> 
<dt><b><b>--snapshot-recovery-instance</b></b></dt> 
<dd>Specify the name of the instance where the disks recovered from the snapshots are attached. This option is necessary when recovering backups created with <b>backup_method=snapshot</b>.</dd> 
<dt><b><b>--snapshot-recovery-zone</b> (deprecated)</b></dt> 
<dd>Zone containing the instance and disks for the snapshot recovery (deprecated: replaced by <b>--gcp-zone</b>)</dd> 
<dt><b><b>--standby-mode</b></b></dt> 
<dd>Whether to start the Postgres server as a standby.</dd> 
<dt><b><b>--tablespace</b></b></dt> 
<dd>Specify tablespace relocation rule. <b>NAME</b> is the tablespace name and <b>LOCATION</b> is the recovery host destination path to restore the tablespace.</dd> 
<dt><b><b>--target-action</b></b></dt> 
<dd>Trigger the specified action when the recovery target is reached. This option requires defining a target along with one of these actions. The possible values are:</dd>
</dl> <ul> <li><b>pause</b>: Once recovery target is reached, the server is started in pause state, allowing users to inspect the instance</li> <li><b>promote</b>: Once recovery target is reached, the server will exit the recovery operation and is promoted as a master.</li> <li><b>shutdown</b>: Once recovery target is reached, the server is shut down.</li>
</ul>
<dl> 
<dt><b><b>--target-immediate</b></b></dt> 
<dd>Recovery is completed when a consistent state is reached (end of the base backup).</dd> 
<dt><b><b>--target-lsn</b></b></dt> 
<dd>Recover to the specified LSN (Log Sequence Number). Requires Postgres 10 or above.</dd> 
<dt><b><b>--target-name</b></b></dt> 
<dd>Recover to the specified name of a restore point previously created with the <b>pg_create_restore_point(name)</b>.</dd> 
<dt><b><b>--target-time</b></b></dt> 
<dd>Recover to the specified time. Use the format <b>YYYY-MM-DD HH:MM:SS.mmm</b>.</dd> 
<dt><b><b>--target-tli</b></b></dt> 
<dd>Recover the specified timeline. You can use the special values <b>current</b> and <b>latest</b> in addition to a numeric timeline ID. For Postgres versions 12 and above, the default is to recover to the latest timeline in the WAL archive. For Postgres versions below 12, the default is to recover to the timeline that was current at the time the backup was taken.</dd> 
<dt><b><b>--target-xid</b></b></dt> 
<dd>Recover to the specified transaction ID.</dd>
</dl><dl> 
<dt><b><b>--staging-wal-directory</b></b></dt> 
<dd>A staging directory on the destination host for WAL files when performing PITR. If unspecified, it uses a <b>barman_wal</b> directory inside the destination directory.</dd>
</dl><h3>Shortcuts</h3>
<p>Use shortcuts instead of <b>BACKUP_ID</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>first/oldest</b></td> <td>Oldest available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last/latest</b></td> <td>Most recent available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last-full/latest-full</b></td> <td>Most recent full backup taken with methods <b>rsync</b> or <b>postgres</b>.</td> </tr> <tr> <td style="border-right-style: solid;"><b>last-failed</b></td> <td>Most recent backup that failed, in chronological order.</td> </tr>
</table> <h3><b>barman</b> <b>replication-status</b></h3> <h3>Synopsis</h3> 
<pre>replication-status
    [ { -h | --help } ]
    [ --minimal ]
    [ --source { backup-host | wal-host } ]
    [ --target { hot-standby | wal-streamer | all } ]
    SERVER_NAME [ SERVER_NAME ... ]
</pre>
<h3>Description</h3>
<p>Display real-time information and status of any streaming clients connected to the specified server. Specify <b>all</b> shortcut to display information for all configured servers.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--minimal</b></b></dt> 
<dd>Machine readable output.</dd> 
<dt><b><b>--source</b></b></dt> 
<dd>The possible values are:</dd>
</dl> <ul> <li><b>backup-host</b> (default): List clients using the backup connection information for a server.</li> <li><b>wal-host</b>: List clients using the WAL streaming connection information for a server.</li>
</ul>
<dl> 
<dt><b><b>--target</b></b></dt> 
<dd>The possible values are:</dd>
</dl> <ul> <li><b>hot-standby</b>: List only hot standby servers.</li> <li><b>wal-streamer</b>: List only WAL streaming clients, such as <b>pg_receivewal</b>.</li> <li><b>all</b> (default): List all streaming clients.</li>
</ul>
<h3>Shortcuts</h3>
<p>Use shortcuts instead of <b>SERVER_NAME</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>all</b></td> <td>All available servers</td> </tr>
</table> <h3><b>barman</b> <b>show-backup</b></h3> <h3>Synopsis</h3> 
<pre>show-backup
    [ { -h | --help } ]
    SERVER_NAME BACKUP_ID
</pre>
<h3>Description</h3>
<p>Display detailed information about a specific backup. You can find details about this command in Catalog usage. You can use a shortcut instead of <b>BACKUP_ID</b>.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>BACKUP_ID</b></b></dt> 
<dd>Id of the backup in barman catalog.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h3>Shortcuts</h3>
<p>Use shortcuts instead of <b>BACKUP_ID</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>first/oldest</b></td> <td>Oldest available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last/latest</b></td> <td>Most recent available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last-full/latest-full</b></td> <td>Most recent full backup taken with methods <b>rsync</b> or <b>postgres</b>.</td> </tr> <tr> <td style="border-right-style: solid;"><b>last-failed</b></td> <td>Most recent backup that failed, in chronological order.</td> </tr>
</table> <h3><b>barman</b> <b>show-servers</b></h3> <h3>Synopsis</h3> 
<pre>show-servers
    [ { -h | --help } ]
    SERVER_NAME [ SERVER_NAME ... ]
</pre>
<h3>Description</h3>
<p>Display detailed information about a server, including <b>conninfo</b>, <b>backup_directory</b>, <b>wals_directory</b>, <b>archive_command</b>, and many more. To view information about all configured servers, specify the <b>all</b> shortcut instead of the server name.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h3>Shortcuts</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>all</b></td> <td>All available servers</td> </tr>
</table> <h3><b>barman</b> <b>status</b></h3> <h3>Synopsis</h3> 
<pre>status
    [ { -h | --help } ]
    SERVER_NAME [ SERVER_NAME ... ]
</pre>
<h3>Description</h3>
<p>Display information about a server's status, including details such as the state, Postgres version, WAL information, available backups and more.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h3>Shortcuts</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>all</b></td> <td>All available servers</td> </tr>
</table> <h3><b>barman</b> <b>switch-wal</b></h3> <h3>Synopsis</h3> 
<pre>switch-wal
    [ --archive ]
    [ --archive-timeout ]
    [ --force ]
    [ { -h | --help } ]
    SERVER_NAME [ SERVER_NAME ... ]
</pre>
<h3>Description</h3>
<p>Execute <b>pg_switch_wal()</b> on the target server (Postgres versions 10 and later) or <b>pg_switch_xlog()</b> (for Postgres versions 8.3 to 9.6).</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>--archive</b></b></dt> 
<dd>Waits for one WAL file to be archived. If no WAL file is archived within a specified time (default: <b>30</b> seconds), Barman will terminate with a failure exit code. This option is also available on standby servers.</dd> 
<dt><b><b>--archive-timeout</b></b></dt> 
<dd>Specify the amount of time in seconds (default: <b>30</b> seconds) that the archiver will wait for a new WAL file to be archived before timing out. This option is also available on standby servers.</dd> 
<dt><b><b>--force</b></b></dt> 
<dd>Forces the switch by executing a CHECKPOINT before <b>pg_switch_wal()</b>. <p><b>Note:</b></p> </dd>
</dl> <p>Running a CHECKPOINT may increase I/O load on the Postgres server, so use this option cautiously.</p><dl> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h3><b>barman</b> <b>switch-xlog</b></h3> <h3>Description</h3>
<p>Alias for the <b>switch-wal</b> command.</p> <h3><b>barman</b> <b>sync-backup</b></h3> <h3>Synopsis</h3> 
<pre>sync-backup
    [ { -h | --help } ]
    SERVER_NAME BACKUP_ID
</pre>
<h3>Description</h3>
<p>This command synchronizes a passive node with its primary by copying all files from a backup present on the server node. It is available only for passive nodes and uses the <b>primary_ssh_command</b> option to establish a secure connection with the primary node. You can use a shortcut instead of <b>BACKUP_ID</b>.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>BACKUP_ID</b></b></dt> 
<dd>Id of the backup in barman catalog.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h3>Shortcuts</h3>
<p>For some commands, instead of using the timestamp backup ID, you can use the following shortcuts or aliases to identify a backup for a given server:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>first/oldest</b></td> <td>Oldest available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last/latest</b></td> <td>Most recent available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last-full/latest-full</b></td> <td>Most recent full backup taken with methods <b>rsync</b> or <b>postgres</b>.</td> </tr> <tr> <td style="border-right-style: solid;"><b>last-failed</b></td> <td>Most recent backup that failed, in chronological order.</td> </tr>
</table> <h3><b>barman</b> <b>sync-info</b></h3> <h3>Synopsis</h3> 
<pre>sync-info
    [ { -h | --help } ]
    [ --primary ]
    SERVER_NAME [ LAST_WAL [ LAST_POS ] ]
</pre>
<h3>Description</h3>
<p>Gather information about the current status of a Barman server for synchronization purposes.</p>
<p>This command returns a JSON output for a server that includes: all successfully completed backups, all archived WAL files, the configuration, the last WAL file read from <b>xlog.db</b>, and its position within the file.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>LAST_WAL</b></b></dt> 
<dd>Instructs sync-info to skip any WAL files that precede the specified file (for incremental synchronization).</dd> 
<dt><b><b>LAST_POS</b></b></dt> 
<dd>Hint for quickly positioning in the <b>xlog.db</b> file (for incremental synchronization).</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd> 
<dt><b><b>--primary</b></b></dt> 
<dd>Execute the sync-info on the primary node (if set).</dd>
</dl><h3><b>barman</b> <b>sync-wals</b></h3> <h3>Synopsis</h3> 
<pre>sync-wals
    [ { -h | --help } ]
    SERVER_NAME
</pre>
<h3>Description</h3>
<p>This command synchronizes a passive node with its primary by copying all archived WAL files from the server node. It is available only for passive nodes and utilizes the <b>primary_ssh_command</b> option to establish a secure connection with the primary node.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h3><b>barman</b> <b>terminate-process</b></h3> <h3>Synopsis</h3> 
<pre>terminate-process SERVER_NAME TASK_NAME
</pre>
<h3>Description</h3>
<p>The <b>barman terminate-process</b> command terminates an active Barman subprocess on a specified server. The target process is identified by its task name (for example, <b>backup</b> or <b>receive-wal</b>). Note that only processes that are running on the server level can be terminated, so global processes like <b>cron</b> or <b>config-update</b> can not be terminated by this command.</p>
<p>You can also use the output of <b>barman list-processes</b> to display all active processes for a given server and determine which tasks can be terminated. More details about this command can be found in barman list-processes.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>The name of the server where the subprocess is running.</dd> 
<dt><b><b>TASK_NAME</b></b></dt> 
<dd>The task name that identifies the subprocess to be terminated.</dd>
</dl><h3><b>barman</b> <b>verify-backup</b></h3> <h3>Synopsis</h3> 
<pre>verify-backup
    [ { -h | --help } ]
    SERVER_NAME BACKUP_ID
</pre>
<h3>Description</h3>
<p>Runs <b>pg_verifybackup</b> on a backup manifest file (available since Postgres version 13). For rsync backups, it can be used after creating a manifest file using the <b>generate-manifest</b> command. Requires <b>pg_verifybackup</b> to be installed on the backup server. You can use a shortcut instead of <b>BACKUP_ID</b>.</p> <h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>Name of the server in barman node</dd> 
<dt><b><b>BACKUP_ID</b></b></dt> 
<dd>Id of the backup in barman catalog.</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Show a help message and exit. Provides information about command usage.</dd>
</dl><h3>Shortcuts</h3>
<p>For some commands, instead of using the timestamp backup ID, you can use the following shortcuts or aliases to identify a backup for a given server:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>first/oldest</b></td> <td>Oldest available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last/latest</b></td> <td>Most recent available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last-full/latest-full</b></td> <td>Most recent full backup taken with methods <b>rsync</b> or <b>postgres</b>.</td> </tr> <tr> <td style="border-right-style: solid;"><b>last-failed</b></td> <td>Most recent backup that failed, in chronological order.</td> </tr>
</table> <h3><b>barman</b> <b>verify</b></h3> <h3>Description</h3>
<p>Alias for <b>verify-backup</b> command.</p> <h2>BARMAN-CLI COMMANDS</h2>
<p>The <b>barman-cli</b> package includes a collection of recommended client utilities that should be installed alongside the Postgres server. Here are the command references for both utilities.</p> <h3><b>barman-wal-archive</b></h3> <h3>Synopsis</h3> 
<pre>barman-wal-archive
    [ { -h | --help } ]
    [ { -V | --version } ]
    [ { -U | --user } USER ]
    [ --port PORT ]
    [ { { -z | --gzip } | { -j | --bzip2 } | --xz | --snappy | --zstd | --lz4 } ]
    [ --compression-level COMPRESSION_LEVEL ]
    [ { -c | --config } CONFIG ]
    [ { -t | --test } ]
    [ --md5 ]
    BARMAN_HOST SERVER_NAME WAL_PATH
</pre>
<h3>Description</h3>
<p>This script can be utilized in the <b>archive_command</b> of a Postgres server to transfer WAL files to a Barman host using the <b>put-wal</b> command (introduced in Barman 2.6). It establishes an SSH connection to the Barman host, enabling seamless integration of Barman within Postgres clusters for improved business continuity.</p>
<p><b>Exit Statuses</b> are:</p> <ul> <li><b>0</b> for <b>SUCCESS</b>.</li> <li><b>non-zero</b> for <b>FAILURE</b>.</li>
</ul><h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>The server name configured in Barman for the Postgres server from which the WAL file is retrieved.</dd> 
<dt><b><b>BARMAN_HOST</b></b></dt> 
<dd>The host of the Barman server.</dd> 
<dt><b><b>WAL_PATH</b></b></dt> 
<dd>The value of the '%p' keyword (according to <b>archive_command</b>).</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b><b>-V</b> / <b>--version</b></b></dt> 
<dd>Display the program's version number and exit.</dd> 
<dt><b><b>-U</b> / <b>--user</b></b></dt> 
<dd>Specify the user for the SSH connection to the Barman server (defaults to <b>barman</b>).</dd> 
<dt><b><b>--port</b></b></dt> 
<dd>Define the port used for the SSH connection to the Barman server.</dd> 
<dt><b><b>-z</b> / <b>--gzip</b></b></dt> 
<dd>gzip-compress the WAL file before sending it to the Barman server.</dd> 
<dt><b><b>-j</b> / <b>--bzip2</b></b></dt> 
<dd>bzip2-compress the WAL file before sending it to the Barman server.</dd> 
<dt><b><b>--xz</b></b></dt> 
<dd>xz-compress the WAL file before sending it to the Barman server.</dd> 
<dt><b><b>--snappy</b></b></dt> 
<dd>snappy-compress the WAL file before sending it to the Barman server (requires the <b>python-snappy</b> Python library to be installed).</dd> 
<dt><b><b>--zstd</b></b></dt> 
<dd>zstd-compress the WAL file before sending it to the Barman server (requires the <b>zstandard</b> Python library to be installed).</dd> 
<dt><b><b>--lz4</b></b></dt> 
<dd>lz4-compress the WAL file before sending it to the Barman server (requires the <b>lz4</b> Python library to be installed).</dd> 
<dt><b><b>--compression-level</b></b></dt> 
<dd>A compression level to be used by the selected compression algorithm. Valid values are integers within the supported range of the chosen algorithm or one of the predefined labels: <b>low</b>, <b>medium</b>, and <b>high</b>. The range of each algorithm as well as what level each predefined label maps to can be found in compression_level.</dd> 
<dt><b><b>-c</b> / <b>--config</b></b></dt> 
<dd>Specify the configuration file on the Barman server.</dd> 
<dt><b><b>-t</b> / <b>--test</b></b></dt> 
<dd>Test the connection and configuration of the specified Postgres server in Barman to ensure it is ready to receive WAL files. This option ignores the mandatory argument <b>WAL_PATH</b>.</dd> 
<dt><b><b>--md5</b></b></dt> 
<dd>Use MD5 instead of SHA256 as the hash algorithm to calculate the checksum of the WAL file when transmitting it to the Barman server. This is used to maintain compatibility with older server versions, as older versions of Barman server used to support only MD5.</dd>
</dl><p><b>Note:</b></p> <p>When compression is enabled in <b>barman-wal-archive</b>, it takes precedence over the compression settings configured on the Barman server, if they differ.</p><p><b>Important:</b></p> <p>When compression is enabled in <b>barman-wal-archive</b>, it is performed on the client side, before the file is sent to Barman. Be mindful of the database server's load and the chosen compression algorithm and level, as higher compression can delay WAL shipping, causing WAL files to accumulate.</p><h3><b>barman-wal-restore</b></h3> <h3>Synopsis</h3> 
<pre>barman-wal-restore
    [ { -h | --help } ]
    [ { -V | --version } ]
    [ { -U | --user } USER ]
    [ --port PORT ]
    [ { -s | --sleep } SECONDS ]
    [ { -p | --parallel } JOBS ]
    [ --spool-dir SPOOL_DIR ]
    [ { -P | --partial } ]
    [ { { -z | --gzip } | { -j | --bzip2 } | --keep-compression } ]
    [ { -c | --config } CONFIG ]
    [ { -t | --test } ]
    BARMAN_HOST SERVER_NAME WAL_NAME WAL_DEST
</pre>
<h3>Description</h3>
<p>This script serves as a <b>restore_command</b> for Postgres servers, enabling the retrieval of WAL files through Barman's <b>get-wal</b> feature. It establishes an SSH connection to the Barman host and facilitates the integration of Barman within Postgres clusters, enhancing business continuity.</p>
<p><b>Exit Statuses</b> are:</p> <ul> <li><b>0</b> for <b>SUCCESS</b>.</li> <li><b>1</b> for remote get-wal command <b>FAILURE</b>, likely because the requested WAL could not be found.</li> <li><b>2</b> for ssh connection <b>FAILURE</b>.</li> <li>Any other <b>non-zero</b> for <b>FAILURE</b>.</li>
</ul><h3>Parameters</h3> <dl> 
<dt><b><b>SERVER_NAME</b></b></dt> 
<dd>The server name configured in Barman for the Postgres server from which the WAL file is retrieved.</dd> 
<dt><b><b>BARMAN_HOST</b></b></dt> 
<dd>The host of the Barman server.</dd> 
<dt><b><b>WAL_NAME</b></b></dt> 
<dd>The value of the '%f' keyword (according to <b>restore_command</b>).</dd> 
<dt><b><b>WAL_DEST</b></b></dt> 
<dd>The value of the '%p' keyword (according to <b>restore_command</b>).</dd> 
<dt><b><b>-h</b> / <b>--help</b></b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b><b>-V</b> / <b>--version</b></b></dt> 
<dd>Display the program's version number and exit.</dd> 
<dt><b><b>-U</b> / <b>--user</b></b></dt> 
<dd>Specify the user for the SSH connection to the Barman server (defaults to <b>barman</b>).</dd> 
<dt><b><b>--port</b></b></dt> 
<dd>Define the port used for the SSH connection to the Barman server.</dd> 
<dt><b><b>-s</b> / <b>--sleep</b></b></dt> 
<dd>Pause for <b>SECONDS</b> after a failed <b>get-wal</b> request (defaults to <b>0</b> - no wait).</dd> 
<dt><b><b>-p</b> / <b>--parallel</b></b></dt> 
<dd>Specifies the number of WAL files to fetch in parallel. Default is <b>0</b> (disabled). When set to a value greater than <b>1</b>, fetches the requested WAL file along with the next <b>N - 1</b> files simultaneously. The additional files are staged in a local spool directory (see <b>--spool-dir</b>) so that subsequent restore requests can be served immediately from local storage.</dd> 
<dt><b><b>--spool-dir</b></b></dt> 
<dd>Directory used for staging extra WALs fetched when using <b>--parallel</b>. Default is <b>/var/tmp/walrestore</b>.</dd> 
<dt><b><b>-P</b> / <b>--partial</b></b></dt> 
<dd>Include partial WAL files (.partial) in the retrieval.</dd> 
<dt><b><b>-z</b> / <b>--gzip</b></b></dt> 
<dd>Transfer WAL files compressed with <b>gzip</b>.</dd> 
<dt><b><b>-j</b> / <b>--bzip2</b></b></dt> 
<dd>Transfer WAL files compressed with <b>bzip2</b>.</dd> 
<dt><b><b>--keep-compression</b></b></dt> 
<dd>If specified, compressed files will be trasnfered as-is and decompressed on arrival on the client-side.</dd> 
<dt><b><b>-c</b> / <b>--config</b></b></dt> 
<dd>Specify the configuration file on the Barman server.</dd> 
<dt><b><b>-t</b> / <b>--test</b></b></dt> 
<dd>Test the connection and configuration of the specified Postgres server in Barman to ensure it is ready to receive WAL files. This option ignores the mandatory arguments <b>WAL_NAME</b> and <b>WAL_DEST</b>.</dd>
</dl><p><b>Warning:</b></p> <p><b>-z</b> / <b>--gzip</b> and <b>-j</b> / <b>--bzip2</b> options are deprecated and will be removed in the future. For WAL compression, please make sure to enable it directly on the Barman server via the <b>compression</b> configuration option.</p><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
