---
title: "ocf_heartbeat_redis(7)"
name: "ocf_heartbeat_redis"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_redis/"
description: "ocf_heartbeat_redis – Redis server"
---

<p>ocf_heartbeat_redis – Redis server</p> <h2>SYNOPSIS</h2>
<pre><code>redis [start | stop | status | monitor | promote | demote | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource agent script for redis server.</p>
<p>This resource fully supports master/slave replication. The master preference of a node is determined by the 'slave_priority' parameter of the redis config. When taking the resource from 'unmanaged' to 'managed', the currently active master will be given a priority of 1000 (plus 1 for each active connection). The default 'slave_priority' is 100, so the master will stay master. For a slave to become master after converting the resource to managed, set a slave_priority greater than 1000.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>bin</b></p>
<p>Path to `redis-server`</p><p>(optional, string, default &quot;/usr/bin/redis-server&quot;)</p> <p><b>client_bin</b></p>
<p>Path to `redis-cli`</p><p>(optional, string, default &quot;/usr/bin/redis-cli&quot;)</p> <p><b>config</b></p>
<p>Path to 'redis.conf'</p><p>(unique, optional, string, default &quot;/etc/redis/redis.conf&quot;)</p> <p><b>user</b></p>
<p>User to run redis as</p><p>(optional, string, default &quot;redis&quot;)</p> <p><b>rundir</b></p>
<p>Directory to store socket and pid file in</p><p>(unique, optional, string, default &quot;/var/run/redis&quot;)</p> <p><b>pidfile_name</b></p>
<p>The filename to use for the pidfile. Will be created in the rundir. Should only be a basename, not a full path.</p><p>(optional, string, default &quot;redis-server.pid&quot;)</p> <p><b>socket_name</b></p>
<p>The filename to use for the socket. Will be crated in the rundir. Should only be a basename, not a full path.</p><p>(optional, string, default &quot;redis.sock&quot;)</p> <p><b>port</b></p>
<p>Port for replication client to connect to on remote server</p><p>(optional, string, default &quot;6379&quot;)</p> <p><b>tunnel_host</b></p>
<p>When replication traffic is tunnelled, this is the host to target to forward outgoing traffic to the redis master. The resource agent configures the redis slave to target the master via tunnel_host:tunnel_port.</p><p>Note that in order to enable replication traffic tunneling, parameter {tunnel_port_map} must be populated.</p>
<p>(optional, string, default &quot;127.0.0.1&quot;)</p> <p><b>tunnel_port_map</b></p>
<p>A mapping of pacemaker node names to redis port number.</p><p>To be used when redis servers need to tunnel replication traffic. On every node where the redis resource is running, the redis server listens to a different port. Each redis server can access its peers for replication traffic via a tunnel accessible at {tunnel_host}:port.</p>
<p>The mapping the form of: pcmk1-name:port-for-redis1;pcmk2-name:port-for-redis2;pcmk3-name:port-for-redis3</p>
<p>where the redis resource started on node pcmk1-name would listen on port port-for-redis1</p>
<p>(optional, string, no default)</p> <p><b>wait_last_known_master</b></p>
<p>During redis cluster bootstrap, wait for the last known master to be promoted before allowing any other instances in the cluster to be promoted. This lessens the risk of data loss when persistent data is in use.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 120s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 120s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 60s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 60s. Suggested interval: 45s.</p>
<p><b>monitor (Promoted role)</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 60s. Suggested interval: 20s.</p>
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
<p>The following is an example configuration for a redis resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_redis ocf:heartbeat:redis \
  op monitor depth=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;45s&quot; \
  op monitor role=&quot;Promoted&quot; depth=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;20s&quot; </pre>  <pre>ms ms_redis p_redis \
  meta notify=&quot;true&quot; interleave=&quot;true&quot;</pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a redis resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_redis ocf:heartbeat:redis \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;45s&quot; \
  op monitor role=&quot;Promoted&quot; OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;20s&quot; promotable</pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
