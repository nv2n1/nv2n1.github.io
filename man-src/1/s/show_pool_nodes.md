---
title: "SHOW_POOL_NODES(1)"
name: "show_pool_nodes"
section: "1"
letter: "s"
url: "/docs/linux/man/1-show_pool_nodes/"
description: "SHOW_POOL_NODES – sends back a list of all configured nodes"
---

<p>SHOW_POOL_NODES – sends back a list of all configured nodes</p> <h2>SYNOPSIS</h2>
<pre><code>   SHOW POOL_NODES
  </code></pre><h2>DESCRIPTION</h2>
<p><b>SHOW POOL_NODES</b> displays the node id, the hostname, the port, the status, the weight (only meaningful if you use the load balancing mode), the role, the SELECT query counts issued to each backend, whether each node is the load balance node or not, the replication delay (only if in streaming replication mode) and last status change time. In addition to this replication state and sync state are shown for standby nodes in Pgpool-II 4.1 or after. Also actual node status and node role are shown in Pgpool-II 4.3 or after.</p>
<p>The possible values in the status column are explained in the <b>pcp_node_info</b>(1) reference.</p>
<p>If the hostname is something like &quot;/tmp&quot;, that means Pgpool-II is connecting to backend by using UNIX domain sockets. The SELECT count does not include internal queries used by Pgpool-II. Also the counters are reset to zero upon starting up of Pgpool-II. The last status change time is initially set to the time Pgpool-II starts. After that whenever &quot;status&quot; or &quot;role&quot; is changed, it is updated.</p>
<p>Here is an example session:</p>
 <pre>test=# show pool_nodes;
 node_id | hostname | port  | status | pg_status | lb_weight |  role   | pg_role | select_cnt | load_balance_node | replication_delay | replication_state | replication_sync_state | last_status_change  
---------+----------+-------+--------+-----------+-----------+---------+---------+------------+-------------------+-------------------+-------------------+------------------------+---------------------
 0       | /tmp     | 11002 | up     | up        | 0.500000  | primary | primary | 0          | false             | 0                 |                   |                        | 2021-02-27 15:10:19
 1       | /tmp     | 11003 | up     | up        | 0.500000  | standby | standby | 0          | true              | 0                 | streaming         | async                  | 2021-02-27 15:10:19
(2 rows)
   </pre>
