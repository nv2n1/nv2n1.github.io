---
title: "ocf_heartbeat_sfex(7)"
name: "ocf_heartbeat_sfex"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_sfex/"
description: "ocf_heartbeat_sfex – Manages exclusive access to shared storage using Shared Disk File EXclusiveness (SF-EX)"
---

<p>ocf_heartbeat_sfex – Manages exclusive access to shared storage using Shared Disk File EXclusiveness (SF-EX)</p> <h2>SYNOPSIS</h2>
<pre><code>sfex [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for SF-EX. It manages a shared storage medium exclusively .</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>device</b></p>
<p>Block device path that stores exclusive control data.</p><p>(required, string, no default)</p> <p><b>index</b></p>
<p>Location in block device where exclusive control data is stored. 1 or more is specified. Default is 1.</p><p>(optional, integer, default 1)</p> <p><b>collision_timeout</b></p>
<p>Waiting time when a collision of lock acquisition is detected. Default is 1 second.</p><p>(optional, integer, default 1)</p> <p><b>monitor_interval</b></p>
<p>Monitor interval(sec). Default is 10 seconds</p><p>(optional, integer, default 10)</p> <p><b>lock_timeout</b></p>
<p>Valid term of lock(sec). Default is 100 seconds. The lock_timeout is calculated by the following formula.</p><p>lock_timeout = monitor_interval + &quot;The expiration time of the lock&quot;</p>
<p>We suggest 90 seconds as a default value of the &quot;The expiration time of the lock&quot;, but you should change it in consideration of access delay to the shared disk and the switch time of the multipath driver.</p>
<p>The lock timeout have an impact on start action timeout because start action timeout value is calculated by the following formula.</p>
<p>start timeout = collision_timeout + lock_timeout + &quot;safety margin&quot;</p>
<p>The &quot;safety margin&quot; is decided within the range of about 10-20 seconds(It depends on your system requirement).</p>
<p>(optional, integer, default 100)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 120s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a sfex resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_sfex ocf:heartbeat:sfex \
  params \
    device=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a sfex resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_sfex ocf:heartbeat:sfex \
  device=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
