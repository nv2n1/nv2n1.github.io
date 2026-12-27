---
title: "ocf_heartbeat_portblock(7)"
name: "ocf_heartbeat_portblock"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_portblock/"
description: "ocf_heartbeat_portblock – Blocks and unblocks access to TCP and UDP ports"
---

<p>ocf_heartbeat_portblock – Blocks and unblocks access to TCP and UDP ports</p> <h2>SYNOPSIS</h2>
<pre><code>portblock [start | stop | status | monitor | promote | demote | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for portblock. It is used to block ports using nftables or iptables. In addition, it may allow for faster TCP reconnects for clients on failover. Use that if there are long lived TCP connections to an HA service. This feature is enabled by setting the tickle_dir parameter and only in concert with action set to unblock. Note that the tickle ACK function is new as of version 3.0.2 and hasn't yet seen widespread use.</p>
<p>In Promotable mode, the promote action unblocks the port(s) on the Promoted node and blocks the port(s) on the Unpromoted node(s) when action=unblock, and vice versa when action=block.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>firewall</b></p>
<p>Firewall to use, e.g. auto (default), nft, or iptables.</p><p>(optional, string, default &quot;auto&quot;)</p> <p><b>protocol</b></p>
<p>The protocol used to be blocked/unblocked.</p><p>(required, string, no default)</p> <p><b>portno</b></p>
<p>The port number used to be blocked/unblocked.</p><p>(required, string, no default)</p> <p><b>action</b></p>
<p>The action (block/unblock) to be done on the protocol::portno.</p><p>In Promotable mode it is the action for the promote action, and the opposite action will be used for the start and demote actions.</p>
<p>(required, string, no default)</p> <p><b>method</b></p>
<p>Block method: drop: Use DROP rule. reject: Use REJECT rule w/conntrack to clear connections when blocking.</p><p>(optional, string, default &quot;drop&quot;)</p> <p><b>status_check</b></p>
<p>Status check: rule: Check rule. pseudo: Check pseudo status when rule is absent.</p><p>(optional, string, default &quot;pseudo&quot;)</p> <p><b>reset_local_on_unblock_stop</b></p>
<p>If for some reason the long lived server side TCP sessions won't be cleaned up by a reconfiguration/flush/stop of whatever services this portblock protects, they would linger in the connection table, even after the IP is gone and services have been switched over to another node.</p><p>An example would be the default NFS kernel server.</p>
<p>These &quot;known&quot; connections may seriously confuse and delay a later switchback.</p>
<p>Enabling this option will cause this agent to try to get rid of these connections by injecting a temporary iptables rule to TCP-reset outgoing packets from the blocked ports, and additionally tickle them locally, just before it starts to DROP incoming packets on &quot;unblock stop&quot;.</p>
<p>(optional, boolean, default false)</p> <p><b>ip</b></p>
<p>The IP address used to be blocked/unblocked.</p><p>(optional, string, default &quot;0.0.0.0/0&quot;)</p> <p><b>tickle_dir</b></p>
<p>The shared or local directory (_must_ be absolute path) which stores the established TCP connections.</p><p>(optional, string, no default)</p> <p><b>sync_script</b></p>
<p>If the tickle_dir is a local directory, then the TCP connection state file has to be replicated to other nodes in the cluster. It can be csync2 (default), some wrapper of rsync, or whatever. It takes the file name as a single argument. For csync2, set it to &quot;csync2 -xv&quot;.</p><p>(optional, string, no default)</p> <p><b>direction</b></p>
<p>Whether to block incoming or outgoing traffic. Can be either &quot;in&quot;, &quot;out&quot;, or &quot;both&quot;. If &quot;in&quot; is used, the incoming ports are blocked on the INPUT chain. If &quot;out&quot; is used, the outgoing ports are blocked on the OUTPUT chain. If &quot;both&quot; is used, both the incoming and outgoing ports are blocked.</p><p>(optional, string, default &quot;in&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>promote</b></p>
<p>Promotes the resource to the Master role. Suggested minimum timeout: 10s.</p>
<p><b>demote</b></p>
<p>Demotes the resource to the Slave role. Suggested minimum timeout: 10s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>monitor (Promoted role)</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 10s. Suggested interval: 9s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a portblock resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_portblock ocf:heartbeat:portblock \
  params \
    protocol=<i>string</i> \
    portno=<i>string</i> \
    action=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;10s&quot; \
  op monitor depth=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;9s&quot; role=&quot;Promoted&quot; </pre>  <pre>ms ms_portblock p_portblock \
  meta notify=&quot;true&quot; interleave=&quot;true&quot;</pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a portblock resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_portblock ocf:heartbeat:portblock \
  protocol=<i>string</i> \
  portno=<i>string</i> \
  action=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;10s&quot; \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;9s&quot; role=&quot;Promoted&quot; promotable</pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
