---
title: "pg_autoctl(5)"
name: "pg_autoctl"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pg_autoctl/"
description: "pg_autoctl – pg_auto_failover Configuration"
---

<p>pg_autoctl – pg_auto_failover Configuration</p>
<p>Several defaults settings of pg_auto_failover can be reviewed and changed depending on the trade-offs you want to implement in your own production setup. The settings that you can change will have an impact of the following operations:</p> <dl> 
<dt>•</dt> 
<dd>Deciding when to promote the secondary <p>pg_auto_failover decides to implement a failover to the secondary node when it detects that the primary node is unhealthy. Changing the following settings will have an impact on when the pg_auto_failover monitor decides to promote the secondary PostgreSQL node:</p> </dd>
</dl> 
<pre>pgautofailover.health_check_max_retries
pgautofailover.health_check_period
pgautofailover.health_check_retry_delay
pgautofailover.health_check_timeout
pgautofailover.node_considered_unhealthy_timeout
</pre>
<dl> 
<dt>•</dt> 
<dd>Time taken to promote the secondary <p>At secondary promotion time, pg_auto_failover waits for the following timeout to make sure that all pending writes on the primary server made it to the secondary at shutdown time, thus preventing data loss.:</p> </dd>
</dl> 
<pre>pgautofailover.primary_demote_timeout
</pre>
<dl> 
<dt>•</dt> 
<dd>Preventing promotion of the secondary <p>pg_auto_failover implements a trade-off where data availability trumps service availability. When the primary node of a PostgreSQL service is detected unhealthy, the secondary is only promoted if it was known to be eligible at the moment when the primary is lost.</p> <p>In the case when <i>synchronous replication</i> was in use at the moment when the primary node is lost, then we know we can switch to the secondary safely, and the wal lag is 0 in that case.</p> <p>In the case when the secondary server had been detected unhealthy before, then the pg_auto_failover monitor switches it from the state SECONDARY to the state CATCHING-UP and promotion is prevented then.</p> <p>The following setting allows to still promote the secondary, allowing for a window of data loss:</p> </dd>
</dl> 
<pre>pgautofailover.promote_wal_log_threshold
</pre>
<h2>PG_AUTO_FAILOVER MONITOR</h2>
<p>The configuration for the behavior of the monitor happens in the PostgreSQL database where the extension has been deployed:</p> 
<pre>pg_auto_failover=&gt; select name, setting, unit, short_desc from pg_settings where name ~ 'pgautofailover.';
-[ RECORD 1 ]----------------------------------------------------------------------------------------------------
name       | pgautofailover.enable_sync_wal_log_threshold
setting    | 16777216
unit       |
short_desc | Don't enable synchronous replication until secondary xlog is within this many bytes of the primary's
-[ RECORD 2 ]----------------------------------------------------------------------------------------------------
name       | pgautofailover.health_check_max_retries
setting    | 2
unit       |
short_desc | Maximum number of re-tries before marking a node as failed.
-[ RECORD 3 ]----------------------------------------------------------------------------------------------------
name       | pgautofailover.health_check_period
setting    | 5000
unit       | ms
short_desc | Duration between each check (in milliseconds).
-[ RECORD 4 ]----------------------------------------------------------------------------------------------------
name       | pgautofailover.health_check_retry_delay
setting    | 2000
unit       | ms
short_desc | Delay between consecutive retries.
-[ RECORD 5 ]----------------------------------------------------------------------------------------------------
name       | pgautofailover.health_check_timeout
setting    | 5000
unit       | ms
short_desc | Connect timeout (in milliseconds).
-[ RECORD 6 ]----------------------------------------------------------------------------------------------------
name       | pgautofailover.node_considered_unhealthy_timeout
setting    | 20000
unit       | ms
short_desc | Mark node unhealthy if last ping was over this long ago
-[ RECORD 7 ]----------------------------------------------------------------------------------------------------
name       | pgautofailover.primary_demote_timeout
setting    | 30000
unit       | ms
short_desc | Give the primary this long to drain before promoting the secondary
-[ RECORD 8 ]----------------------------------------------------------------------------------------------------
name       | pgautofailover.promote_wal_log_threshold
setting    | 16777216
unit       |
short_desc | Don't promote secondary unless xlog is with this many bytes of the master
-[ RECORD 9 ]----------------------------------------------------------------------------------------------------
name       | pgautofailover.startup_grace_period
setting    | 10000
unit       | ms
short_desc | Wait for at least this much time after startup before initiating a failover.
</pre>
<p>You can edit the parameters as usual with PostgreSQL, either in the <b>postgresql.conf</b> file or using <b>ALTER DATABASE pg_auto_failover SET parameter =</b> <b>value;</b> commands, then issuing a reload.</p> <h2>PG_AUTO_FAILOVER KEEPER SERVICE</h2>
<p>For an introduction to the <b>pg_autoctl</b> commands relevant to the pg_auto_failover Keeper configuration, please see pg_autoctl config.</p>
<p>An example configuration file looks like the following:</p> 
<pre>[pg_autoctl]
role = keeper
monitor = postgres://autoctl_node@192.168.1.34:6000/pg_auto_failover
formation = default
group = 0
hostname = node1.db
nodekind = standalone
[postgresql]
pgdata = /data/pgsql/
pg_ctl = /usr/pgsql-10/bin/pg_ctl
dbname = postgres
host = /tmp
port = 5000
[replication]
slot = pgautofailover_standby
maximum_backup_rate = 100M
backup_directory = /data/backup/node1.db
[timeout]
network_partition_timeout = 20
postgresql_restart_failure_timeout = 20
postgresql_restart_failure_max_retries = 3
</pre>
<p>To output, edit and check entries of the configuration, the following commands are provided:</p> 
<pre>pg_autoctl config check [--pgdata &lt;pgdata&gt;]
pg_autoctl config get [--pgdata &lt;pgdata&gt;] section.option
pg_autoctl config set [--pgdata &lt;pgdata&gt;] section.option value
</pre>
<p>The <b>[postgresql]</b> section is discovered automatically by the <b>pg_autoctl</b> command and is not intended to be changed manually.</p>
<p><b>pg_autoctl.monitor</b></p>
<p>PostgreSQL service URL of the pg_auto_failover monitor, as given in the output of the <b>pg_autoctl show uri</b> command.</p>
<p><b>pg_autoctl.formation</b></p>
<p>A single pg_auto_failover monitor may handle several postgres formations. The default formation name <i>default</i> is usually fine.</p>
<p><b>pg_autoctl.group</b></p>
<p>This information is retrieved by the pg_auto_failover keeper when registering a node to the monitor, and should not be changed afterwards. Use at your own risk.</p>
<p><b>pg_autoctl.hostname</b></p>
<p>Node <i>hostname</i> used by all the other nodes in the cluster to contact this node. In particular, if this node is a primary then its standby uses that address to setup streaming replication.</p>
<p><b>replication.slot</b></p>
<p>Name of the PostgreSQL replication slot used in the streaming replication setup automatically deployed by pg_auto_failover. Replication slots can't be renamed in PostgreSQL.</p>
<p><b>replication.maximum_backup_rate</b></p>
<p>When pg_auto_failover (re-)builds a standby node using the <b>pg_basebackup</b> command, this parameter is given to <b>pg_basebackup</b> to throttle the network bandwidth used. Defaults to 100Mbps.</p>
<p><b>replication.backup_directory</b></p>
<p>When pg_auto_failover (re-)builds a standby node using the <b>pg_basebackup</b> command, this parameter is the target directory where to copy the bits from the primary server. When the copy has been successful, then the directory is renamed to <b>postgresql.pgdata</b>.</p>
<p>The default value is computed from <b>${PGDATA}/../backup/${hostname}</b> and can be set to any value of your preference. Remember that the directory renaming is an atomic operation only when both the source and the target of the copy are in the same filesystem, at least in Unix systems.</p>
<p><b>timeout</b></p>
<p>This section allows to setup the behavior of the pg_auto_failover keeper in interesting scenarios.</p>
<p><b>timeout.network_partition_timeout</b></p>
<p>Timeout in seconds before we consider failure to communicate with other nodes indicates a network partition. This check is only done on a PRIMARY server, so other nodes mean both the monitor and the standby.</p>
<p>When a PRIMARY node is detected to be on the losing side of a network partition, the pg_auto_failover keeper enters the DEMOTE state and stops the PostgreSQL instance in order to protect against split brain situations.</p>
<p>The default is 20s.</p>
<p><b>timeout.postgresql_restart_failure_timeout</b></p>
<p><b>timeout.postgresql_restart_failure_max_retries</b></p>
<p>When PostgreSQL is not running, the first thing the pg_auto_failover keeper does is try to restart it. In case of a transient failure (e.g. file system is full, or other dynamic OS resource constraint), the best course of action is to try again for a little while before reaching out to the monitor and ask for a failover.</p>
<p>The pg_auto_failover keeper tries to restart PostgreSQL <b>timeout.postgresql_restart_failure_max_retries</b> times in a row (default 3) or up to <b>timeout.postgresql_restart_failure_timeout</b> (defaults 20s) since it detected that PostgreSQL is not running, whichever comes first.</p> <h2>Author</h2>
<p>Microsoft</p> <h2>Copyright</h2>
<p>Copyright (c) Microsoft Corporation. All rights reserved.</p>
