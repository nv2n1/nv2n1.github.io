---
title: "ocf_heartbeat_squid(7)"
name: "ocf_heartbeat_squid"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_squid/"
description: "ocf_heartbeat_Squid – Manages a Squid proxy server instance"
---

<p>ocf_heartbeat_Squid – Manages a Squid proxy server instance</p> <h2>SYNOPSIS</h2>
<pre><code>Squid [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>The resource agent of Squid. This manages a Squid instance as an HA resource.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>squid_exe</b></p>
<p>This is a required parameter. This parameter specifies squid's executable file.</p><p>(required, string, no default)</p> <p><b>squid_conf</b></p>
<p>This is a required parameter. This parameter specifies a configuration file for a squid instance managed by this RA.</p><p>(unique, required, string, no default)</p> <p><b>squid_opts</b></p>
<p>This is a optional parameter. This parameter specifies the start options.</p><p>(optional, string, no default)</p> <p><b>squid_pidfile</b></p>
<p>Deprecated - do not use anymore</p><p>(unique, optional, string, no default)</p> <p><b>squid_port</b></p>
<p>This is a required parameter. This parameter specifies a port number for a squid instance managed by this RA. If multiple ports are used, you must specify only one of them.</p><p>(unique, required, integer, no default)</p> <p><b>squid_stop_timeout</b></p>
<p>On stop, a squid shutdown is invoked first. If the resource doesn't stop within this timeout, we resort to stopping processes by sending signals and finally KILLing them.</p><p>(optional, integer, default 10)</p> <p><b>debug_mode</b></p>
<p>This is an optional parameter. This RA runs in debug mode when this parameter includes 'x' or 'v'. If 'x' is included, both of STDOUT and STDERR redirect to the logfile specified by &quot;debug_log&quot;, and then the builtin shell option 'x' is turned on. It is similar about 'v'.</p><p>(optional, string, no default)</p> <p><b>debug_log</b></p>
<p>This is an optional parameter. This parameter specifies a destination file for debug logs and works only if this RA run in debug mode. Refer to &quot;debug_mode&quot; about debug mode. If no value is given but is required, it's constructed according to the following rules: &quot;/var/log/&quot; as a directory part, the basename of the configuration file given by &quot;syslog_ng_conf&quot; as a basename part, &quot;.log&quot; as a suffix.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 60s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 120s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 60s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a Squid resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_Squid ocf:heartbeat:Squid \
  params \
    squid_exe=<i>string</i> \
    squid_conf=<i>string</i> \
    squid_port=<i>integer</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a Squid resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_Squid ocf:heartbeat:Squid \
  squid_exe=<i>string</i> \
  squid_conf=<i>string</i> \
  squid_port=<i>integer</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
