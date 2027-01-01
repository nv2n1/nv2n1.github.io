---
title: "pgpool_adm_pcp_node_info(3)"
name: "pgpool_adm_pcp_node_info"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pgpool_adm_pcp_node_info/"
description: "pgpool_adm_pcp_node_info – a function to display the information on the given node ID"
---

<p>pgpool_adm_pcp_node_info – a function to display the information on the given node ID</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_node_info returns record(integer node_id, text host, integer port, text username, text password, out status text, out pg_status text, out weight float4, out role text, out pg_role text, out replication_delay bigint, out replication_state text, out replication_sync_state text, out last_status_change timestamp);
pcp_node_info returns record(integer node_id, text pcp_server, out status text, out pg_status text, out weight float4, out role text, out pg_role text, out replication_delay bigint, out replication_state text, out replication_sync_state text, out last_status_change timestamp);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_node_info</b> displays the information on the given node ID.</p> <h2>ARGUMENTS</h2>
<p><i>node_id</i></p>
<p>The index of backend node to get information of.</p>
<p><i>pcp_server</i></p>
<p>The foreign server name for pcp server.</p>
<p><b>Other arguments </b></p>
<p>See <b><a href="/docs/linux/man/1-pcp_common_options/">pcp_common_options</a></b>(1).</p> <h2>EXAMPLE</h2>
<p>Here is an example output:</p>
 <pre>test=# SELECT * FROM pcp_node_info(node_id =&gt; 1, host =&gt; '', port =&gt; 11001, username =&gt; 't-ishii', password =&gt; 't-ishii');
 host | port  |      status       | pg_status | weight |  role   | pg_role | replication_delay | replication_state | replication_sync_state | last_status_change  
------+-------+-------------------+-----------+--------+---------+---------+-------------------+-------------------+------------------------+---------------------
 /tmp | 11003 | Connection in use | up        |    0.5 | Standby | standby |                 0 | streaming         | async                  | 2021-02-27 15:10:19
(1 row)
   </pre> 

<p><br/>
<b>Note</b>
</p><p><i>role</i>, <i>replication_delay</i>, <i>last_status_change</i> out parameters are new from Pgpool-II 4.0. If you have already installed pre-4.0 pgpool_adm extension, you can upgrade to the new one by using ALTER EXTENSION SQL command.</p>
 <pre>     ALTER EXTENSION pgpool_adm UPDATE;
    </pre>  
<p><br/>
<b>Note</b>
</p><p><i>replication_state</i> and <i>replication_sync_state</i> out parameters are new from Pgpool-II 4.1. If you have already installed pre-4.1 pgpool_adm extension, you can upgrade to the new one by using ALTER EXTENSION SQL command.</p>
 <pre>     ALTER EXTENSION pgpool_adm UPDATE;
    </pre>  
<p><br/>
<b>Note</b>
</p><p><i>pg_status</i>, <i>pg_role</i> out parameters are new from Pgpool-II 4.3. If you have already installed pre-4.2 pgpool_adm extension, you can upgrade to the new one by using ALTER EXTENSION SQL command.</p>
 <pre>     ALTER EXTENSION pgpool_adm UPDATE;
    </pre>
