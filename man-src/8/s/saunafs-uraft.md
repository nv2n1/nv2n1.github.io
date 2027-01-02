---
title: "saunafs-uraft(8)"
name: "saunafs-uraft"
section: "8"
letter: "s"
url: "/docs/linux/man/8-saunafs-uraft/"
description: "saunafs-uraft – SaunaFS high availability cluster management tool"
---

<p>saunafs-uraft – SaunaFS high availability cluster management tool</p> <h2>SYNOPSIS</h2>
<pre><code>saunafs-uraft [--help]
saunafs-uraft [-c CFGFILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>saunafs-uraft</b> is a high availability (HA) management daemon for SaunaFS metadata servers (<b>sfsmaster</b>).</p>
<p>It implements a Raft-inspired leader election protocol across a configured cluster and orchestrates <br/> promotion/demotion of the local metadata service.</p>
<p>In a healthy cluster, exactly one node is the active master (Leader). <br/> Other metadata-capable nodes run as shadows (Followers) and elector nodes (Followers) <br/> participate in voting but never become Leader.</p>
<p>The leader holds a floating IP (VIP) so clients and chunkservers have a stable endpoint.</p>
<p>The election logic lives in the daemon, while backend-specific actions are delegated to <b>saunafs-uraft-helper</b>:</p>

<p>•Health checks (isalive)</p>

<p>•Metadata version checks (metadata-version)</p>

<p>•Promotion and demotion (promote / demote)</p>

<p>•Floating IP actions (assign-ip / drop-ip)</p>
<p>See saunafs-uraft-helper(8) for the helper contract.</p>
<p>For more configuration info and examples, refer to <b>saunafs-uraft.cfg</b> file and saunafs-uraft.cfg(5) man entry.</p> <h2>CONCEPTS</h2>
<p><b>Node types</b></p> 
<p>•<b>Metadata nodes</b>: run sfsmaster and can become Leader.</p>

<p>•<b>Elector nodes</b>: participate in voting but never become Leader.</p> <p>Elector mode is controlled by URAFT_ELECTOR_MODE.</p>
<p><b>Roles (Raft terms)</b></p> 
<p>•<b>Follower</b>: passive node that receives heartbeats.</p>

<p>•<b>Candidate</b>: node requesting votes during an election.</p>

<p>•<b>Leader</b>: node that won an election.</p> <p>uRaft also reports a president flag. Conceptually, president=1 indicates the Leader is active with quorum.</p>
<p><b>Quorum</b></p>

<p>The daemon requires a majority to elect a Leader and to keep leadership. <br/> For N voting nodes, quorum is:</p>
<p>quorum = floor(N/2) + 1</p> <h2>OPERATIONS</h2>
<p>At runtime the daemon loops through these responsibilities:</p>

<p>1.Exchange heartbeats with peers.</p>

<p>2.Start an election when heartbeats are missing long enough.</p>

<p>3.Consult the helper for metadata version and health.</p>

<p>4.When elected, call the helper to promote the node to master.</p>

<p>5.When stepping down, call the helper to demote the node to shadow.</p>
<p>Health gating:</p>

<p>•The daemon can temporarily block elections on a node via blocked_promote.
<br/>
This is used to avoid electing a node whose local metadata server is unhealthy.</p>
<p>Floating IP:</p>

<p>•When configured, the Leader assigns the VIP and periodically checks it.</p>

<p>•If the VIP disappears unexpectedly, the daemon may attempt to restore it.</p> <h2>PRODUCTION NOTES</h2>
<p><b>Cluster sizing</b></p> 
<p>•Use an odd number of <b>voting</b> nodes (3, 5, 7).</p>

<p>•Keep voters on stable, low-latency links when possible.</p> <p><b>Network requirements</b></p> 
<p>•uRaft uses UDP messaging. High packet loss and jitter can cause leader churn.</p>

<p>•For WAN/VPN deployments, adjust timing parameters (see saunafs-uraft.cfg(5)).</p> <p><b>Metadata freshness</b></p> 
<p>•Elections consider metadata version. If a node cannot produce a valid metadata version quickly,
<br/>
it may be prevented from becoming Leader.</p> <p><b>Failure behavior</b></p> 
<p>•If isalive reports dead on the current Leader, the safest operational outcome is:
<br/>
drop VIP, demote to shadow, and allow another node to be promoted.</p> <p><b>Cluster Expansion</b></p>

<p>Adding a new node changes the cluster membership and therefore the quorum size. <br/> All uRaft nodes must have the exact same URAFT_NODE_ADDRESS list (same order). <br/> Because the membership list is read at process startup, the change takes effect <br/> after restarting <b>saunafs-uraft</b> on the nodes.</p>
<p>To expand the cluster with one additional node:</p>

<p>1.Pick the new node’s uRaft UDP address and port (for example new-node:9427).
<br/>
Ensure UDP reachability between the new node and all existing voting nodes.</p>

<p>2.On <b>every</b> node (existing nodes and the new node), append a new
<br/>
URAFT_NODE_ADDRESS = &lt;new-node&gt;:9427 line to saunafs-uraft.cfg.
<br/>
Keep the ordering identical across the cluster.</p>

<p>3.On the new node, set URAFT_ID to the index of the newly added URAFT_NODE_ADDRESS entry.
<br/>
(Example: if you added the 6th entry, set URAFT_ID = 5.)</p>

<p>4.If the new node is intended to be elector-only, set URAFT_ELECTOR_MODE = 1 on that node.
<br/>
Otherwise keep it 0.</p>

<p>5.Restart <b>saunafs-uraft</b> across the cluster.
<br/>
A rolling restart is usually acceptable, but expect a short leadership change window during restarts.</p>

<p>6.Verify the new node has joined:
<br/>
query the uRaft status endpoint (URAFT_STATUS_PORT) on multiple nodes and confirm the node count
<br/>
and leadership look correct.</p>
<p>After expansion, quorum becomes:</p>
<p>quorum = floor(N/2) + 1</p>
<p>where N is the number of voting nodes.</p> <h2>MONITORING</h2>
<p><b>Status endpoint</b></p>

<p>The daemon exposes a TCP status endpoint (see URAFT_STATUS_PORT). <br/> It reports role, term, leader id, blocked_promote, and vote/heartbeat summaries.</p>
<p>In general, the status endpoint of any node can be fetched with the command:</p>
 <pre>$ echo | nc &lt;node-hostname&gt; &lt;URAFT_STATUS_PORT&gt;</pre> <p>Therefore, the TCP status endpoint of the Leader can be queried with the command:</p>
 <pre>$ echo | nc sfsmaster 9428</pre> <p>A typical TCP status of the Leader looks like below:</p>
 <pre>SERVER ID 2
president=1
state=LEADER
term=171
voted_for=4
leader_id=4
data_version=334
loyalty_agreement=0
local_time=2090338
blocked_promote=0
votes=[       1|       1|       1|       1|       1|       1]
heart=[    0.00|    0.00|    0.00|    0.00|    0.00|    0.00]
recv =[       1|       1|       1|       1|       1|       1]
ver  =[     334|     334|     334|       0|     334|     334]</pre> <p>The TCP status endpoint in an elector node looks like below:</p>
 <pre>SERVER ID 0
president=0
state=FOLLOWER
term=171
voted_for=4
leader_id=4
data_version=334
loyalty_agreement=1
local_time=2091343
blocked_promote=1</pre> <p><b>Logs</b></p>

<p>The daemon logs to syslog under the tag saunafs-uraft. <br/> Repeated lines like &quot;Isalive timeout&quot; indicate the helper did not respond within the configured <br/> timeout.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>print usage information and exit</p>
<p><b>--config </b><i>CFGFILE</i><b></b><i></i></p>
<p>provide an alternative configuration file path.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the <br/> terms of the GNU General Public License as published by the Free Software <br/> Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY <br/> WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A <br/> PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with <br/> SaunaFS. If not, see <br/> <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>saunafs-uraft-helper(8), saunafs-uraft.cfg(5)</p>
