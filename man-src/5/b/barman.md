---
title: "barman(5)"
name: "barman"
section: "5"
letter: "b"
url: "/docs/linux/man/5-barman/"
description: "barman – Barman Configurations"
---

<p>barman – Barman Configurations</p>
<p>Barman follows a convention over configuration approach, which simplifies configuration by allowing some options to be defined globally and overridden at the server level. This means you can set a default behavior for your servers and then customize specific servers as needed. This design reduces the need for excessive configuration while maintaining flexibility.</p> <h2>USAGE</h2>
<p>Proper configuration is critical for its effective operation. Barman uses different types of configuration files to manage global settings, server-specific settings, and model-specific settings that is made up of three scopes:</p>
<p>1. <b>Global Configuration</b>: It comprises one file with a set of configurations for the barman system, such as the main directory, system user, log file, and other general options. Default location is <b>/etc/barman.conf</b> and it can be overridden on a per-user level by <b>~/.barman.conf</b> or by specifying a <b>.conf</b> file using the <b>-c</b> / <b>--config</b> with the barman command directly in the CLI.</p>
<p>Barman searches for its configuration file in a predefined order and uses the first one it finds. The search order is as follows:</p> <ul> <li><b>~/.barman.conf</b> - per-user configuration file.</li> <li><b>/etc/barman.conf</b> - main global configuration file.</li> <li><b>/etc/barman/barman.conf</b> - alternative global configuration file.</li>
</ul><p>2. <b>Server Configuration</b>: It comprises one or more files with a set of configurations for a Postgres server that you want to keep track and interact for backup, recovery and/or replication. Default location is <b>/etc/barman.d</b> and must use the <b>.conf</b> suffix. You may have one or multiple files for servers. You can override the default location by setting the <b>configuration_files_directory</b> option in the global configuration file and placing the files in that particular location.</p>
<p>3. <b>Model Configuration</b>: It comprises one or more files with a set of configuration overrides that can be applied to backups of Postgres servers within the same cluster as the model. These overrides can be implemented using the barman <b>config-switch</b> command. Default location is <b>/etc/barman.d</b> and must use the <b>.conf</b> suffix. The same <b>configuration_files_directory</b> override option from the server configuration applies for models. You may have one or multiple files for models.</p>
<p><b>Note:</b></p> <p>Historically, you could have a single configuration file containing global, server, and model options, but, for maintenance reasons, this approach is deprecated.</p><p>Configuration files follow the <b>INI</b> format and consist of sections denoted by headers in square brackets. Each section can include various options.</p>
<p>Models and servers must have unique identifiers, and reserved words cannot be used as names.</p>
<p><b>Note:</b></p> <p><b>Comment Handling</b>: Only line comments are supported (lines starting with <b>#</b> or <b>;</b>). Inline comments (<b>#</b> or <b>;</b> appearing after configuration values on the same line) are not supported and will be parsed as part of the configuration value, which may cause unexpected behavior.</p><p><b>Reserved Words</b></p>
<p>The following reserved words cannot be used as server or model names:</p> <ul> <li><b>barman</b>: Identifies the global section.</li> <li><b>all</b>: A special shortcut for executing commands on all managed servers.</li>
</ul><p><b>Parameter Types</b></p>
<p>Configuration options can be of the following types:</p> <ul> <li><b>String</b>: Textual data (e.g., file paths, names).</li> <li><b>Enum</b>: Enumerated values, often limited to predefined choices.</li> <li><b>Integer</b>: Numeric values.</li> <li><b>Boolean</b>: Can be <b>on</b>, <b>true</b>, <b>1</b> (true) or <b>off</b>, <b>false</b>, <b>0</b> (false). <p><b>Note:</b></p> </li>
</ul> <p>Some enums allow <b>off</b>, but not <b>false</b>.</p><h2>OPTIONS</h2>
<p>Options in the configuration files can have specific or shared scopes. The following configuration options are used not only for configuring how Barman will execute backups and recoveries, but also for configuring various aspects of how Barman interacts with the configured Postgres servers to be able to apply your Backup and Recovery, and High-Availability strategies.</p> <h3>General</h3>
<p>These are general configurations options.</p>
<p><b>active</b></p>
<p>When this option is set to <b>true</b> (default), the server operates fully. If set to <b>false</b>, the server is restricted to diagnostic use only, meaning that operational commands such as backup execution or WAL archiving are temporarily disabled. When incorporating a new server into Barman, we recommend initially setting <b>active = false</b>. Verify that barman check shows no issues before activating the server. This approach helps prevent excessive error logging in Barman during the initial setup.</p>
<p>Scope: Server / Model.</p>
<p><b>archiver</b></p>
<p>This option enables log file shipping through Postgres' <b>archive_command</b> for a server. When set to <b>true</b>, Barman expects continuous archiving to be configured and will manage WAL files that Postgres stores in the incoming directory (<b>incoming_wals_directory</b>), including their checks, handling, and compression. When set to <b>false</b> (default), continuous archiving is disabled.</p>
<p><b>Note:</b></p> <p>If neither <b>archiver</b> nor <b>streaming_archiver</b> is configured, Barman will automatically set this option to <b>true</b> to maintain compatibility with the previous default behavior where archiving was enabled by default.</p><p>Scope: Global / Server / Model.</p>
<p><b>archiver_batch_size</b></p>
<p>This option enables batch processing of WAL files for the archiver process by setting it to a value greater than <b>0</b>. If not set, the archiver will use unlimited (default) processing mode for the WAL queue. With batch processing enabled, the archiver process will handle a maximum of <b>archiver_batch_size</b> WAL segments per run. This value must be an integer.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>bandwidth_limit</b></p>
<p>Specifies the maximum transfer rate in kilobytes per second for backup and recovery operations. A value of <b>0</b> indicates no limit (default).</p>
<p><b>Note:</b></p> <p>Applies only when <b>backup_method = postgres | rsync | local-to-cloud</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>barman_home</b></p>
<p>Designates the main data directory for Barman. Defaults to <b>/var/lib/barman</b>.</p>
<p>Scope: Global.</p>
<p><b>barman_lock_directory</b></p>
<p>Specifies the directory for lock files. The default is <b>barman_home</b>.</p>
<p><b>Note:</b></p> <p>The <b>barman_lock_directory</b> should be on a non-network local filesystem. If using NFS, or any other network filesystem to store the backups and WAL files, make sure that the lock directory lives in a local filesystem.</p><p>Scope: Global.</p>
<p><b>check_timeout</b></p>
<p>Sets the maximum execution time in seconds for a Barman check command per server. Set to <b>0</b> to disable the timeout. Default is <b>30</b> seconds. Must be a non-negative integer.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>cluster</b></p>
<p>Tag the server or model to an associated cluster name. Barman uses this association to override configuration for all servers/models in this cluster. If omitted for servers, it defaults to the server's name.</p>
<p><b>Note:</b></p> <p>Must be specified for configuration models to group applicable servers.</p><p>Scope: Server / Model.</p>
<p><b>config_changes_queue</b></p>
<p>Designates the filesystem location for Barman's queue that handles configuration changes requested via the barman <b>config-update</b> command. This queue manages the serialization and retry of configuration change requests. By default, Barman writes to a file named <b>cfg_changes.queue</b> under <b>barman_home</b>.</p>
<p>Scope: Global.</p>
<p><b>configuration_files_directory</b></p>
<p>Designates the directory where server/model configuration files will be read by Barman. Defaults to <b>/etc/barman.d/</b>.</p>
<p>Scope: Global.</p>
<p><b>conninfo</b></p>
<p>Specifies the connection string used by Barman to connect to the Postgres server. This is a libpq connection string. Commonly used keys include: <b>host</b>, <b>hostaddr</b>, <b>port</b>, <b>dbname</b>, <b>user</b> and <b>password</b>. See the libpq-connstring &lt;https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-CONNSTRING&gt; PostgreSQL documentation for details.</p>
<p><b>Note:</b></p> <p>Multi-host connection strings (e.g. <b>host=primary_db,replica_db</b>) and <b>target_session_attrs</b> are not supported. Each connection string must point to a single, specific host.</p><p>Scope: Server / Model.</p>
<p><b>create_slot</b></p>
<p>Determines whether Barman should automatically create a replication slot if it's not already present for streaming WAL files. When set to <b>auto</b> and <b>slot_name</b> is defined, Barman will attempt to create the slot automatically. When set to <b>manual</b> (default), the replication slot must be created manually.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>description</b></p>
<p>Provides a human-readable description of a server.</p>
<p>Scope: Server / Model.</p>
<p><b>errors_directory</b></p>
<p>The directory where WAL files that were errored while being archived by Barman are stored. This includes duplicate WAL files (e.g., an archived WAL file that has already been streamed but have different hash) and unexpected files found in the WAL archive directory.</p>
<p>The purpose of placing the files in this directory is so someone can later review why they failed to be archived and take appropriate actions (dispose of, store somewhere else, replace the duplicate file archived before, etc.)</p>
<p>Scope: Server.</p>
<p><b>encryption</b></p>
<p>Specifies the encryption method used for encrypting backups and WAL files. Supported values are:</p> <ul> <li><b>none</b> (default): No encryption is applied.</li> <li><b>gpg</b>: Uses GPG for encryption. Requires GPG to be installed and properly configured on the system.</li>
</ul><p>Scope: Global / Server / Model.</p>
<p><b>encryption_key_id</b></p>
<p>Specifies the encryption key ID used for encrypting backups and WAL files. This option is required when <b>encryption = gpg</b> and must correspond to a valid GPG key ID available on the system.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>encryption_passphrase_command</b></p>
<p>Specifies a command used to retrieve the encryption passphrase for decrypting backups and WAL files. The command must write the passphrase to standard output.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>forward_config_path</b></p>
<p>Determines whether a passive node should forward its configuration file path to its primary node during <b>cron</b> or <b>sync-info</b> commands. Set to <b>true</b> if Barman is invoked with the <b>-c</b> / <b>--config</b> option and the configuration paths are identical on both passive and primary Barman servers. Defaults to <b>false</b>.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>immediate_checkpoint</b></p>
<p>Controls how Postgres handles checkpoints at the start of a backup. Set to <b>false</b> (default) to allow the checkpoint to complete according to <b>checkpoint_completion_target</b>. Set to <b>true</b> for an immediate checkpoint, where Postgres completes the checkpoint as quickly as possible.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>keepalive_interval</b></p>
<p>Sets the interval in seconds for sending a heartbeat query to keep the libpq connection active during an rsync backup. Default is <b>60</b> seconds. Setting this to <b>0</b> disables the heartbeat.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>lock_directory_cleanup</b></p>
<p>Enables automatic cleanup of unused lock files in the <b>barman_lock_directory</b>.</p>
<p>Scope: Global.</p>
<p><b>log_file</b></p>
<p>Specifies the location of Barman's log file. Defaults to <b>/var/log/barman/barman.log</b>.</p>
<p>Scope: Global.</p>
<p><b>log_level</b></p>
<p>Sets the level of logging. Options include: <b>DEBUG</b>, <b>INFO</b>, <b>WARNING</b>, <b>ERROR</b> and <b>CRITICAL</b>.</p>
<p>Scope: Global.</p>
<p><b>minimum_redundancy</b></p>
<p>Specifies the minimum number of backups to retain. Default is <b>0</b>.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>model</b></p>
<p>When set to <b>true</b>, turns a server section from a configuration file into a model for a cluster. There is no <b>false</b> option in this case. If you want to simulate a <b>false</b> option, comment out (<b>#model=true</b>) or remove the option in the configuration. Defaults to the server name.</p>
<p>Scope: Model.</p>
<p><b>network_compression</b></p>
<p>Enables or disables data compression for network transfers. Set to <b>false</b> (default) to disable compression, or <b>true</b> to enable it and reduce network usage.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>parallel_jobs</b></p>
<p>Controls the number of parallel workers used to copy files during backup or recovery. It must be a positive integer. Default is <b>1</b>.</p>
<p><b>Note:</b></p> <p>Applies only when <b>backup_method = rsync</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>parallel_jobs_start_batch_period</b></p>
<p>Specifies the time interval in seconds over which a single batch of parallel jobs will start. Default is <b>1</b> second. This means that if <b>parallel_jobs_start_batch_size</b> is <b>10</b> and <b>parallel_jobs_start_batch_period</b> is <b>1</b>, this will yield an effective rate limit of <b>10</b> jobs per second, because there is a maximum of <b>10</b> jobs that can be started within <b>1</b> second.</p>
<p><b>Note:</b></p> <p>Applies only when <b>backup_method = rsync</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>parallel_jobs_start_batch_size</b></p>
<p>Defines the maximum number of parallel jobs to start in a single batch. Default is <b>10</b> jobs. This means that if <b>parallel_jobs_start_batch_size</b> is <b>10</b> and <b>parallel_jobs_start_batch_period</b> is <b>2</b>, this will yield a maximum of <b>10</b> jobs that can be started within <b>2</b> seconds.</p>
<p><b>Note:</b></p> <p>Applies only when <b>backup_method = rsync</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>path_prefix</b></p>
<p>Lists one or more absolute paths, separated by colons, where Barman looks for executable files such as PostgreSQL binaries (from the appropriate <b>bin</b> directory for the <b>PG_MAJOR_VERSION</b>), <b>rsync</b>, encryption, and compression tools. These paths are prepended to the <b>PATH</b> environment variable and are checked before any others.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>primary_checkpoint_timeout</b></p>
<p>Time to wait for new WAL files before forcing a checkpoint on the primary server. Defaults to <b>0</b>.</p>
<p>Scope: Server / Model.</p>
<p><b>primary_conninfo</b></p>
<p>Connection string for Barman to connect to the primary Postgres server during a standby backup.</p>
<p><b>Note:</b></p> <p>Multi-host connection strings are not supported. See <b>conninfo</b> for details.</p><p>Scope: Server / Model.</p>
<p><b>primary_ssh_command</b></p>
<p>SSH command for connecting to the primary Barman server if Barman is passive.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>slot_name</b></p>
<p>Replication slot name for the <b>receive-wal</b> command when <b>streaming_archiver</b> is enabled.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>ssh_command</b></p>
<p>SSH command used by Barman to connect to the Postgres server for rsync backups.</p>
<p>Scope: Server / Model.</p>
<p><b>streaming_archiver</b></p>
<p>Enables Postgres' streaming protocol for WAL files. Defaults to <b>false</b>.</p>
<p><b>Note:</b></p> <p>If neither <b>archiver</b> nor <b>streaming_archiver</b> is configured, Barman will automatically set <b>archiver</b> option to <b>true</b> to maintain compatibility with the previous default behavior where archiving was enabled by default.</p><p>Scope: Global / Server / Model.</p>
<p><b>streaming_archiver_batch_size</b></p>
<p>Batch size for processing WAL files in streaming archiver. Defaults to <b>0</b>.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>streaming_archiver_name</b></p>
<p>Application name for the <b>receive-wal</b> command. Defaults to <b>barman_receive_wal</b>.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>streaming_backup_name</b></p>
<p>Application name for the <b>pg_basebackup</b> command. Defaults to <b>barman_streaming_backup</b>.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>streaming_conninfo</b></p>
<p>Connection string for streaming replication protocol. Defaults to <b>conninfo</b>.</p>
<p><b>Note:</b></p> <p>Multi-host connection strings are not supported. See <b>conninfo</b> for details.</p><p>Scope: Server / Model.</p>
<p><b>tablespace_bandwidth_limit</b></p>
<p>Maximum transfer rate for specific tablespaces for backup and recovery operations. A value of <b>0</b> indicates no limit (default).</p>
<p><b>Note:</b></p> <p>Applies only when <b>backup_method = rsync</b>.</p><p>Scope: Global / Server / Model.</p> <h3>Backups</h3>
<p>These configurations options are related to how Barman will execute backups.</p>
<p><b>autogenerate_manifest</b></p>
<p>This is a boolean option that allows for the automatic creation of backup manifest files. The manifest file, which is a JSON document, lists all files included in the backup. It is generated upon completion of the backup and saved in the backup directory. The format of the manifest file adheres to the specifications outlined in the backup manifest format &lt;https://www.postgresql.org/docs/current/backup-manifest-format.html&gt; PostgreSQL documentation and is compatible with the <b>pg_verifybackup</b> tool. Default is <b>false</b>.</p>
<p><b>Note:</b></p> <p>This option is ignored if the <b>backup_method</b> is not <b>rsync</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>backup_compression</b></p>
<p>Specifies the compression method for the backup process. It can be set to <b>gzip</b>, <b>lz4</b>, <b>zstd</b>, or <b>none</b>. Ensure that the CLI tool for the chosen compression method is available on both the Barman and Postgres servers.</p>
<p><b>Note:</b></p> <p>Note that <b>lz4</b> and <b>zstd</b> require Postgres version 15 or later. Unsetting this option or using <b>none</b> results in an uncompressed archive (default). Only supported when <b>backup_method = postgres</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>backup_compression_format</b></p>
<p>Determines the format <b>pg_basebackup</b> should use when saving compressed backups. Options are <b>plain</b> or <b>tar</b>, with <b>tar</b> as the default if unset. The <b>plain</b> format is available only if Postgres version 15 or later is in use and <b>backup_compression_location</b> is set to <b>server</b>.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = postgres</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>backup_compression_level</b></p>
<p>Defines the level of compression for backups as an integer. The permissible values depend on the compression method specified in <b>backup_compression</b>.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = postgres</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>backup_compression_location</b></p>
<p>Specifies where compression should occur during the backup: either <b>client</b> or <b>server</b>. The <b>server</b> option is available only if Postgres version 15 or later is being used.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = postgres</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>backup_compression_workers</b></p>
<p>Sets the number of threads used for compression during the backup process. This is applicable only when <b>backup_compression=zstd</b>. The default value is 0, which uses the standard compression behavior.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = postgres</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>warehousepg_dbid</b></p>
<p>Specifies the integer identifier for a WarehousePG database. When set, this value is passed to <b>pg_basebackup</b> via the <b>--target-gp-dbid</b> parameter for WarehousePG compatibility. This option is required when backing up WarehousePG segments.</p>
<p><b>Important:</b></p> <p>This option is only relevant for WarehousePG databases and should not be set for standard PostgreSQL databases.</p><p>Furthermore, Barman does not handle backups and restores for WarehousePG clusters. The orchestration of backup and restore operations for WarehousePG clusters must be managed externally by the user.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = postgres</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>backup_directory</b></p>
<p>Specifies the directory where backup data for a server will be stored. Defaults to <b>&lt;barman_home&gt;/&lt;server_name&gt;</b>.</p>
<p>Scope: Server.</p>
<p><b>backup_method</b></p>
<p>Defines the method Barman uses to perform backups. Options include:</p> <ul> <li><b>rsync</b> (default): Executes backups using the rsync command over SSH (requires <b>ssh_command</b>).</li> <li><b>postgres</b>: Uses the <b>pg_basebackup</b> command for backups.</li> <li><b>local-rsync</b>: Assumes Barman runs on the same server and as the same user as the Postgres database, performing an rsync file system copy.</li> <li><b>snapshot</b>: Utilizes the API of the cloud provider specified in the <b>snapshot_provider</b> option to create disk snapshots as defined in <b>snapshot_disks</b> and saves only the backup label and metadata to its own storage.</li>
</ul><p>Scope: Global / Server / Model.</p>
<p><b>backup_options</b></p>
<p>Controls how Barman interacts with Postgres during backups. This is a comma-separated list that can include:</p> <ul> <li><b>concurrent_backup</b> (default): Uses concurrent backup, recommended for Postgres versions 9.6 and later, and supports backups from standby servers.</li> <li><b>exclusive_backup</b>: Uses the deprecated exclusive backup method. Only for Postgres versions older than 15. This option will be removed in the future.</li> <li><b>external_configuration</b>: Suppresses warnings about external configuration files during backup execution.</li>
</ul><p><b>Note:</b></p> <p><b>exclusive_backup</b> and <b>concurrent_backup</b> cannot be used together.</p><p>Scope: Global / Server / Model.</p>
<p><b>basebackups_directory</b></p>
<p>Destination for base backup files. It can be a local path if storing backups locally, or a cloud storage URL if streaming backups to the cloud as described in Streaming backups to the cloud. Defaults to <b>&lt;backup_directory&gt;/base</b>.</p>
<p><b>Warning:</b></p> <p>Changing the value of <b>basebackups_directory</b> on an active server is discouraged. Even if done with care, by deactivating the server, moving existing data to the new location, and reactivating it, there are potential risks of data loss or misconfiguration.</p><p>Instead, the safe option is to create a new server configuration with the new value for <b>basebackups_directory</b>, perform a new full backup to the new server, and then decommission the old server once the new one is fully operational.</p>
<p>Scope: Server.</p>
<p><b>basebackup_retry_sleep</b></p>
<p>Sets the number of seconds to wait after a failed base backup copy before retrying. Default is <b>30</b> seconds. Must be a non-negative integer.</p>
<p><b>Note:</b></p> <p>This applies to both backup and recovery operations.</p><p>Scope: Global / Server / Model.</p>
<p><b>basebackup_retry_times</b></p>
<p>Defines the number of retry attempts for a base backup copy after an error occurs. Default is <b>0</b> (no retries). Must be a non-negative integer.</p>
<p><b>Note:</b></p> <p>This applies to both backup and recovery operations.</p><p>Scope: Global / Server / Model.</p>
<p><b>reuse_backup</b></p>
<p>Controls incremental backup support when using <b>backup_method=rsync</b> by reusing the last available backup. The options are:</p> <ul> <li><b>off</b> (default): Standard full backup.</li> <li><b>copy</b>: File-level incremental backup, by reusing the last backup for a server and creating a copy of the unchanged files (just for backup time reduction)</li> <li><b>link</b>: File-level incremental backup, by reusing the last backup for a server and creating a hard link of the unchanged files (for backup space and time reduction)</li>
</ul><p><b>Note:</b></p> <p>This option will be ignored when <b>backup_method=postgres</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>worm_mode</b></p>
<p>If set to <b>on</b>, enables support for WORM (Write Once Read Many) storage, allowing Barman to handle backups on immutable storage correctly. Default is <b>off</b>.</p>
<p>Scope: Global / Server / Model.</p> <h3>Cloud Backups</h3>
<p>These configuration options are related to how Barman will execute backups in the cloud.</p>
<p><b>aws_await_snapshots_timeout</b></p>
<p>Specifies the duration in seconds to wait for AWS snapshots to be created before a timeout occurs. The default value is <b>3600</b> seconds. This must be a positive integer.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = snapshot</b> and <b>snapshot_provider = aws</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>aws_profile</b></p>
<p>The name of the AWS profile to use when authenticating with AWS (e.g. <b>INI</b> section in AWS credentials file).</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = snapshot</b> and <b>snapshot_provider = aws</b>, or when <b>backup_method</b> is <b>postgres</b> or <b>local-to-cloud</b> and <b>basebackups_directory</b> and/or <b>wals_directory</b> point to S3.</p><p>Scope: Global / Server / Model.</p>
<p><b>aws_region</b></p>
<p>When using <b>backup_method = snapshot</b>, indicates the AWS region where the EC2 VM and storage volumes, as defined by <b>snapshot_instance</b> and <b>snapshot_disks</b>, are located.</p>
<p>When using <b>backup_method = postgres</b> or <b>local-to-cloud</b> pointing to S3, indicates the AWS region where the S3 bucket is located.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = snapshot</b> and <b>snapshot_provider = aws</b>, or when <b>backup_method</b> is <b>postgres</b> or <b>local-to-cloud</b> and <b>basebackups_directory</b> and/or <b>wals_directory</b> point to S3.</p><p>Scope: Global / Server / Model.</p>
<p><b>aws_check_object_lock</b></p>
<p>When set to <b>true</b>, Barman will check for S3 Object Lock before attempting to delete base backup files from S3 storage. If an object is locked, the deletion is aborted. Defaults to <b>false</b>.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method</b> is <b>postgres</b> or <b>local-to-cloud</b>, and <b>basebackups_directory</b> points to S3. If enabled with a non-S3 provider, a warning will be logged and no lock checks will be performed.</p><p>Scope: Global / Server / Model.</p>
<p><b>aws_encryption</b></p>
<p>Specifies the server-side encryption algorithm to use when storing objects in S3. This value is passed to the S3 client for all upload operations to cloud object storage.</p>
<p>Allowed options:</p> <ul> <li><b>AES256</b>: Use S3-managed encryption keys (SSE-S3).</li> <li><b>aws:kms</b>: Use AWS Key Management Service encryption keys (SSE-KMS).</li>
</ul><p>If not set, S3's default encryption settings for the bucket will be used.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method</b> is <b>postgres</b> or <b>local-to-cloud</b>, and <b>basebackups_directory</b> and/or <b>wals_directory</b> point to S3.</p><p>Scope: Global / Server / Model.</p>
<p><b>aws_sse_kms_key_id</b></p>
<p>Specifies the AWS Key Management Service (KMS) key ID to use for server-side encryption of S3 objects. This option is only valid when <b>aws_encryption</b> is set to <b>aws:kms</b>.</p>
<p>Can be specified using the key ID on its own or using the full ARN for the key.</p>
<p>If not set when using <b>aws_encryption = aws:kms</b>, S3 will use the default AWS managed KMS key for S3.</p>
<p>Example:</p> 
<pre>[myserver]
backup_method = local-to-cloud
basebackups_directory = s3://my-bucket/barman/backups
aws_encryption = aws:kms
aws_sse_kms_key_id = arn:aws:kms:us-east-1:123456789012:key/abcd1234-5678-90ab-cdef-EXAMPLEKEY
</pre>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method</b> is <b>postgres</b> or <b>local-to-cloud</b>, and <b>basebackups_directory</b> and/or <b>wals_directory</b> point to S3.</p><p>Scope: Global / Server / Model.</p>
<p><b>aws_read_timeout</b></p>
<p>Specifies the read timeout in seconds for S3 operations when using cloud storage. This value is passed to the S3 client for all commands that interact with backup data on cloud object storage. If not set, the default boto3 read timeout behavior applies.</p>
<p>This option is useful for advanced and non-standard S3 workflows where the default timeout may not be sufficient.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method</b> is <b>postgres</b> or <b>local-to-cloud</b>, and <b>basebackups_directory</b> and/or <b>wals_directory</b> point to S3.</p><p>Scope: Global / Server / Model.</p>
<p><b>aws_snapshot_lock_mode</b></p>
<p>The lock mode for the snapshot. This is only valid if <b>snapshot_instance</b> and <b>snapshot_disk</b> are set.</p>
<p>Allowed options:</p> <ul> <li><b>compliance</b>.</li> <li><b>governance</b>.</li>
</ul><p><b>Note:</b></p> <p>Only supported when <b>backup_method = snapshot</b> and <b>snapshot_provider = aws</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>aws_snapshot_lock_duration</b></p>
<p>The lock duration is the period of time (in days) for which the snapshot is to remain locked, ranging from 1 to 36,500. Set either the lock duration or the expiration date (not both).</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = snapshot</b> and <b>snapshot_provider = aws</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>aws_snapshot_lock_cool_off_period</b></p>
<p>The cooling-off period is an optional period of time (in hours) that you can specify when you lock a snapshot in <b>compliance</b> mode, ranging from 1 to 72.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = snapshot</b> and <b>snapshot_provider = aws</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>aws_snapshot_lock_expiration_date</b></p>
<p>The lock duration is determined by an expiration date in the future. It must be at least 1 day after the snapshot creation date and time, using the format <b>YYYY-MM-DDTHH:MM:SS.sssZ</b>. Set either the lock duration or the expiration date (not both).</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = snapshot</b> and <b>snapshot_provider = aws</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>azure_credential</b></p>
<p>Specifies the type of Azure credential to use for authentication, either <b>azure-cli</b>, <b>managed-identity</b> or <b>default</b>. If not provided, the default Azure authentication method will be used.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = snapshot</b> and <b>snapshot_provider = azure</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>azure_resource_group</b></p>
<p>Specifies the name of the Azure resource group containing the compute instance and disks defined by <b>snapshot_instance</b> and <b>snapshot_disks</b>.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = snapshot</b> and <b>snapshot_provider = azure</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>azure_subscription_id</b></p>
<p>Identifies the Azure subscription that owns the instance and storage volumes defined by <b>snapshot_instance</b> and <b>snapshot_disks</b>.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = snapshot</b> and <b>snapshot_provider = azure</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>cloud_delete_batch_size</b></p>
<p>Specifies the number of files to delete in a single batch when performing delete operations on cloud storage. This option is relevant for both backup and WAL file deletions. The default value is <b>1000</b> for S3, <b>256</b> for Azure Blob, and <b>100</b> for GCS.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method</b> is <b>postgres</b> or <b>local-to-cloud</b>, and <b>basebackups_directory</b> and/or <b>wals_directory</b> point to cloud storage.</p><p>Scope: Global / Server / Model.</p>
<p><b>cloud_upload_max_archive_size</b></p>
<p>Specifies the maximum size in bytes for individual archive files during cloud uploads. When uploading backups to cloud storage, Barman splits the backup into multiple archive files if it exceeds this size. The default value is <b>100Gi</b>.</p>
<p>The accepted format is <b>n{k|Ki|M|Mi|G|Gi|T|Ti}</b> and case-sensitive, where <b>n</b> is an integer greater than zero, with an optional SI or IEC suffix. k stands for kilo with k = 1000, while Ki stands for kilobytes Ki = 1024. The rest of the options have the same reasoning for greater units of measure.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method</b> is <b>postgres</b> or <b>local-to-cloud</b>, and <b>basebackups_directory</b> points to cloud storage.</p><p>Scope: Global / Server / Model.</p>
<p><b>cloud_upload_min_chunk_size</b></p>
<p>Specifies the minimum size in bytes for individual chunks during multipart uploads to cloud storage. This controls the size of each part when uploading large files to cloud object storage. When not set, defaults to the chunk size of the cloud provider: <b>5Mi</b> for S3, and <b>64Ki</b> for Azure Blob. Not applicable for GCS.</p>
<p>The accepted format is <b>n{k|Ki|M|Mi|G|Gi|T|Ti}</b> and case-sensitive, where <b>n</b> is an integer greater than zero, with an optional SI or IEC suffix. k stands for kilo with k = 1000, while Ki stands for kilobytes Ki = 1024. The rest of the options have the same reasoning for greater units of measure.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method</b> is <b>postgres</b> or <b>local-to-cloud</b>, and <b>basebackups_directory</b> points to cloud storage.</p><p><b>cloud_staging_directory</b></p>
<p>A staging directory for when sending backups to a cloud object storage using <b>backup_method = postgres</b>. It is used as a temporary location for storing chunks of the backup before they are sent to the cloud. Defaults to <b>/tmp/barman/cloud-staging</b>.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>cloud_staging_max_size</b></p>
<p>The maximum size that <b>cloud_staging_directory</b> can grow to before Barman stops generating new backup chunks. This is used to prevent the staging directory from growing in case the speed of uploading chunks does not keep up with the speed of streaming them from Postgres. The default value is <b>30Gi</b>.</p>
<p>Extremely low values are discouraged as they may lead to performance degradation. We recommend a minimum of at least <b>10Gi</b>. The optimal value will depend on the transfer speed of the backup to Barman and from Barman to the cloud, as well as the size of the backup.</p>
<p>The accepted format is <b>n{k|Ki|M|Mi|G|Gi|T|Ti}</b> and case-sensitive, where <b>n</b> is an integer greater than zero, with an optional SI or IEC suffix. k stands for kilo with k = 1000, while Ki stands for kilobytes Ki = 1024. The rest of the options have the same reasoning for greater units of measure.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>gcp_project</b></p>
<p>Specifies the ID of the GCP project that owns the instance and storage volumes defined by <b>snapshot_instance</b> and <b>snapshot_disks</b>.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = snapshot</b> and <b>snapshot_provider = gcp</b>.</p><p>Scope: Global / Server / Model.</p>
<p><b>gcp_zone</b></p>
<p>Indicates the availability zone where the compute instance and disks are located for snapshot backups.</p>
<p><b>Note:</b></p> <p>Only supported when <b>backup_method = snapshot</b> and <b>snapshot_provider = gcp</b>.</p><p>Scope: Server / Model.</p>
<p><b>snapshot_disks</b></p>
<p>This option is a comma-separated list of disks to include in cloud snapshot backups.</p>
<p><b>Note:</b></p> <p>Required when <b>backup_method = snapshot</b>.</p><p>Ensure that the <b>snapshot_disks</b> list includes all disks that store Postgres data, as any data not on these listed disks will not be included in the backup and will be unavailable during recovery.</p>
<p>Scope: Server / Model.</p>
<p><b>snapshot_instance</b></p>
<p>The name of the VM or compute instance where the storage volumes are attached.</p>
<p><b>Note:</b></p> <p>Required when <b>backup_method = snapshot</b>.</p><p>Scope: Server / Model.</p>
<p><b>snapshot_provider</b></p>
<p>The name of the cloud provider to use for creating snapshots. Supported value: <b>aws</b>, <b>azure</b> and <b>gcp</b>.</p>
<p><b>Note:</b></p> <p>Required when <b>backup_method = snapshot</b>.</p><p>Scope: Global / Server / Model.</p> <h3>Hook Scripts</h3>
<p>These configuration options are related to the pre or post execution of hook scripts.</p>
<p><b>post_archive_retry_script</b></p>
<p>Specifies a hook script to run after a WAL file is archived. Barman will retry this script until it returns <b>SUCCESS</b> (0), <b>ABORT_CONTINUE</b> (62), or <b>ABORT_STOP</b> (63). In a post-archive scenario, <b>ABORT_STOP</b> has the same effect as <b>ABORT_CONTINUE</b>.</p>
<p>Scope: Global / Server.</p>
<p><b>post_archive_script</b></p>
<p>Specifies a hook script to run after a WAL file is archived, following the <b>post_archive_retry_script</b>.</p>
<p>Scope: Global / Server.</p>
<p><b>post_backup_retry_script</b></p>
<p>Specifies a hook script to run after a base backup. Barman will retry this script until it returns <b>SUCCESS</b> (0), <b>ABORT_CONTINUE</b> (62), or <b>ABORT_STOP</b> (63). In a post-backup scenario, <b>ABORT_STOP</b> has the same effect as <b>ABORT_CONTINUE</b>.</p>
<p>Scope: Global / Server.</p>
<p><b>post_backup_script</b></p>
<p>Specifies a hook script to run after a base backup, following the <b>post_backup_retry_script</b>.</p>
<p>Scope: Global / Server.</p>
<p><b>post_delete_retry_script</b></p>
<p>Specifies a hook script to run after deleting a backup. Barman will retry this script until it returns <b>SUCCESS</b> (0), <b>ABORT_CONTINUE</b> (62), or <b>ABORT_STOP</b> (63). In a post-delete scenario, <b>ABORT_STOP</b> has the same effect as <b>ABORT_CONTINUE</b>.</p>
<p>Scope: Global / Server.</p>
<p><b>post_delete_script</b></p>
<p>Specifies a hook script to run after deleting a backup, following the <b>post_delete_retry_script</b>.</p>
<p>Scope: Global / Server.</p>
<p><b>post_recovery_retry_script</b></p>
<p>Specifies a hook script to run after a recovery. Barman will retry this script until it returns <b>SUCCESS</b> (0), <b>ABORT_CONTINUE</b> (62), or <b>ABORT_STOP</b> (63). In a post-recovery scenario, <b>ABORT_STOP</b> has the same effect as <b>ABORT_CONTINUE</b>.</p>
<p>Scope: Global / Server.</p>
<p><b>post_recovery_script</b></p>
<p>Specifies a hook script to run after a recovery, following the <b>post_recovery_retry_script</b>.</p>
<p>Scope: Global / Server.</p>
<p><b>post_wal_delete_retry_script</b></p>
<p>Specifies a hook script to run after deleting a WAL file. Barman will retry this script until it returns <b>SUCCESS</b> (0), <b>ABORT_CONTINUE</b> (62), or <b>ABORT_STOP</b> (63). In a post-WAL-delete scenario, <b>ABORT_STOP</b> has the same effect as <b>ABORT_CONTINUE</b>.</p>
<p>Scope: Global / Server.</p>
<p><b>post_wal_delete_script</b></p>
<p>Specifies a hook script to run after deleting a WAL file, following the <b>post_wal_delete_retry_script</b>.</p>
<p>Scope: Global / Server.</p>
<p><b>pre_archive_retry_script</b></p>
<p>Specifies a hook script that runs before a WAL file is archived during maintenance, following the <b>pre_archive_script</b>. As a retry hook script, Barman will repeatedly execute the script until it returns either <b>SUCCESS</b> (0), <b>ABORT_CONTINUE</b> (62), or <b>ABORT_STOP</b> (63). Returning <b>ABORT_STOP</b> will escalate the failure and halt the WAL archiving process.</p>
<p>Scope: Global / Server.</p>
<p><b>pre_archive_script</b></p>
<p>Specifies a hook script launched before a WAL file is archived by maintenance.</p>
<p>Scope: Global / Server.</p>
<p><b>pre_backup_retry_script</b></p>
<p>Specifies a hook script that runs before a base backup, following the <b>pre_backup_script</b>. As a retry hook script, Barman will attempt to execute the script repeatedly until it returns <b>SUCCESS</b> (0), <b>ABORT_CONTINUE</b> (62), or <b>ABORT_STOP</b> (63). Returning <b>ABORT_STOP</b> will escalate the failure and interrupt the backup process.</p>
<p>Scope: Global / Server.</p>
<p><b>pre_backup_script</b></p>
<p>Specifies a hook script to run before starting a base backup.</p>
<p>Scope: Global / Server.</p>
<p><b>pre_delete_retry_script</b></p>
<p>Specifies a retry hook script to run before backup deletion, following the <b>pre_delete_script</b>. As a retry hook script, Barman will attempt to execute the script repeatedly until it returns <b>SUCCESS</b> (0), <b>ABORT_CONTINUE</b> (62), or <b>ABORT_STOP</b> (63). Returning <b>ABORT_STOP</b> will escalate the failure and interrupt the backup deletion.</p>
<p>Scope: Global / Server.</p>
<p><b>pre_delete_script</b></p>
<p>Specifies a hook script run before deleting a backup.</p>
<p>Scope: Global / Server.</p>
<p><b>pre_recovery_retry_script</b></p>
<p>Specifies a retry hook script to run before recovery, following the <b>pre_recovery_script</b>. As a retry hook script, Barman will attempt to execute the script repeatedly until it returns <b>SUCCESS</b> (0), <b>ABORT_CONTINUE</b> (62), or <b>ABORT_STOP</b> (63). Returning <b>ABORT_STOP</b> will escalate the failure and interrupt the recover process.</p>
<p>Scope: Global / Server.</p>
<p><b>pre_recovery_script</b></p>
<p>Specifies a hook script run before starting a recovery.</p>
<p>Scope: Global / Server.</p>
<p><b>pre_wal_delete_retry_script</b></p>
<p>Specifies a retry hook script for WAL file deletion, executed before <b>pre_wal_delete_script</b>. As a retry hook script, Barman will attempt to execute the script repeatedly until it returns <b>SUCCESS</b> (0), <b>ABORT_CONTINUE</b> (62), or <b>ABORT_STOP</b> (63). Returning <b>ABORT_STOP</b> will escalate the failure and interrupt the WAL file deletion.</p>
<p>Scope: Global / Server.</p>
<p><b>pre_wal_delete_script</b></p>
<p>Specifies a hook script run before deleting a WAL file.</p>
<p>Scope: Global / Server.</p> <h3>Write-Ahead Logs (WAL)</h3>
<p>These configuration options are related to how Barman will manage the Write-Ahead Logs (WALs) of the PostreSQL servers.</p>
<p><b>compression</b></p>
<p>Specifies the standard compression algorithm for WAL files. Options include: <b>lz4</b>, <b>xz</b>, <b>zstd</b>, <b>gzip</b>, <b>pygzip</b>, <b>pigz</b>, <b>bzip2</b>, <b>pybzip2</b>, <b>snappy</b> and <b>custom</b>.</p>
<p>Deprecated since version 3.16: The <b>pygzip</b> and <b>pybzip2</b> compression options are deprecated and will be removed in a future release. Use their equivalents <b>gzip</b> and <b>bzip2</b> instead.</p>

<p>Deprecated since version 3.17: The <b>custom</b> compression option and related configuration options (<b>custom_compression_filter</b>, <b>custom_decompression_filter</b>, and <b>custom_compression_magic</b>) are deprecated and will be removed in a future release. Use one of the built-in compression algorithms instead.</p>

<p><b>Note:</b></p> <p>All of these options require the module to be installed in the location where the compression will occur.</p><p>The <b>custom</b> option is for custom compression, which requires you to set the following options as well:</p> <ul> <li><b>custom_compression_filter</b>: a compression filter.</li> <li><b>custom_decompression_filter</b>: a decompression filter</li> <li><b>custom_compression_magic</b>: a hex string to identify a custom compressed wal file.</li>
</ul>
<p>Scope: Global / Server / Model.</p>
<p>Deprecated since version 3.17: This configuration option is deprecated and will be removed in a future release.</p>

<p><b>custom_compression_filter</b></p>
<p>Specifies a custom compression algorithm for WAL files. It must be a <b>string</b> that will be used internally to create a bash command and it will prefix to the following string <b>&gt; &quot;$2&quot; &lt; &quot;$1&quot;;</b>. Write to standard output and do not delete input files.</p>
<p><b>Tip:</b></p> <p><b>custom_compression_filter = &quot;xz -c&quot;</b></p><p>This is the same as running <b>xz -c &gt; &quot;$2&quot; &lt; &quot;$1&quot;;</b>.</p>
<p>Scope: Global / Server / Model.</p>
<p>Deprecated since version 3.17: This configuration option is deprecated and will be removed in a future release.</p>

<p><b>custom_compression_magic</b></p>
<p>Defines a custom magic value to identify the custom compression algorithm used in WAL files. If this is set, Barman will avoid applying custom compression to WALs that have already been compressed with the specified algorithm. If not configured, Barman will apply custom compression to all WAL files, even those pre-compressed.</p>
<p><b>Tip:</b></p> <p>For example, in the <b>xz</b> compression algorithm, the magic number is used to detect the format of <b>.xz</b> files.</p>
<dl> 
<dt><b>For xz files, the magic number is the following sequence of bytes:</b></dt> 
<dd>Magic Number: <b>FD 37 7A 58 5A 00</b></dd> 
<dt><b>In hexadecimal representation, this can be expressed as:</b></dt> 
<dd>Hex String: <b>fd377a585a00</b></dd>
</dl>
<p>As Barman expects the value of <b>custom_compression_magic</b> to be prefixed with <b>0x</b>, you would need to set that config option like this:</p> 
<pre>custom_compression_magic = 0xfd377a585a00
</pre>
<p>Reference: xz-file-format &lt;https://tukaani.org/xz/xz-file-format-1.0.4.txt&gt;</p>
<p>Scope: Global / Server / Model.</p>
<p>Deprecated since version 3.17: This configuration option is deprecated and will be removed in a future release.</p>

<p><b>custom_decompression_filter</b></p>
<p>Specifies a custom decompression algorithm for compressed WAL files. It must be a <b>string</b> that will be used internally to create a bash command and it will prefix to the following string <b>&gt; &quot;$2&quot; &lt; &quot;$1&quot;;</b>. It must correspond with the compression algorithm used.</p>
<p><b>Tip:</b></p> <p><b>custom_compression_filter = &quot;xz -c -d&quot;</b></p><p>This is the same as running <b>xz -c -d &gt; &quot;$2&quot; &lt; &quot;$1&quot;;</b>.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>compression_level</b></p>
<p>Specifies the compression level to be used by the selected compression algorithm. Valid values are integers within the supported range of the chosen algorithm or one of the predefined labels: <b>low</b>, <b>medium</b>, and <b>high</b>, which serve as shortcuts.</p> <ul> <li><b>low</b>: uses low level of compression, favoring compression speed over compression ratio.</li> <li><b>medium</b>: uses a medium level of compression, balancing between compression speed and compression ratio.</li> <li><b>high</b>: uses a high level of compression, favoring compression ratio over compression speed.</li>
</ul><p>Predefined labels map to algorithm-specific levels, as detailed below:</p> <h3>Compression levels</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Algorithm</td> <td style="border-right-style: solid;">Level range</td> <td style="border-right-style: solid;">low</td> <td style="border-right-style: solid;">medium</td> <td>high</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>lz4</b></td> <td style="border-right-style: solid;">0 to 16</td> <td style="border-right-style: solid;">0</td> <td style="border-right-style: solid;">6</td> <td>10</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>xz</b></td> <td style="border-right-style: solid;">1 to 9</td> <td style="border-right-style: solid;">1</td> <td style="border-right-style: solid;">3</td> <td>5</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>zstd</b></td> <td style="border-right-style: solid;">-22 to 22</td> <td style="border-right-style: solid;">1</td> <td style="border-right-style: solid;">4</td> <td>9</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>gzip</b>, <b>pygzip</b> and <b>pigz</b></td> <td style="border-right-style: solid;">1 to 9</td> <td style="border-right-style: solid;">1</td> <td style="border-right-style: solid;">6</td> <td>9</td> </tr> <tr> <td style="border-right-style: solid;"><b>bzip2</b> and <b>pybzip2</b></td> <td style="border-right-style: solid;">1 to 9</td> <td style="border-right-style: solid;">1</td> <td style="border-right-style: solid;">5</td> <td>9</td> </tr>
</table>
<p>If the specified compression level is greater than the algorithm's maximum level, that maximum level is used. Similarly, if it is lower than the minimum level, that minimum level is used. The default value is <b>medium</b>.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>cloud_wal_archive_parallel</b></p>
<p>Controls the number of WAL files that <b>barman cloud-wal-archive</b> will upload in parallel. When set to <b>N</b> (where N &gt; 1), up to <b>N - 1</b> additional WAL files that are ready in <b>pg_wal/archive_status</b> are uploaded concurrently in background processes after the primary WAL has been successfully archived. Defaults to <b>0</b> (disabled).</p>
<p><b>Note:</b></p> <p>This option only applies when using the <b>local-to-cloud</b> backup method with <b>barman cloud-wal-archive</b> as the <b>archive_command</b>.</p><p>Scope: Global / Server.</p>
<p><b>incoming_wals_directory</b></p>
<p>Specifies the directory where incoming WAL files are archived. Requires <b>archiver</b> to be enabled. Defaults to <b>&lt;backup_directory&gt;/incoming</b>.</p>
<p>Scope: Server.</p>
<p><b>last_wal_maximum_age</b></p>
<p>Defines the time frame within which the latest archived WAL file must fall. If the latest WAL file is older than this period, the barman check command will report an error. If left empty (default), the age of the WAL files is not checked. Format is the same as <b>last_backup_maximum_age</b>.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>max_incoming_wals_queue</b></p>
<p>Defines the maximum number of WAL files allowed in the incoming queue (including both streaming and archiving pools) before the barman check command returns an error. Default is <b>None</b> (disabled).</p>
<p>Scope: Global / Server / Model.</p>
<p><b>streaming_wals_directory</b></p>
<p>Directory for streaming WAL files. Defaults to <b>&lt;backup_directory&gt;/streaming</b>.</p>
<p><b>Note:</b></p> <p>This option is applicable when <b>streaming_archiver</b> is activated.</p><p>Scope: Server.</p>
<p><b>wal_conninfo</b></p>
<p>The <b>wal_conninfo</b> connection string is used by Barman for monitoring the status of the replication slot receiving WALs. If specified, it takes precedence over <b>wal_streaming_conninfo</b> for these checks. If <b>wal_conninfo</b> is not set but <b>wal_streaming_conninfo</b> is, <b>wal_conninfo</b> will fall back to <b>wal_streaming_conninfo</b>. If neither <b>wal_conninfo</b> nor <b>wal_streaming_conninfo</b> is set, <b>wal_conninfo</b> will fall back to <b>conninfo</b>. Both connection strings must access a Postgres instance within the same cluster as defined by <b>streaming_conninfo</b> and <b>conninfo</b>. If both <b>wal_conninfo</b> and <b>wal_streaming_conninfo</b> are set, only <b>wal_conninfo</b> needs the appropriate permissions to read settings and check the replication slot status. However, if only <b>wal_streaming_conninfo</b> is set, it must have the necessary permissions to perform these tasks. The required permissions include roles such as <b>pg_monitor</b>, both <b>pg_read_all_settings</b> and <b>pg_read_all_stats</b>, or superuser privileges.</p>
<p>Scope: Server / Model.</p>
<p><b>wal_streaming_conninfo</b></p>
<p>This connection string is used by Barman to connect to the Postgres server for receiving WAL segments via streaming replication and checking the replication slot status, if <b>wal_conninfo</b> is not set. If not specified, Barman defaults to using <b>streaming_conninfo</b> for these tasks. <b>wal_streaming_conninfo</b> must connect to a Postgres instance within the same cluster as defined by <b>streaming_conninfo</b>, and it must support streaming replication. If both <b>wal_streaming_conninfo</b> and <b>wal_conninfo</b> are set, only <b>wal_conninfo</b> needs the required permissions to read settings and check the replication slot status. If only <b>wal_streaming_conninfo</b> is specified, it must have these permissions. The necessary permissions include roles such as <b>pg_monitor</b>, both <b>pg_read_all_settings</b> and <b>pg_read_all_stats</b>, or superuser privileges.</p>
<p>Scope: Server / Model.</p>
<p><b>wals_directory</b></p>
<p>Destination for archived WAL files. It can be a local path if storing WAL files locally, or a cloud storage URL if storing WAL files in the cloud as described in Streaming backups to the cloud. Defaults to <b>&lt;backup_directory&gt;/wals</b>.</p>
<p><b>Warning:</b></p> <p>Changing the value of <b>wals_directory</b> on an active server is discouraged. Even if done with care, by deactivating the server, moving existing data to the new location, and reactivating it, there are potential risks of data loss or misconfiguration.</p><p>Instead, the safe option is to create a new server configuration with the new value for <b>wals_directory</b>, perform a new full backup to the new server, and then decommission the old server once the new one is fully operational.</p>
<p>Scope: Server.</p>
<p><b>xlogdb_directory</b></p>
<p>A custom directory for the <b>SERVER-xlog.db</b> file, <b>SERVER</b> being the server name. This file stores metadata of archived WAL files and is used internally by Barman. If unset, it defaults to the value of <b>wals_directory</b>.</p>
<p>Scope: Global / Server.</p> <h3>Restore</h3>
<p>These configuration options are related to how Barman manages restoration backups.</p>
<p><b>local_staging_path</b></p>
<p>Specifies the local path for combining block-level incremental backups during recovery. This location must have sufficient space to temporarily store the new synthetic backup. Required for recovery from a block-level incremental backup.</p>
<p><b>Note:</b></p> <p>Applies only when <b>backup_method = postgres</b>.</p><p>Deprecated since version 3.15: <b>local_staging_path</b> is deprecated and will be removed in a future release. Use <b>staging_path</b> and <b>staging_location</b> instead.</p>

<p>Scope: Global / Server / Model.</p>
<p><b>recovery_options</b></p>
<p>Options for recovery operations. Currently, only <b>get-wal</b> and <b>delta-restore</b> are supported. <b>get-wal</b> enables the creation of a basic <b>restore_command</b> in the recovery configuration, which uses the barman <b>get-wal</b> command to retrieve WAL files directly from Barman's WAL archive. <b>delta-restore</b> allows barman to restore a backup into a pre-existing destination directory along with existing custom tablespaces by overwriting it. This setting accepts a comma-separated list of values and defaults to empty.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>recovery_staging_path</b></p>
<p>Specifies the path on the recovery host for staging files from compressed backups. This location must have sufficient space to temporarily store the compressed backup.</p>
<p><b>Note:</b></p> <p>Applies only for compressed backups.</p><p>Deprecated since version 3.15: <b>recovery_staging_path</b> is deprecated and will be removed in a future release. Use <b>staging_path</b> and <b>staging_location</b> instead.</p>

<p>Scope: Global / Server / Model.</p>
<p><b>staging_path</b></p>
<p>A path where intermediate files are staged during restore. When restoring a compressed backup, it serves as a temporary location for decompression before copying to the final destination. When restoring an incremental backup, it is where backups are combined before copying to the final destination. This location must have enough space to store the decompressed/combined backup. The default is <b>/tmp</b>.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>staging_location</b></p>
<p>Specifies whether <b>staging_path</b> is a local or remote path. Valid values are <b>local</b> and <b>remote</b>. The default is <b>local</b>.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>combine_mode</b></p>
<p>Specifies a copy mode for <b>pg_combinebackup</b> when combining incremental backups during a restore.</p>
<p>Options include:</p> <ul> <li><b>copy</b> (default): Use standard file copying when combining incremental backups.</li> <li><b>link</b>: Use hard links when combining incremental backups. Reconstruction of the synthetic backup might be faster (no file copying) and use less disk space.</li> <li><b>clone</b>: Use efficient file cloning (also known as “reflinks” on some systems) instead of copying files to the new data directory, which can result in near-instantaneous copying of the data files.</li> <li><b>copy-file-range</b>: Use the <b>copy_file_range</b> system call for efficient copying. On some file systems this gives results similar to <b>clone</b>, sharing physical disk blocks, while on others it may still copy blocks, but do so via an optimized path.</li>
</ul><p>Refer to the pg_combinebackup documentation &lt;https://www.postgresql.org/docs/current/app-pgcombinebackup.html&gt; for more details and restrictions of each mode.</p>
<p>Scope: Global / Server / Model.</p> <h3>Retention Policies</h3>
<p>These configuration options are related to how Barman manages retention policies of the backups.</p>
<p><b>last_backup_maximum_age</b></p>
<p>Defines the time frame within which the latest backup must fall. If the latest backup is older than this period, the barman check command will report an error. If left empty (default), the latest backup is always considered valid. The accepted format is <b>&quot;n {DAYS|WEEKS|MONTHS|HOURS}&quot;</b>, where <b>n</b> is an integer greater than zero.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>last_backup_minimum_size</b></p>
<p>Specifies the minimum acceptable size for the latest successful backup. If the latest backup is smaller than this size, the barman check command will report an error. If left empty (default), the latest backup is always considered valid. The accepted format is <b>&quot;n{k|Ki|M|Mi|G|Gi|T|Ti}&quot;</b> and case-sensitive, where <b>n</b> is an integer greater than zero, with an optional SI or IEC suffix. k stands for kilo with k = 1000, while Ki stands for kilobytes Ki = 1024. The rest of the options have the same reasoning for greater units of measure.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>retention_policy</b></p>
<p>Defines how long backups and WAL files should be retained. If this option is left blank, no retention policies will be applied. Options include redundancy and recovery window policies.</p> 
<pre>retention_policy = {REDUNDANCY value | RECOVERY WINDOW OF value {DAYS | WEEKS | MONTHS}}
</pre>
<ul> <li><b>retention_policy = REDUNDANCY 2</b> will keep only 2 backups in the backup catalog automatically deleting the older one as new backups are created. The number must be a positive integer.</li> <li><b>retention_policy = RECOVERY WINDOW OF 2 DAYS</b> will only keep backups needed to recover to any point in time in the last two days, automatically deleting backups that are older. The period number must be a positive integer, and the following options can be applied to it: <b>DAYS</b>, <b>WEEKS</b>, <b>MONTHS</b>.</li>
</ul><p>Scope: Global / Server / Model.</p>
<p><b>retention_policy_mode</b></p>
<p>Mode for enforcing retention policies. Currently only supports <b>auto</b>.</p>
<p>Scope: Global / Server / Model.</p>
<p><b>wal_retention_policy</b></p>
<p>Policy for retaining WAL files. Currently only <b>main</b> is available.</p>
<p>Scope: Global / Server / Model.</p> <h2>CONFIGURATION MODELS</h2>
<p>Configuration models provide a systematic approach to manage and apply configuration overrides for Postgres servers by organizing them under a specific <b>cluster</b> name.</p> <h3>Purpose</h3>
<p>The primary goal of a configuration model is to simplify the management of configuration settings for Postgres servers grouped by the same <b>cluster</b>. By using a model, you can apply a set of common configuration overrides, enhancing operational efficiency. They are especially beneficial in clustered environments, allowing you to create various configuration models that can be utilized during failover events.</p> <h3>Application</h3>
<p>The configurations defined in a model file can be applied to Postgres servers that share the same <b>cluster</b> name specified in the model. Consequently, any server utilizing that model can inherit these settings, promoting a consistent and adaptable configuration across all servers.</p> <h3>Usage</h3>
<p>Model options can only be defined within a model section, which is identified in the same way as a server section. It is important to ensure that there are no conflicts between the identifiers of server sections and model sections.</p>
<p>To apply a configuration model, execute the <b>barman config-switch SERVER_NAME MODEL_NAME</b>. This command facilitates the application of the model's overrides to the relevant Postgres server associated with the specified cluster name.</p>
<p>If you wish to remove the overrides, the deletion of the model configuration file alone will not have any effect, so you can do so by using the <b>--reset</b> argument with the command, as follows: <b>barman config-switch SERVER_NAME --reset</b>.</p>
<p><b>Note:</b></p> <p>The <b>config-switch</b> command will only succeed if model name exists and is associated with the same <b>cluster</b> as the server. Additionally, there can be only one active model at a time; if you execute the command multiple times with different models, only the overrides defined in the last model will be applied.</p><p>Not all options can be configured through models. Please review the scope of the available configurations to determine which settings apply to models.</p>
<h3>Benefits</h3> <ul> <li>Consistency: Ensures uniform configuration across multiple Postgres servers within a cluster.</li> <li>Efficiency: Simplifies configuration management by allowing centralized updates and overrides.</li> <li>Flexibility: Allows the use of multiple model files, providing the ability to define various sets of overrides as necessary.</li>
</ul><h2>Author</h2>
<p>EnterpriseDB</p> <h2>Copyright</h2>
<p>© Copyright EnterpriseDB UK Limited 2011-2025</p>
