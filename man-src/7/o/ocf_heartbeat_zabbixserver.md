---
title: "ocf_heartbeat_zabbixserver(7)"
name: "ocf_heartbeat_zabbixserver"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_zabbixserver/"
description: "ocf_heartbeat_zabbixserver – Zabbix server resource agent"
---

<p>ocf_heartbeat_zabbixserver – Zabbix server resource agent</p> <h2>SYNOPSIS</h2>
<pre><code>zabbixserver [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This is a Zabbix server Resource Agent for zabbix_server monitoring daemon. See: http://www.zabbix.com/</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binary</b></p>
<p>Location of the zabbix_server binary.</p><p>(optional, string, default &quot;zabbix_server&quot;)</p> <p><b>pid</b></p>
<p>Path to zabbix_server pidfile. As it's created by daemon itself it must be the same as specified in the Zabbix configuration file with parameter 'PidFile='.</p><p>(unique, optional, string, default &quot;/var/run/zabbix-server/zabbix_server.pid&quot;)</p> <p><b>config</b></p>
<p>Path to zabbix_server configuration file. Assumed server default if not specified.</p><p>(unique, optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a zabbixserver resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_zabbixserver ocf:heartbeat:zabbixserver \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a zabbixserver resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_zabbixserver ocf:heartbeat:zabbixserver \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
