---
title: "saunafs-uraft.cfg(5)"
name: "saunafs-uraft-cfg"
section: "5"
letter: "s"
url: "/docs/linux/man/5-saunafs-uraft-cfg/"
description: "saunafs-uraft.cfg – main configuration file for saunafs-uraft"
---

<p>saunafs-uraft.cfg – main configuration file for saunafs-uraft</p> <h2>DESCRIPTION</h2>
<p>The file <b>saunafs-uraft.cfg</b> contains configuration of SaunaFS HA suite.</p>
<p>This configuration is consumed by:</p>

<p>•<b>saunafs-uraft</b> (the daemon): election parameters, status port, timeouts.</p>

<p>•<b>saunafs-uraft-helper</b> (the helper script): floating IP network details and local sfsmaster management.</p> <h2>SYNTAX</h2>
<p>Syntax is:</p>
<p><i>OPTION</i> <b>=</b> <i>VALUE</i></p>
<p>Lines starting with <b>#</b> character are ignored.</p> <h2>OPTIONS</h2>
<p>Configuration options:</p>
<p><b>URAFT_NODE_ADDRESS</b></p>
<p>Contains an IP address or hostname of uraft node, possibly with port.
<br/>
This option should be specified multiple times in order to contain information on <b>every</b> node in the cluster.</p>
<p>Example: <br/> URAFT_NODE_ADDRESS = node1:9427 <br/> URAFT_NODE_ADDRESS = node2 <br/> URAFT_NODE_ADDRESS = 192.168.0.1:9427</p>
<p><b>URAFT_ID</b></p>
<p>This option is strictly connected with the ones above.</p>
<p>It identifies on which node this uraft instance runs on. <br/> Node numbers start from 0 and have the same order as URAFT_NODE_ADDRESS entries.</p>
<p>For example, if this configuration resides on node with hostname <i>node2</i>, its URAFT_ID should be set to 1.</p>
<p><b>LOCAL_MASTER_ADDRESS</b></p>
<p>Specifies an address of local SaunaFS master server (default: localhost).</p>
<p><b>LOCAL_MASTER_MATOCL_PORT</b></p>
<p>Specifies a client port of local SaunaFS master server (default: 9421).</p>
<p><b>URAFT_PORT</b></p>
<p>UDP port used for uRaft peer-to-peer messages. This port must be reachable between all voting nodes. (default: 9427).</p>
<p><b>URAFT_STATUS_PORT</b></p>
<p>TCP port for the uRaft status endpoint. This endpoint is useful for debugging and automated tests. (default: 9428).</p>
<p><b>URAFT_FLOATING_IP</b></p>
<p>Floating IP to be used as an active master.</p>
<p><b>URAFT_FLOATING_NETMASK</b></p>
<p>Network mask matching floating IP configuration.</p>
<p><b>URAFT_FLOATING_IFACE</b></p>
<p>Network interface where floating IP should be managed (example: eth0).
<br/>
Important: If the network interface used for the floating IP becomes unavailable, the failover
<br/>
mechanism will not restore it. As a result, the floating IP cannot be recovered, causing SaunaFS
<br/>
services that depend on it to become unavailable.
<br/>
The failover mechanism is based on the URAFT_FLOATING_IP_CHECK_PERIOD option.
<br/>
See its documentation for more details.</p>
<p><b>ELECTION_TIMEOUT_MIN</b></p>
<p><b>[advanced]</b> Minimal timeout in milliseconds for election algorithm. (default: 400)</p>
<p><b>ELECTION_TIMEOUT_MAX</b></p>
<p><b>[advanced]</b> Maximal timeout in milliseconds for election algorithm. (default: 600)</p>
<p><b>URAFT_ELECTOR_MODE</b></p>
<p><b>[advanced]</b> Controls the election role of this node.</p>
<p>•If set to 0 (Default value), the node can both vote in LEADER elections and be elected as the
<br/>
new leader.</p>

<p>•If set to 1, the node acts as an elector only: it participates in voting for a new leader,
<br/>
but cannot itself be elected leader.</p> <p>When a node runs in elector mode, the metadata service is not required, which reduces its memory consumption.</p>
<p><b>HEARTBEAT_PERIOD</b></p>
<p><b>[advanced]</b> Period in milliseconds between subsequent heartbeat messages. (default: 20)</p>
<p><b>LOCAL_MASTER_CHECK_PERIOD</b></p>
<p><b>[advanced]</b> Period in milliseconds between checking whether local
<br/>
master is alive. This value drives how frequently the daemon calls saunafs-uraft-helper isalive
<br/>
on metadata-capable nodes. (default: 250)</p>
<p><b>URAFT_FLOATING_IP_CHECK_PERIOD</b></p>
<p><b>[advanced]</b> Period in milliseconds between checking whether
<br/>
the floating IP is alive. A value of 0 disables floating IP monitoring and its automatic recovery
<br/>
mechanism. Adjust this setting based on network stability and failover requirements. (default: 500)</p>
<p><b>URAFT_CHECK_CMD_PERIOD</b></p>
<p><b>[advanced]</b> Period in milliseconds between checks of long-running helper commands (promotion/demotion). (default: 100).</p>
<p><b>URAFT_GETVERSION_TIMEOUT</b></p>
<p><b>[advanced]</b> Timeout in milliseconds for helper commands that are expected to be fast, such as:</p>
<p>•saunafs-uraft-helper metadata-version</p>

<p>•saunafs-uraft-helper isalive</p> <p>If this timeout is too low, the daemon may repeatedly log timeouts and keep a node blocked for promotions (blocked_promote=1), <br/> preventing elections. (default: 100).</p>
<p><b>URAFT_PROMOTE_TIMEOUT</b></p>
<p><b>[advanced]</b> Timeout in milliseconds for promotion (saunafs-uraft-helper promote). (default: 1000000000).</p>
<p><b>URAFT_DEMOTE_TIMEOUT</b></p>
<p><b>[advanced]</b> Timeout in milliseconds for demotion (saunafs-uraft-helper demote). (default: 1000000000).</p>
<p><b>URAFT_DEAD_HANDLER_TIMEOUT</b></p>
<p><b>[advanced]</b> Timeout in milliseconds for the dead handler (saunafs-uraft-helper dead). (default: 1000000000).</p>
<p><b>QUORUM_LOSS_GRACE_HEARTBEATS</b></p>
<p><b>[advanced]</b> Number of consecutive missed heartbeats allowed before quorum is considered lost.</p>
<p>This parameter defines how many heartbeats may be missed in a row before the system declares quorum <br/> loss and demotes the current Leader. Increasing this value helps tolerate short-lived network <br/> glitches or transient latency spikes, reducing unnecessary demotions and improving overall <br/> cluster stability. The default value is 5.</p> <h2>TIMING RELATIONSHIPS</h2>
<p>Raft-style leader election relies on the relationship between heartbeat and election timeouts.</p>
<p>At a high level:</p>

<p>•Heartbeats are sent every HEARTBEAT_PERIOD.</p>

<p>•A follower starts an election if it has not observed a valid leader heartbeat for a duration
<br/>
between ELECTION_TIMEOUT_MIN and ELECTION_TIMEOUT_MAX.</p>
<p>Practical guidance:</p>

<p>•Choose election timeouts substantially larger than the heartbeat period. A common starting point is:</p> <pre>ELECTION_TIMEOUT_MIN &gt;= 10 * HEARTBEAT_PERIOD</pre> 
<p>•Keep ELECTION_TIMEOUT_MAX close to ELECTION_TIMEOUT_MIN (for example 1.5x) to reduce worst-case failover time,
<br/>
but not so close that elections synchronize.</p>

<p>•QUORUM_LOSS_GRACE_HEARTBEATS effectively controls demotion sensitivity:</p> <pre>demotion window ~= QUORUM_LOSS_GRACE_HEARTBEATS * HEARTBEAT_PERIOD</pre> 
<p>•In WAN/VPN environments with packet loss, consider increasing this value and/or increasing HEARTBEAT_PERIOD.</p> <h2>EXAMPLES</h2>
<p>The examples below show complete configurations for three common environments. <br/> Each node uses the same file contents except for URAFT_ID (and optionally URAFT_ELECTOR_MODE).</p> <h3>Example 1: LAN / Low Packet Loss</h3>
<p>This configuration targets low-latency LAN environments where packet loss is rare and leader churn is unlikely.</p>
 <pre># Cluster membership
URAFT_NODE_ADDRESS = 10.0.0.11:9427
URAFT_NODE_ADDRESS = 10.0.0.12:9427
URAFT_NODE_ADDRESS = 10.0.0.13:9427
# Per-node setting (0, 1, or 2 depending on which node)
URAFT_ID = 0
# Local metadata service
LOCAL_MASTER_ADDRESS = localhost
LOCAL_MASTER_MATOCL_PORT = 9421
LOCAL_MASTER_CHECK_PERIOD = 250
# Raft timing
HEARTBEAT_PERIOD = 20
ELECTION_TIMEOUT_MIN = 400
ELECTION_TIMEOUT_MAX = 600
QUORUM_LOSS_GRACE_HEARTBEATS = 10
# Helper timeouts
URAFT_GETVERSION_TIMEOUT = 200
# Status endpoint
URAFT_STATUS_PORT = 9428
# Floating IP
URAFT_FLOATING_IP = 10.0.0.100
URAFT_FLOATING_NETMASK = 24
URAFT_FLOATING_IFACE = eth0
URAFT_FLOATING_IP_CHECK_PERIOD = 500</pre> <h3>Example 2: WAN/VPN / Higher Loss and Jitter</h3>
<p>This configuration targets deployments where voting nodes communicate across a WAN or where the floating IP is effectively reached via VPN.</p>
<p>Symptoms of overly aggressive timing in these environments can include leader ping-pong effect (rapid leadership churn) <br/> and prolonged periods without a stable Leader.</p>
<p>The strategy is:</p>

<p>•Send heartbeats less frequently.</p>

<p>•Use larger election timeouts.</p>

<p>•Increase quorum-loss hysteresis.</p>
 <pre># Cluster membership (example with 5 voters)
URAFT_NODE_ADDRESS = 172.18.0.4:9427
URAFT_NODE_ADDRESS = 172.18.0.5:9427
URAFT_NODE_ADDRESS = 172.18.0.6:9427
URAFT_NODE_ADDRESS = 172.18.0.7:9427
URAFT_NODE_ADDRESS = 172.18.0.8:9427
# Per-node setting
URAFT_ID = 0
# Optional: elector nodes (set URAFT_ELECTOR_MODE=1 on electors)
URAFT_ELECTOR_MODE = 0
# Local metadata service
LOCAL_MASTER_ADDRESS = localhost
LOCAL_MASTER_MATOCL_PORT = 9421
LOCAL_MASTER_CHECK_PERIOD = 500
# Raft timing (slower but more stable over lossy links)
HEARTBEAT_PERIOD = 100
ELECTION_TIMEOUT_MIN = 3000
ELECTION_TIMEOUT_MAX = 4500
QUORUM_LOSS_GRACE_HEARTBEATS = 30
# Helper timeouts (avoid timeouts during transient stalls)
URAFT_GETVERSION_TIMEOUT = 1000
# Status endpoint
URAFT_STATUS_PORT = 9428
# Floating IP
URAFT_FLOATING_IP = 172.18.0.10
URAFT_FLOATING_NETMASK = 32
URAFT_FLOATING_IFACE = lo
URAFT_FLOATING_IP_CHECK_PERIOD = 1000</pre> <h3>Example 3: 5-Node Topology (3 Metadata + 2 Electors)</h3>
<p>This example shows a common production topology:</p>

<p>•3 metadata-capable nodes (eligible to become Leader)</p>

<p>•2 elector-only nodes (vote in elections but never become Leader)</p>
<p>This reduces the risk that a metadata node becomes unavailable due to resource pressure, while still increasing the number of voters to improve resilience.</p>

<p><br/>
<b>Important</b></p><p>Elector nodes are still voting members. They must have stable network connectivity to <br/> the metadata nodes; otherwise they can contribute to leader churn.</p>
 <p>All nodes share the same base configuration. Per-node differences are:</p>

<p>•URAFT_ID must be unique and match the node’s position in URAFT_NODE_ADDRESS.</p>

<p>•URAFT_ELECTOR_MODE must be set to 1 on elector nodes.</p>
 <pre># Cluster membership (5 voters total)
URAFT_NODE_ADDRESS = 10.0.0.11:9427   # metadata
URAFT_NODE_ADDRESS = 10.0.0.12:9427   # metadata
URAFT_NODE_ADDRESS = 10.0.0.13:9427   # metadata
URAFT_NODE_ADDRESS = 10.0.0.21:9427   # elector-only
URAFT_NODE_ADDRESS = 10.0.0.22:9427   # elector-only
# Per-node setting
URAFT_ID = 0
# Set to 0 on metadata nodes (IDs 0-2), set to 1 on elector nodes (IDs 3-4)
URAFT_ELECTOR_MODE = 0
# Local metadata service (used only on metadata nodes)
LOCAL_MASTER_ADDRESS = localhost
LOCAL_MASTER_MATOCL_PORT = 9421
LOCAL_MASTER_CHECK_PERIOD = 250
# Raft timing (LAN-friendly defaults)
HEARTBEAT_PERIOD = 20
ELECTION_TIMEOUT_MIN = 400
ELECTION_TIMEOUT_MAX = 600
QUORUM_LOSS_GRACE_HEARTBEATS = 10
# Helper timeouts
URAFT_GETVERSION_TIMEOUT = 200
# Status endpoint
URAFT_STATUS_PORT = 9428
# Floating IP (managed by the Leader, which must be a metadata node)
URAFT_FLOATING_IP = 10.0.0.100
URAFT_FLOATING_NETMASK = 24
URAFT_FLOATING_IFACE = eth0
URAFT_FLOATING_IP_CHECK_PERIOD = 500</pre> <h2>TROUBLESHOOTING</h2>
<p><b>Repeated &quot;Isalive timeout&quot; lines</b></p>
<p>Increase URAFT_GETVERSION_TIMEOUT and ensure the local sfsmaster responds promptly to sfsmaster -o ha-cluster-managed isalive.</p>
<p><b>Nodes stuck with blocked_promote=1</b></p>
<p>This indicates the daemon is refusing to allow leader promotion on that node.
<br/>
The most common causes are repeated isalive timeouts or repeated dead status.</p>
<p><b>Leader churn / ping-pong leadership</b></p>
<p>Increase election timeouts and quorum-loss grace, and ensure voting nodes have stable connectivity.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the <br/> terms of the GNU General Public License as published by the Free Software <br/> Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY <br/> WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A <br/> PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>saunafs-uraft(8)</p>
