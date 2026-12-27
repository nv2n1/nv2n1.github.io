---
title: "ocf_heartbeat_mysql(7)"
name: "ocf_heartbeat_mysql"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_mysql/"
description: "ocf_heartbeat_mysql – Manages a MySQL database instance"
---

<p>ocf_heartbeat_mysql – Manages a MySQL database instance</p> <h2>SYNOPSIS</h2>
<pre><code>mysql [start | stop | status | monitor | promote | demote | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for MySQL. May manage a standalone MySQL database, a clone set with externally managed replication, or a complete master/slave replication setup. Note, when master/slave replication is in use, the resource must be setup to use notifications. Set 'notify=true' in the metadata attributes when defining a MySQL master/slave instance.</p>
<p>While managing replication, the default behavior is to use uname -n values in the change master to command. Other IPs can be specified manually by adding a node attribute ${INSTANCE_ATTR_NAME}_mysql_master_IP giving the IP to use for replication. For example, if the mysql primitive you are using is p_mysql, the attribute to set will be p_mysql_mysql_master_IP.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binary</b></p>
<p>Location of the MySQL server binary</p><p>(optional, string, default &quot;/usr/bin/mysqld_safe&quot;)</p> <p><b>client_binary</b></p>
<p>Location of the MySQL client binary</p><p>(optional, string, default &quot;mysql&quot;)</p> <p><b>config</b></p>
<p>Configuration file</p><p>(optional, string, default &quot;/etc/mysql/my.cnf&quot;)</p> <p><b>datadir</b></p>
<p>Directory containing databases</p><p>(optional, string, default &quot;/var/lib/mysql&quot;)</p> <p><b>user</b></p>
<p>User running MySQL daemon</p><p>(optional, string, default &quot;mysql&quot;)</p> <p><b>group</b></p>
<p>Group running MySQL daemon (for logfile and directory permissions)</p><p>(optional, string, default &quot;mysql&quot;)</p> <p><b>log</b></p>
<p>The logfile to be used for mysqld.</p><p>(optional, string, default &quot;/var/log/mysql/error.log&quot;)</p> <p><b>pid</b></p>
<p>The pidfile to be used for mysqld.</p><p>(optional, string, default &quot;/var/run/mysqld/mysqld.pid&quot;)</p> <p><b>socket</b></p>
<p>The socket to be used for mysqld.</p><p>(optional, string, default &quot;/var/run/mysqld/mysqld.sock&quot;)</p> <p><b>test_table</b></p>
<p>Table to be tested in monitor statement (in database.table notation)</p><p>(optional, string, default &quot;mysql.user&quot;)</p> <p><b>test_user</b></p>
<p>MySQL test user, must have select privilege on test_table</p><p>(optional, string, default &quot;root&quot;)</p> <p><b>test_passwd</b></p>
<p>MySQL test user password</p><p>(optional, string, no default)</p> <p><b>enable_creation</b></p>
<p>If the MySQL database does not exist, it will be created</p><p>(optional, boolean, default 0)</p> <p><b>additional_parameters</b></p>
<p>Additional parameters which are passed to the mysqld on startup. (e.g. --skip-external-locking or --skip-grant-tables)</p><p>(optional, string, no default)</p> <p><b>replication_user</b></p>
<p>MySQL replication user. This user is used for starting and stopping MySQL replication, for setting and resetting the master host, and for setting and unsetting read-only mode. Because of that, this user must have SUPER, REPLICATION SLAVE, REPLICATION CLIENT, PROCESS and RELOAD privileges on all nodes within the cluster. Mandatory if you define a master-slave resource.</p><p>(optional, string, default &quot;root&quot;)</p> <p><b>replication_passwd</b></p>
<p>MySQL replication password. Used for replication client and slave. Mandatory if you define a master-slave resource.</p><p>(optional, string, no default)</p> <p><b>replication_port</b></p>
<p>The port on which the Master MySQL instance is listening.</p><p>(optional, string, default &quot;3306&quot;)</p> <p><b>replication_require_ssl</b></p>
<p>Enables SSL connection to local MySQL service for replication user. i.e. if REQUIRE SSL for replication user in MySQL set, this should be set to &quot;true&quot;.</p><p>(optional, string, default &quot;false&quot;)</p> <p><b>replication_master_ssl_ca</b></p>
<p>The SSL CA certificate to be used for replication over SSL.</p><p>(optional, string, no default)</p> <p><b>replication_master_ssl_cert</b></p>
<p>The SSL CA certificate to be used for replication over SSL.</p><p>(optional, string, no default)</p> <p><b>replication_master_ssl_key</b></p>
<p>The SSL certificate key to be used for replication over SSL.</p><p>(optional, string, no default)</p> <p><b>max_slave_lag</b></p>
<p>The maximum number of seconds a replication slave is allowed to lag behind its master. Do not set this to zero. What the cluster manager does in case a slave exceeds this maximum lag is determined by the evict_outdated_slaves parameter.</p><p>(optional, integer, default 3600)</p> <p><b>evict_outdated_slaves</b></p>
<p>If set to true, any slave which is more than max_slave_lag seconds behind the master has its MySQL instance shut down. If this parameter is set to false in a primitive or clone resource, it is simply ignored. If set to false in a master/slave resource, then exceeding the maximum slave lag will merely push down the master preference so the lagging slave is never promoted to the new master.</p><p>(optional, boolean, default false)</p> <p><b>reader_attribute</b></p>
<p>An attribute that the RA can manage to specify whether a node can be read from. This node attribute will be 1 if it's fine to read from the node, and 0 otherwise (for example, when a slave has lagged too far behind the master).</p><p>A typical example for the use of this attribute would be to tie a set of IP addresses to MySQL slaves that can be read from.</p>
<p>This parameter is only meaningful in master/slave set configurations.</p>
<p>(unique, optional, string, default &quot;readable&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 120s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 120s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 60s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 20s.</p>
<p><b>monitor (Promoted role)</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>promote</b></p>
<p>Promotes the resource to the Master role. Suggested minimum timeout: 120s.</p>
<p><b>demote</b></p>
<p>Demotes the resource to the Slave role. Suggested minimum timeout: 120s.</p>
<p><b>notify</b></p>
<p>Suggested minimum timeout: 90s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a mysql resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_mysql ocf:heartbeat:mysql \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;20s&quot; \
  op monitor role=&quot;Promoted&quot; depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre>  <pre>ms ms_mysql p_mysql \
  meta notify=&quot;true&quot; interleave=&quot;true&quot;</pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a mysql resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_mysql ocf:heartbeat:mysql \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;20s&quot; \
  op monitor role=&quot;Promoted&quot; OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; promotable</pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
