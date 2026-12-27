---
title: "ocf_heartbeat_rabbitmq-server-ha(7)"
name: "ocf_heartbeat_rabbitmq-server-ha"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_rabbitmq-server-ha/"
description: "ocf_heartbeat_rabbitmq-server-ha – Resource agent for RabbitMQ HA cluster"
---

<p>ocf_heartbeat_rabbitmq-server-ha – Resource agent for RabbitMQ HA cluster</p> <h2>SYNOPSIS</h2>
<pre><code>rabbitmq-server-ha [start | stop | status | monitor | promote | demote | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource agent for RabbitMQ promotes a node, then cluster nodes can join it</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binary</b></p>
<p>RabbitMQ binary</p><p>(optional, string, default &quot;/usr/sbin/rabbitmq-server&quot;)</p> <p><b>ctl</b></p>
<p>rabbitctl binary</p><p>(optional, string, default &quot;/usr/sbin/rabbitmqctl&quot;)</p> <p><b>pid_file</b></p>
<p>RabbitMQ PID file</p><p>(optional, string, default &quot;/var/run/rabbitmq/pid&quot;)</p> <p><b>log_dir</b></p>
<p>RabbitMQ log directory</p><p>(optional, string, default &quot;/var/log/rabbitmq&quot;)</p> <p><b>username</b></p>
<p>RabbitMQ user name</p><p>(optional, string, default &quot;rabbitmq&quot;)</p> <p><b>groupname</b></p>
<p>RabbitMQ group name</p><p>(optional, string, default &quot;rabbitmq&quot;)</p> <p><b>admin_user</b></p>
<p>RabbitMQ default admin user for API</p><p>(optional, string, default &quot;guest&quot;)</p> <p><b>admin_password</b></p>
<p>RabbitMQ default admin user password for API</p><p>(optional, string, default &quot;guest&quot;)</p> <p><b>definitions_dump_file</b></p>
<p>RabbitMQ default definitions dump file</p><p>(optional, string, default &quot;/etc/rabbitmq/definitions&quot;)</p> <p><b>command_timeout</b></p>
<p>Timeout command arguments for issued commands termination (value is auto evaluated)</p><p>(optional, string, no default)</p> <p><b>start_time</b></p>
<p>Timeout for start rabbitmq server</p><p>(optional, string, default &quot;7&quot;)</p> <p><b>stop_time</b></p>
<p>Timeout for stopping rabbitmq server</p><p>(optional, string, default &quot;7&quot;)</p> <p><b>debug</b></p>
<p>The debug flag for agent (/usr/sbin/rabbitmq-server) instance. In the /tmp/ directory will be created rmq-* files for log some operations and ENV values inside OCF-script.</p><p>(optional, boolean, default false)</p> <p><b>mnesia_base</b></p>
<p>Base directory for storing Mnesia files</p><p>(optional, boolean, default /var/lib/rabbitmq/mnesia)</p> <p><b>mnesia_schema_base</b></p>
<p>Parent directory for Mnesia schema directory</p><p>(optional, string, default &quot;/var/lib/rabbitmq&quot;)</p> <p><b>host_ip</b></p>
<p>/usr/sbin/rabbitmq-server should listen on this IP address</p><p>(optional, boolean, default 127.0.0.1)</p> <p><b>node_port</b></p>
<p>/usr/sbin/rabbitmq-server should listen on this port</p><p>(optional, boolean, default 5672)</p> <p><b>default_vhost</b></p>
<p>Default virtual host used for monitoring if a node is fully synchronized with the rest of the cluster. In normal operation, the resource agent will wait for queues from this virtual host on this node to be synchronized elsewhere before stopping RabbitMQ. This also means queues in other virtual hosts may not be fully synchronized on stop operations.</p><p>(optional, string, default &quot;/&quot;)</p> <p><b>erlang_cookie</b></p>
<p>Erlang cookie for clustering. If specified, will be updated at the mnesia reset</p><p>(optional, boolean, default false)</p> <p><b>erlang_cookie_file</b></p>
<p>Erlang cookie file path where the cookie will be put, if requested</p><p>(optional, boolean, default /var/lib/rabbitmq/.erlang.cookie)</p> <p><b>use_fqdn</b></p>
<p>Either to use FQDN or a shortname for the rabbitmq node</p><p>(optional, boolean, default false)</p> <p><b>fqdn_prefix</b></p>
<p>Optional FQDN prefix for RabbitMQ nodes in cluster. FQDN prefix can be specified to host multiple RabbitMQ instances on a node or in case of RabbitMQ running in dedicated network/interface.</p><p>(optional, string, no default)</p> <p><b>max_rabbitmqctl_timeouts</b></p>
<p>If during monitor call rabbitmqctl times out, the timeout is ignored unless it is Nth timeout in a row. Here N is the value of the current parameter. If too many timeouts happen in a raw, the monitor call will return with error.</p><p>(optional, string, default &quot;3&quot;)</p> <p><b>policy_file</b></p>
<p>A path to the shell script to setup RabbitMQ policies</p><p>(optional, string, default &quot;/usr/local/sbin/set_rabbitmq_policy&quot;)</p> <p><b>rmq_feature_health_check</b></p>
<p>Since rabbit 3.6.4 list_queues/list_channels-based monitoring should be replaced with &quot;node_health_check&quot; command, as it creates no network load at all.</p><p>(optional, boolean, default true)</p> <p><b>rmq_feature_local_list_queues</b></p>
<p>For rabbit version that implements --local flag for list_queues, this can greatly reduce network overhead in cases when node is stopped/demoted.</p><p>(optional, boolean, default true)</p> <p><b>limit_nofile</b></p>
<p>Soft and hard limit for NOFILE</p><p>(optional, string, default &quot;65535&quot;)</p> <p><b>avoid_using_iptables</b></p>
<p>When set to true the iptables calls to block client access become noops. This is useful when we run inside containers.</p><p>(optional, boolean, default false)</p> <p><b>allowed_cluster_nodes</b></p>
<p>When set to anything other than the empty string it must container the list of cluster node names, separated by spaces, where the rabbitmq resource is allowed to run. Tis is needed when rabbitmq is running on a subset of nodes part of a larger cluster. The default (&quot;&quot;) is to assume that all nodes part of the cluster will run the rabbitmq resource.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 5s.</p>
<p><b>monitor (Promoted role)</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 3s.</p>
<p><b>promote</b></p>
<p>Promotes the resource to the Master role. Suggested minimum timeout: 30s.</p>
<p><b>demote</b></p>
<p>Demotes the resource to the Slave role. Suggested minimum timeout: 30s.</p>
<p><b>notify</b></p>
<p>Suggested minimum timeout: 20s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a rabbitmq-server-ha resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_rabbitmq-server-ha ocf:heartbeat:rabbitmq-server-ha \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;5s&quot; \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;3s&quot; role=&quot;Promoted&quot; </pre>  <pre>ms ms_rabbitmq-server-ha p_rabbitmq-server-ha \
  meta notify=&quot;true&quot; interleave=&quot;true&quot;</pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a rabbitmq-server-ha resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_rabbitmq-server-ha ocf:heartbeat:rabbitmq-server-ha \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;5s&quot; \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;3s&quot; role=&quot;Promoted&quot; promotable</pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
