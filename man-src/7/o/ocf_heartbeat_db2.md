---
title: "ocf_heartbeat_db2(7)"
name: "ocf_heartbeat_db2"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_db2/"
description: "ocf_heartbeat_db2 – Resource Agent that manages an IBM DB2 LUW databases in Standard role as primitive or in HADR roles as promotable configuration. Multiple partitions are supported."
---

<p>ocf_heartbeat_db2 – Resource Agent that manages an IBM DB2 LUW databases in Standard role as primitive or in HADR roles as promotable configuration. Multiple partitions are supported.</p> <h2>SYNOPSIS</h2>
<pre><code>db2 [start | stop | monitor | promote | demote | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource Agent that manages an IBM DB2 LUW databases in Standard role as primitive or in HADR roles in promotable configuration. Multiple partitions are supported.</p>
<p>Standard mode:</p>
<p>An instance including all or selected databases is made highly available. Configure each partition as a separate primitive resource.</p>
<p>HADR mode:</p>
<p>A single database in HADR configuration is made highly available by automating takeover operations. Configure a promotable resource with notifications enabled and an additional monitoring operation with role &quot;Promoted&quot;.</p>
<p>In case of HADR be very deliberate in specifying intervals/timeouts. The detection of a failure including promote must complete within HADR_PEER_WINDOW.</p>
<p>In addition to honoring requirements for crash recovery etc. for your specific database use the following relations as guidance:</p>
<p>&quot;monitor interval&quot; &lt; HADR_PEER_WINDOW - (appr 30 sec)</p>
<p>&quot;promote timeout&quot; &lt; HADR_PEER_WINDOW + (appr 20 sec)</p>
<p>For further information and examples consult http://www.linux-ha.org/wiki/db2_(resource_agent)</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>instance</b></p>
<p>The instance of the database(s).</p><p>(unique, required, string, no default)</p> <p><b>dblist</b></p>
<p>List of databases to be managed, e.g &quot;db1 db2&quot;. Defaults to all databases in the instance. Specify one db for HADR mode.</p><p>(optional, string, no default)</p> <p><b>skip_basic_sql_health_check</b></p>
<p>Skip basic health check SQL query.</p><p>Only set to &quot;true&quot; when the &quot;monitor_retries&quot; and &quot;monitor_retry_all_errors&quot; parameters arent enough to avoid issues under high load.</p>
<p>(optional, boolean, default false)</p> <p><b>monitor_retries</b></p>
<p>Monitor retries before failing.</p><p>(optional, string, default &quot;1&quot;)</p> <p><b>monitor_retries_sleep</b></p>
<p>Monitor sleep between tries.</p><p>(optional, string, default &quot;1&quot;)</p> <p><b>monitor_retry_all_errors</b></p>
<p>Set to true to retry monitor-action for all errors instead of the default &quot;db2pd&quot; race conditions.</p><p>(optional, string, default &quot;false&quot;)</p> <p><b>admin</b></p>
<p>DEPRECATED: The admin user of the instance.</p><p>(optional, string, no default)</p> <p><b>dbpartitionnum</b></p>
<p>The number of the partition (DBPARTITIONNUM) to be managed.</p><p>(optional, string, default &quot;0&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 120s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 120s.</p>
<p><b>promote</b></p>
<p>Promotes the resource to the Master role. Suggested minimum timeout: 120s.</p>
<p><b>demote</b></p>
<p>Demotes the resource to the Slave role. Suggested minimum timeout: 120s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 60s. Suggested interval: 20s.</p>
<p><b>monitor (Promoted role)</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 60s. Suggested interval: 22s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a db2 resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_db2 ocf:heartbeat:db2 \
  params \
    instance=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;20s&quot; \
  op monitor depth=&quot;0&quot; timeout=&quot;60s&quot; role=&quot;Promoted&quot; interval=&quot;22s&quot; </pre>  <pre>ms ms_db2 p_db2 \
  meta notify=&quot;true&quot; interleave=&quot;true&quot;</pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a db2 resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_db2 ocf:heartbeat:db2 \
  instance=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;20s&quot; \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;60s&quot; role=&quot;Promoted&quot; interval=&quot;22s&quot; promotable</pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
