---
title: "SHOW_POOL_BACKEND_STATS(1)"
name: "show_pool_backend_stats"
section: "1"
letter: "s"
url: "/docs/linux/man/1-show_pool_backend_stats/"
description: "SHOW_POOL_BACKEND_STATS – show backend SQL command statistics"
---

<p>SHOW_POOL_BACKEND_STATS – show backend SQL command statistics</p> <h2>SYNOPSIS</h2>
<pre><code>   SHOW POOL_BACKEND_STATS
  </code></pre><h2>DESCRIPTION</h2>
<p><b>SHOW POOL_BACKEND_STATS</b> displays the node id, the hostname, the port, the status, the role, the SELECT/INSERT/UPDATE/DELETE/DDL/other query counts issued to each backend. Also error messages returned from backend are counted and shown, classified by the severity. The node id, the hostname, the port, the status, the role are same as SHOW POOL_NODES (<b>SHOW_POOL_NODES</b>(1)).</p>
<p>select_cnt, insert_cnt, update_cnt, delete_cnt, ddl_cnt, other_cnt are the numbers of SQL command: SELECT, INSERT, UPDATE, DELETE, DDL and others issued since Pgpool-II started. Failed commands (for example SELECT from non-existing table) are counted. Commands rolled back are also counted. Currently, other than SELECT/WITH/INSERT/UPDATE/DELETE/CHECKPOINT/DEALLOCATE/DISCARD/EXECUTE/ EXPLAIN/LISTEN/LOAD/LOCK/NOTIFY/PREPARE/SET/SHOW/Transaction commands/UNLISTEN are considered as DDL.</p>
<p>Here is an example session:</p>
 <pre>test=# show pool_backend_stats;
 node_id | hostname | port  | status |  role   | select_cnt | insert_cnt | update_cnt | delete_cnt | ddl_cnt | other_cnt | panic_cnt | fatal_cnt | error_cnt 
---------+----------+-------+--------+---------+------------+------------+------------+------------+---------+-----------+-----------+-----------+-----------
 0       | /tmp     | 11002 | up     | primary | 12         | 10         | 30         | 0          | 2       | 30        | 0         | 0         | 1
 1       | /tmp     | 11003 | up     | standby | 12         | 0          | 0          | 0          | 0       | 23        | 0         | 0         | 1
(2 rows)
   </pre>
