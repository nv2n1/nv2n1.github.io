---
title: "barman-backup(1)"
name: "barman-backup"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-backup/"
description: "barman-backup – Barman Sub-Commands"
---

<p>barman-backup – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>backup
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
    SERVER_NAME [ SERVER_NAME ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Execute a PostreSQL server backup. Barman will use the parameters specified in the Global and Server configuration files. Specify <b>all</b> shortcut instead of the server name to execute backups from all servers configured in the Barman node. You can also specify multiple server names in sequence to execute backups for specific servers.</p> <h2>PARAMETERS</h2> <dl> 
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
</dl><h2>SHORTCUTS</h2>
<p>Use shortcuts instead of <b>SERVER_NAME</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>all</b></td> <td>All available servers</td> </tr>
</table> <h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
