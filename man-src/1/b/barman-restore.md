---
title: "barman-restore(1)"
name: "barman-restore"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barman-restore/"
description: "barman-restore – Barman Sub-Commands"
---

<p>barman-restore – Barman Sub-Commands</p> <h2>SYNOPSIS</h2>
<pre><code>restore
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
    SERVER_NAME BACKUP_ID DESTINATION_DIR</code></pre><h2>DESCRIPTION</h2>
<p>Execute a PostreSQL server restore operation. Barman will restore the backup from a server in the destination directory. The restoration can be performed locally (on the barman node itself) or remotely (on another machine accessible via SSH). The location is determined by whether or not the <b>--remote-ssh-command</b> option is used. More information on this command can be found in the Recovery section. You can use a shortcut instead of <b>BACKUP_ID</b>.</p> <h2>PARAMETERS</h2> <dl> 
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
</dl><h2>SHORTCUTS</h2>
<p>Use shortcuts instead of <b>BACKUP_ID</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Shortcut</b></td> <td><b>Description</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>first/oldest</b></td> <td>Oldest available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last/latest</b></td> <td>Most recent available backup for the server, in chronological order.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>last-full/latest-full</b></td> <td>Most recent full backup taken with methods <b>rsync</b> or <b>postgres</b>.</td> </tr> <tr> <td style="border-right-style: solid;"><b>last-failed</b></td> <td>Most recent backup that failed, in chronological order.</td> </tr>
</table> <h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
