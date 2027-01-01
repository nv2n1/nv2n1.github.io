---
title: "SHOW_POOL_HEALTH_CHECK_STATS(1)"
name: "show_pool_health_check_stats"
section: "1"
letter: "s"
url: "/docs/linux/man/1-show_pool_health_check_stats/"
description: "SHOW_POOL_HEALTH_CHECK_STATS – show health check statistics data"
---

<p>SHOW_POOL_HEALTH_CHECK_STATS – show health check statistics data</p> <h2>SYNOPSIS</h2>
<pre><code>   SHOW POOL_HEALTH_CHECK_STATS
  </code></pre><h2>DESCRIPTION</h2>
<p><b>SHOW POOL_HEALTH_CHECK_STATS</b> displays health check (see Section 5.9, “Health Check”, in the documentation) statistic data mostly collected by health check process. This command helps Pgpool-II admin to study events related to health check. For example, admin can easily locate the failover event in the log file by looking at &quot;last_failed_health_check&quot; column. Another example is finding unstable connection to backend by evaluating &quot;average_retry_count&quot; column. If particular node shows higher retry count than other node, there may be problem to the connection to the backend.</p>
<p>Table 29, “Statistics data shown by pool_health_check_stats command” shows each column name and its description.</p>
<p><b>Table 29. Statistics data shown by pool_health_check_stats command</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Column Name</b></td> <td><b>Description</b></td> </tr> <tr> <td>node_id</td> <td>Backend node id.</td> </tr> <tr> <td>hostname</td> <td>Backend hostname or UNIX domain socket path.</td> </tr> <tr> <td>port</td> <td>Backend port number.</td> </tr> <tr> <td>status</td> <td>Backend status. One of up, down, waiting, unused or quarantine.</td> </tr> <tr> <td>role</td> <td>Role of the node. Either primary or standby in streaming replication mode. Either main or replica in other mode.</td> </tr> <tr> <td>last_status_change</td> <td>Timestamp of last backend status changed.</td> </tr> <tr> <td>total_count</td> <td>Number of health check count in total.</td> </tr> <tr> <td>success_count</td> <td>Number of successful health check count in total.</td> </tr> <tr> <td>fail_count</td> <td>Number of failed health check count in total.</td> </tr> <tr> <td>skip_count</td> <td>Number of skipped health check count in total. If the node is already down, health check skips the node.</td> </tr> <tr> <td>retry_count</td> <td>Number of retried health check count in total.</td> </tr> <tr> <td>average_retry_count</td> <td>Number of average retried health check count in a health check session.</td> </tr> <tr> <td>max_retry_count</td> <td>Number of maximum retried health check count in a health check session.</td> </tr> <tr> <td>max_duration</td> <td>Maximum health check duration in Millie seconds. If a health check session retries, the health check duration is sum of each retried health check.</td> </tr> <tr> <td>min_duration</td> <td>Minimum health check duration in Millie seconds. If a health check session retries, the health check duration is sum of each retried health check.</td> </tr> <tr> <td>average_duration</td> <td>Average health check duration in Millie seconds. If a health check session retries, the health check duration is sum of each retried health check.</td> </tr> <tr> <td>last_health_check</td> <td>Timestamp of last health check. If heath check does not performed yet, empty string.</td> </tr> <tr> <td>last_successful_health_check</td> <td>Timestamp of last successful health check. If heath check does not succeeds yet, empty string.</td> </tr> <tr> <td>last_skip_health_check</td> <td>Timestamp of last skipped health check. If heath check is not skipped yet, empty string. Note that it is possible that this field is an empty string even if the status is down. In this case failover was triggered by other than health check process.</td> </tr> <tr> <td>last_failed_health_check</td> <td>Timestamp of last failed health check. If heath check does not fail yet, empty string. Note that it is possible that this field is an empty string even if the status is down. In this case failover was triggered by other than health check process.</td> </tr>
</table>

<p>Here is an example session:</p>
 <pre>test=# show pool_health_check_stats;
-[ RECORD 1 ]----------------+--------------------
node_id                      | 0
hostname                     | /tmp
port                         | 11002
status                       | up
role                         | primary
last_status_change           | 2020-01-26 19:08:45
total_count                  | 27
success_count                | 27
fail_count                   | 0
skip_count                   | 0
retry_count                  | 0
average_retry_count          | 0.000000
max_retry_count              | 0
max_duration                 | 9
min_duration                 | 2
average_duration             | 6.296296
last_health_check            | 2020-01-26 19:12:45
last_successful_health_check | 2020-01-26 19:12:45
last_skip_health_check       | 
last_failed_health_check     | 
-[ RECORD 2 ]----------------+--------------------
node_id                      | 1
hostname                     | /tmp
port                         | 11003
status                       | down
role                         | standby
last_status_change           | 2020-01-26 19:11:48
total_count                  | 19
success_count                | 12
fail_count                   | 1
skip_count                   | 6
retry_count                  | 3
average_retry_count          | 0.230769
max_retry_count              | 3
max_duration                 | 83003
min_duration                 | 0
average_duration             | 6390.307692
last_health_check            | 2020-01-26 19:12:48
last_successful_health_check | 2020-01-26 19:10:15
last_skip_health_check       | 2020-01-26 19:12:48
last_failed_health_check     | 2020-01-26 19:11:48
   </pre>
