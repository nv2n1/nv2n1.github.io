---
title: "ocf_heartbeat_pgsql(7)"
name: "ocf_heartbeat_pgsql"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_pgsql/"
description: "ocf_heartbeat_pgsql – Manages a PostgreSQL database instance"
---

<p>ocf_heartbeat_pgsql – Manages a PostgreSQL database instance</p> <h2>SYNOPSIS</h2>
<pre><code>pgsql [start | stop | status | monitor | promote | demote | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for PostgreSQL. It manages a PostgreSQL as an HA resource.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>pgctl</b></p>
<p>Path to pg_ctl command.</p><p>(optional, string, default &quot;/usr/bin/pg_ctl&quot;)</p> <p><b>start_opt</b></p>
<p>Start options (-o start_opt in pg_ctl). &quot;-i -p 5432&quot; for example.</p><p>(optional, string, no default)</p> <p><b>ctl_opt</b></p>
<p>Additional pg_ctl options (-w, -W etc..).</p><p>(optional, string, no default)</p> <p><b>psql</b></p>
<p>Path to psql command.</p><p>(optional, string, default &quot;/usr/bin/psql&quot;)</p> <p><b>pgdata</b></p>
<p>Path to PostgreSQL data directory.</p><p>(optional, string, default &quot;/var/lib/pgsql/data&quot;)</p> <p><b>pgdba</b></p>
<p>User that owns PostgreSQL.</p><p>(optional, string, default &quot;postgres&quot;)</p> <p><b>pghost</b></p>
<p>Hostname/IP address where PostgreSQL is listening</p><p>(optional, string, no default)</p> <p><b>pgport</b></p>
<p>Port where PostgreSQL is listening</p><p>(optional, integer, default 5432)</p> <p><b>pglibs</b></p>
<p>Custom location of the Postgres libraries. If not set, the standard location will be used.</p><p>(optional, string, default &quot;/usr/lib&quot;)</p> <p><b>monitor_user</b></p>
<p>PostgreSQL user that pgsql RA will use for monitor operations. If it's not set pgdba user will be used.</p><p>(optional, string, no default)</p> <p><b>monitor_password</b></p>
<p>Password for monitor user.</p><p>(optional, string, no default)</p> <p><b>monitor_sql</b></p>
<p>SQL script that will be used for monitor operations.</p><p>(optional, string, default &quot;select now();&quot;)</p> <p><b>config</b></p>
<p>Path to the PostgreSQL configuration file for the instance.</p><p>(optional, string, default &quot;/var/lib/pgsql/data/postgresql.conf&quot;)</p> <p><b>pgdb</b></p>
<p>Database that will be used for monitoring.</p><p>(optional, string, default &quot;template1&quot;)</p> <p><b>logfile</b></p>
<p>Path to PostgreSQL server log output file.</p><p>(optional, string, default &quot;/dev/null&quot;)</p> <p><b>socketdir</b></p>
<p>Unix socket directory for PostgreSQL.</p><p>If you use PostgreSQL 9.3 or higher and define unix_socket_directories in the postgresql.conf, then you must set socketdir to determine which directory is used for psql command.</p>
<p>(optional, string, no default)</p> <p><b>stop_escalate</b></p>
<p>Number of seconds to wait for stop (using -m fast) before resorting to -m immediate</p><p>(optional, integer, default 90)</p> <p><b>rep_mode</b></p>
<p>Replication mode may be set to &quot;async&quot; or &quot;sync&quot; or &quot;slave&quot;. They require PostgreSQL 9.1 or later. Once set, &quot;async&quot; and &quot;sync&quot; require node_list, master_ip, and restore_command parameters,as well as configuring PostgreSQL for replication (in postgresql.conf and pg_hba.conf).</p><p>&quot;slave&quot; means that RA only makes recovery.conf before starting to connect to primary which is running somewhere. It doesn't need master/slave setting. It requires master_ip restore_command parameters.</p>
<p>(optional, string, default &quot;none&quot;)</p> <p><b>node_list</b></p>
<p>All node names. Please separate each node name with a space. This is optional for replication. Defaults to all nodes in the cluster</p><p>(optional, string, no default)</p> <p><b>restore_command</b></p>
<p>restore_command for recovery.conf. This is required for replication.</p><p>(optional, string, no default)</p> <p><b>archive_cleanup_command</b></p>
<p>archive_cleanup_command for recovery.conf. This is used for replication and is optional.</p><p>(optional, string, no default)</p> <p><b>recovery_end_command</b></p>
<p>recovery_end_command for recovery.conf. This is used for replication and is optional.</p><p>(optional, string, no default)</p> <p><b>master_ip</b></p>
<p>Master's floating IP address to be connected from hot standby. This parameter is used for &quot;primary_conninfo&quot; in recovery.conf. This is required for replication.</p><p>(optional, string, no default)</p> <p><b>repuser</b></p>
<p>User used to connect to the master server. This parameter is used for &quot;primary_conninfo&quot; in recovery.conf. This is required for replication.</p><p>(optional, string, default &quot;postgres&quot;)</p> <p><b>primary_conninfo_opt</b></p>
<p>primary_conninfo options of recovery.conf except host, port, user and application_name. This is optional for replication.</p><p>(optional, string, no default)</p> <p><b>restart_on_promote</b></p>
<p>If this is true, RA deletes recovery.conf and restarts PostgreSQL on promote to keep Timeline ID. It probably makes fail-over slower. It's recommended to set on-fail of promote up as fence. This is optional for replication.</p><p>(optional, boolean, default false)</p> <p><b>replication_slot_name</b></p>
<p>Set this option when using replication slots. Can only use lower case letters, numbers and underscore for replication_slot_name.</p><p>The replication slots would be created for each node, with the name adding the node name as postfix. For example, replication_slot_name is &quot;sample&quot; and 2 slaves which are &quot;node1&quot; and &quot;node2&quot; connect to their slots, the slots names are &quot;sample_node1&quot; and &quot;sample_node2&quot;. If the node name contains a upper case letter, hyphen and dot, those characters will be converted to a lower case letter or an underscore. For example, Node-1.example.com to node_1_example_com.</p>
<p>pgsql RA doesn't monitor and delete the replication slot. When the slave node has been disconnected in failure or the like, execute one of the following manually. Otherwise it may eventually cause a disk full because the master node will continue to accumulate the unsent WAL. 1. recover and reconnect the slave node to the master node as soon as possible. 2. delete the slot on the master node by following psql command. $ select pg_drop_replication_slot('replication_slot_name');</p>
<p>(optional, string, no default)</p> <p><b>tmpdir</b></p>
<p>Path to temporary directory. This is optional for replication.</p><p>(optional, string, default &quot;/var/lib/pgsql/tmp&quot;)</p> <p><b>xlog_check_count</b></p>
<p>Number of checks of xlog on monitor before promote. This is optional for replication.</p><p>Note: For backward compatibility, the terms are unified with PostgreSQL 9. If you are using PostgreSQL 10 or later, replace &quot;xlog&quot; with &quot;wal&quot;. Likewise, replacing &quot;location&quot; with &quot;lsn&quot;.</p>
<p>(optional, integer, default 3)</p> <p><b>crm_attr_timeout</b></p>
<p>The timeout of crm_attribute forever update command. Default value is 5 seconds. This is optional for replication.</p><p>(optional, integer, default 5)</p> <p><b>stop_escalate_in_slave</b></p>
<p>Number of seconds to wait for stop (using -m fast) before resorting to -m immediate in slave state. This is optional for replication.</p><p>(optional, integer, default 90)</p> <p><b>check_wal_receiver</b></p>
<p>If this is true, RA checks wal_receiver process on monitor and notifies its status using &quot;(resource name)-receiver-status&quot; attribute. It's useful for checking whether PostgreSQL (hot standby) connects to primary. The attribute shows status as &quot;normal&quot; or &quot;normal (master)&quot; or &quot;ERROR&quot;. Note that if you configure PostgreSQL as master/slave resource, then wal receiver is not running in the master and the attribute shows status as &quot;normal (master)&quot; consistently because it is normal status.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 120s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 120s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 60s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 30s.</p>
<p><b>monitor (Promoted role)</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 29s.</p>
<p><b>promote</b></p>
<p>Promotes the resource to the Master role. Suggested minimum timeout: 120s.</p>
<p><b>demote</b></p>
<p>Demotes the resource to the Slave role. Suggested minimum timeout: 120s.</p>
<p><b>notify</b></p>
<p>Suggested minimum timeout: 90s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>methods</b></p>
<p>Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a pgsql resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_pgsql ocf:heartbeat:pgsql \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;30s&quot; \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;29s&quot; role=&quot;Promoted&quot; </pre>  <pre>ms ms_pgsql p_pgsql \
  meta notify=&quot;true&quot; interleave=&quot;true&quot;</pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a pgsql resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_pgsql ocf:heartbeat:pgsql \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;30s&quot; \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;29s&quot; role=&quot;Promoted&quot; promotable</pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
