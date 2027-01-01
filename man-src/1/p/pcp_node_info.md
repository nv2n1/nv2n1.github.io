---
title: "pcp_node_info(1)"
name: "pcp_node_info"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp_node_info/"
description: "pcp_node_info – displays the information on the given node ID"
---

<p>pcp_node_info – displays the information on the given node ID</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_node_info [option...] [node_id]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_node_info</b> displays the information on the given node ID.</p> <h2>OPTIONS</h2>
<p><b>-n </b><b></b><i>node_id</i> <br/> <b>--node-id=</b><b></b><i>node_id</i></p>
<p>The index of backend node to get information of.</p>
<p><b>-a</b> <br/> <b>--all</b></p>
<p>Display all backend nodes information.</p>
<p><b>Other options </b></p>
<p>See <b>pcp_common_options</b>(1).</p> <h2>EXAMPLE</h2>
<p>Here is an example output:</p>
 <pre>$ pcp_node_info -w -p 11001 -n 1
/tmp 11003 1 0.500000 waiting up standby standby 0 streaming async 2021-02-27 14:51:30
   </pre> <p>The result is in the following order:</p>
 <pre>1. hostname
2. port number
3. status
4. load balance weight
5. status name
6. actual backend status (obtained using PQpingParams. Pgpool-II 4.3 or later)
7. backend role
8. actual backend role (obtained using pg_is_in_recovery. Pgpool-II 4.3 or later)
9. replication delay
10. replication state (taken from pg_stat_replication. Pgpool-II 4.1 or later)
11. sync replication state (taken from pg_stat_replication. Pgpool-II 4.1 or later)
12. last status change time
   </pre> <p><i>3 (status)</i> is represented by a digit from [0 to 3].</p>

<p>•0 - This state is only used during the initialization. PCP will never display it.</p>

<p>•1 - Node is up. No connections yet.</p>

<p>•2 - Node is up. Connections are pooled.</p>

<p>•3 - Node is down.</p>
<p><i>4 (load balance weight)</i> is displayed in normalized format (0 - 1).</p>
<p><i>5 (status name)</i> indicates the status of a PostgreSQL node as recognized by Pgpool-II. It corresponds to the numeric value shown in &quot;<i>3 (status)</i>&quot; and represents the node's internal state in a human-readable format maintained by Pgpool-II.</p>
<p><i>6 (actual backend status)</i> shows the backend status in real time. The info is obtained by calling <b>PQpingParams</b> at the time when the command is invoked. <b>PQpingParams</b> is only available in PostgreSQL 9.1 or later. If Pgpool-II was built with PostgreSQL 9.0 or earlier, the column shows &quot;unknown&quot;. Also if health check is disabled, it shows &quot;unknown&quot;. When a backend node is detached by <b>pcp_detach_node</b>(1), the status managed by Pgpool-II will be &quot;down&quot;, while the actual backend status is &quot;up&quot;. Thus it is possible that 5 does not match with 6. However it should not happen that 5 is &quot;up&quot; while 6 is &quot;down&quot;.</p>
<p><i>7 (backend role)</i> indicates the role of a PostgreSQL node (primary or standby) from the perspective of Pgpool-II, based on its internally maintained information.</p>
<p><i>8 (actual backend role)</i> shows the backend status in real time. The result will be either &quot;primary&quot; or &quot;standby&quot;, and possibly &quot;unknown&quot; if information retrieval failed. Since Pgpool-II searches backend nodes in the node id order and assumes the last found node is primary, it is possible that 7 does not match 8 when there are multiple nodes that are not standby by erroneous operations (this command is useful to find such that situation). In other than streaming replication mode, the status will be either &quot;main&quot; or &quot;replica&quot;. Unlike streaming replication mode <b>pg_is_in_recovery</b> is not called and value for 7 and 8 will be always the same.</p>
<p>To correctly display <i>9, 10 and 11</i>, sr_check_period must not be 0. Additionally, to correctly display <i>10 and 11</i>, the following settings are required.</p>

<p>•backend_application_name must be configured.</p><p>The value set for each <i>backend_application_nameX</i> must match the value specified in <i>application_name</i> of <i>primary_conninfo</i> for the corresponding node.</p>
<p>In particular, when creating standby nodes using Pgpool-II's <b>pcp_recovery_node</b>(1) command and community-provided sample scripts, please ensure that the value of <i>backend_application_nameX</i> matches that of <i>backend_hostnameX</i>. For specific configuration examples, please refer to Section 8.2.7.6, “Backend Settings”, in the documentation.</p> 
<p>•sr_check_user must either be a PostgreSQL superuser or have been granted the privileges of the pg_monitor role.</p>

<p><br/>
<b>Note</b>
</p><p>To grant the privileges of the pg_monitor role to sr_check_user, execute following SQL command by PostgreSQL super user (replace &quot;sr_check_user&quot; with the setting of sr_check_user):</p>
 <pre>GRANT pg_monitor TO sr_check_user;
     </pre> <p>For PostgreSQL 9.6, there's no pg_monitor group and sr_check_user must be PostgreSQL super user.</p>
 <p>From Pgpool-II 4.4, 9 (replication delay) is displayed in either bytes or seconds. See delay_threshold_by_time for more details.</p>
<p>The <b>-a</b> or <b>--all</b> option lists all backend nodes information.</p>
 <pre>$ pcp_node_info -w -p 11001 -a
/tmp 11002 1 0.500000 waiting up primary primary 0 none none 2021-02-27 14:51:30
/tmp 11003 1 0.500000 waiting up standby standby 0 streaming async 2021-02-27 14:51:30
  </pre> <p>The <b>--verbose</b> option can help understand the output. For example:</p>
 <pre>$ pcp_node_info -w -p 11001 --verbose 1
Hostname               : /tmp
Port                   : 11003
Status                 : 1
Weight                 : 0.500000
Status Name            : waiting
Backend Status Name    : up
Role                   : standby
Backend Role           : standby
Replication Delay      : 0
Replication State      : streaming
Replication Sync State : async
Last Status Change     : 2021-02-27 14:51:30
  </pre>
