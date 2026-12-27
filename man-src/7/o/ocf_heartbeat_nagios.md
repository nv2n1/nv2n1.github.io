---
title: "ocf_heartbeat_nagios(7)"
name: "ocf_heartbeat_nagios"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_nagios/"
description: "ocf_heartbeat_nagios – Nagios resource agent"
---

<p>ocf_heartbeat_nagios – Nagios resource agent</p> <h2>SYNOPSIS</h2>
<pre><code>nagios [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>OCF Resource script for Nagios 3.x or 4.x. It manages a Nagios instance as a HA resource.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>user</b></p>
<p>User running Nagios daemon (for file permissions)</p><p>(optional, string, default &quot;nagios&quot;)</p> <p><b>group</b></p>
<p>Group running Nagios daemon (for file permissions)</p><p>(optional, string, default &quot;nagios&quot;)</p> <p><b>binary</b></p>
<p>Location of the Nagios binary</p><p>(optional, string, default &quot;/usr/sbin/nagios&quot;)</p> <p><b>config</b></p>
<p>Configuration file</p><p>(optional, string, default &quot;/etc/nagios/nagios.cfg&quot;)</p> <p><b>log</b></p>
<p>Location of the Nagios log</p><p>(optional, string, default &quot;/var/log/nagios/nagios.log&quot;)</p> <p><b>retention</b></p>
<p>Location of the Nagios retention file</p><p>(optional, string, default &quot;/var/log/nagios/retention.dat&quot;)</p> <p><b>command</b></p>
<p>Location of the Nagios external command file</p><p>(optional, string, default &quot;/var/log/nagios/rw/nagios.cmd&quot;)</p> <p><b>pid</b></p>
<p>Location of the Nagios pid/lock</p><p>(optional, string, default &quot;/var/run/nagios.pid&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a nagios resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_nagios ocf:heartbeat:nagios \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; start-delay=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a nagios resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_nagios ocf:heartbeat:nagios \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; start-delay=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
