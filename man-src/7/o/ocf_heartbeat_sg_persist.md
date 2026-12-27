---
title: "ocf_heartbeat_sg_persist(7)"
name: "ocf_heartbeat_sg_persist"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_sg_persist/"
description: "ocf_heartbeat_sg_persist – Manages SCSI PERSISTENT RESERVATIONS"
---

<p>ocf_heartbeat_sg_persist – Manages SCSI PERSISTENT RESERVATIONS</p> <h2>SYNOPSIS</h2>
<pre><code>sg_persist [start | stop | monitor | promote | demote | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This resource agent manages SCSI PERSISTENT RESERVATIONS. &quot;sg_persist&quot; from sg3_utils is used, please see its documentation. Should be used as multistate (Master/Slave) resource Slave registers its node id (&quot;crm_node -i&quot;) as reservation key ( --param-rk ) on each device in the &quot;devs&quot; list. Master reserves all devices from &quot;devs&quot; list with reservation &quot;--prout-type&quot; value from &quot;reservation_type&quot; parameter.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binary</b></p>
<p>The name of the binary that manages the resource.</p><p>(optional, string, default &quot;sg_persist&quot;)</p> <p><b>devs</b></p>
<p>Device list. Multiple devices can be listed with blank space as separator. Shell wildcards are allowed.</p><p>(required, string, no default)</p> <p><b>required_devs_nof</b></p>
<p>Minimum number of &quot;working&quot; devices from device list 1) existing 2) &quot;sg_persist --read-keys $device&quot; works (Return code 0) resource actions &quot;start&quot;,&quot;monitor&quot;,&quot;promote&quot; and &quot;validate-all&quot; return &quot;$OCF_ERR_INSTALLED&quot; if the actual number of &quot;working&quot; devices is less then &quot;required_devs_nof&quot;. resource actions &quot;stop&quot; and &quot;demote&quot; tries to remove reservations and registration keys from all working devices, but always return &quot;$OCF_SUCCESS&quot;</p><p>(optional, string, default &quot;1&quot;)</p> <p><b>reservation_type</b></p>
<p>reservation type</p><p>(optional, string, default &quot;1&quot;)</p> <p><b>master_score_base</b></p>
<p>master_score_base value &quot;master_score_base&quot; value is used in &quot;master_score&quot; calculation: master_score = $master_score_base + $master_score_dev_factor * $working_devs if set to bigger value in sg_persist resource configuration on some node, this node will be &quot;preferred&quot; for master role.</p><p>(optional, string, default &quot;0&quot;)</p> <p><b>master_score_dev_factor</b></p>
<p>Working device factor in master_score calculation each &quot;working&quot; device provides additional value to &quot;master_score&quot;, so the node that sees more devices will be preferred for the &quot;Master&quot;-role Setting it to 0 will disable this behavior.</p><p>(optional, string, default &quot;100&quot;)</p> <p><b>master_score_delay</b></p>
<p>master/slave decreases/increases its master_score after delay of $master_score_delay seconds so if some device gets inaccessible, the slave decreases its master_score first and the resource will no be watched and after this device reappears again the master increases its master_score first this can work only if the master_score_delay is bigger then monitor interval on both master and slave Setting it to 0 will disable this behavior.</p><p>(optional, string, default &quot;30&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 30s.</p>
<p><b>promote</b></p>
<p>Promotes the resource to the Master role. Suggested minimum timeout: 30s.</p>
<p><b>demote</b></p>
<p>Demotes the resource to the Slave role. Suggested minimum timeout: 30s.</p>
<p><b>notify</b></p>
<p>Suggested minimum timeout: 30s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 30s.</p>
<p><b>monitor (Unpromoted role)</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 29s.</p>
<p><b>monitor (Promoted role)</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 60s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 30s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a sg_persist resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_sg_persist ocf:heartbeat:sg_persist \
  params \
    devs=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;29s&quot; role=&quot;Unpromoted&quot; \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; role=&quot;Promoted&quot; </pre>  <pre>ms ms_sg_persist p_sg_persist \
  meta notify=&quot;true&quot; interleave=&quot;true&quot;</pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a sg_persist resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_sg_persist ocf:heartbeat:sg_persist \
  devs=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;29s&quot; role=&quot;Unpromoted&quot; \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; role=&quot;Promoted&quot; promotable</pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
