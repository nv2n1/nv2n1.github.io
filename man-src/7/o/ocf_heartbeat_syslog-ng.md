---
title: "ocf_heartbeat_syslog-ng(7)"
name: "ocf_heartbeat_syslog-ng"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_syslog-ng/"
description: "ocf_heartbeat_syslog-ng – Syslog-ng resource agent"
---

<p>ocf_heartbeat_syslog-ng – Syslog-ng resource agent</p> <h2>SYNOPSIS</h2>
<pre><code>syslog-ng [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This script manages a syslog-ng instance as an HA resource.</p>
<p>For Premium Edition you should set the following parameters (based on default path being &quot;/opt/syslog-ng&quot;): syslog_ng_binary=&quot;/opt/syslog-ng/sbin/syslog-ng&quot; syslog_ng_ctl=&quot;/opt/syslog-ng/sbin/syslog-ng-ctl&quot; control_file=&quot;/opt/syslog-ng/var/run/syslog-ng.ctl&quot; persist_file=&quot;/opt/syslog-ng/var/syslog-ng.persist&quot; pidfile=&quot;/opt/syslog-ng/var/run/syslog-ng.pid&quot;</p>
<p>Additional parameter for Premium Edition 6 only: qdisk_dir=&quot;/opt/syslog-ng/var/&quot;</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>configfile</b></p>
<p>This parameter specifies a configuration file for a syslog-ng instance managed by this RA.</p><p>(required, string, no default)</p> <p><b>syslog_ng_binary</b></p>
<p>This parameter specifies syslog-ng's executable file.</p><p>(optional, string, default &quot;/sbin/syslog-ng&quot;)</p> <p><b>syslog_ng_ctl</b></p>
<p>This parameter specifies the path of the syslog-ng-ctl executable file.</p><p>(optional, string, default &quot;/sbin/syslog-ng-ctl&quot;)</p> <p><b>qdisk_dir</b></p>
<p>This parameter specifies the directory used for holding disk buffers of syslog-ng (only supported in Premium Edition 6).</p><p>(optional, string, no default)</p> <p><b>control_file</b></p>
<p>This parameter specifies the path, where syslog-ng would place its control socket, through which it can be controlled.</p><p>(optional, string, no default)</p> <p><b>persist_file</b></p>
<p>This parameter specifies the path for syslog-ng's persist file, which holds persistent information about the mapping of destinations and disk buffers, the internal state of sources, etc.</p><p>(optional, string, no default)</p> <p><b>pidfile</b></p>
<p>This parameter specifies the path where the pid file of syslog-ng resides.</p><p>(optional, string, no default)</p> <p><b>start_opts</b></p>
<p>This parameter specifies startup options for a syslog-ng instance managed by this RA. When no value is given, no startup options is used. Don't use option '-F'. It causes a stuck of a start action.</p><p>(optional, string, no default)</p> <p><b>kill_term_timeout</b></p>
<p>On a stop action, a normal stop method(pkill -TERM) is firstly used. And then the confirmation of its completion is waited for the specified seconds by this parameter. The default value is 10.</p><p>(optional, integer, default 10)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 60s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 120s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 60s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 60s. Suggested interval: 60s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a syslog-ng resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_syslog-ng ocf:heartbeat:syslog-ng \
  params \
    configfile=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a syslog-ng resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_syslog-ng ocf:heartbeat:syslog-ng \
  configfile=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
