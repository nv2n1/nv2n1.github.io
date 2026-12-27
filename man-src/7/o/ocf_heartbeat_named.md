---
title: "ocf_heartbeat_named(7)"
name: "ocf_heartbeat_named"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_named/"
description: "ocf_heartbeat_named – Manages a named server"
---

<p>ocf_heartbeat_named – Manages a named server</p> <h2>SYNOPSIS</h2>
<pre><code>named [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for named (Bind) server. It manages named as an HA resource.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>named</b></p>
<p>Path to the named command.</p><p>(optional, string, default &quot;/usr/sbin/named&quot;)</p> <p><b>rndc</b></p>
<p>Path to the rndc command.</p><p>(optional, string, default &quot;/usr/sbin/rndc&quot;)</p> <p><b>host</b></p>
<p>Path to the host command.</p><p>(optional, string, default &quot;/usr/bin/host&quot;)</p> <p><b>named_user</b></p>
<p>User that should own named process.</p><p>(optional, string, default &quot;named&quot;)</p> <p><b>named_config</b></p>
<p>Configuration file for named.</p><p>(unique, optional, string, no default)</p> <p><b>named_pidfile</b></p>
<p>PIDFILE file for named.</p><p>(unique, optional, string, default &quot;/var/run/named/named.pid&quot;)</p> <p><b>named_rootdir</b></p>
<p>Directory that named should use for chroot if any.</p><p>(unique, optional, string, no default)</p> <p><b>named_options</b></p>
<p>Options for named process if any.</p><p>(optional, string, no default)</p> <p><b>named_keytab_file</b></p>
<p>named service keytab file (for GSS-TSIG).</p><p>(optional, string, no default)</p> <p><b>rndc_options</b></p>
<p>Options for rndc process if any.</p><p>(optional, string, no default)</p> <p><b>host_options</b></p>
<p>Options for host process if any.</p><p>(optional, string, no default)</p> <p><b>monitor_request</b></p>
<p>Request that shall be sent to named for monitoring. Usually an A record in DNS.</p><p>(optional, string, default &quot;localhost&quot;)</p> <p><b>monitor_response</b></p>
<p>Expected response from named server.</p><p>(optional, string, default &quot;127.0.0.1&quot;)</p> <p><b>monitor_ip</b></p>
<p>IP Address where named listens.</p><p>(optional, string, default &quot;127.0.0.1&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 60s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 60s.</p>
<p><b>reload</b></p>
<p>Suggested minimum timeout: 60s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 30s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>methods</b></p>
<p>Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a named resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_named ocf:heartbeat:named \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;30s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a named resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_named ocf:heartbeat:named \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;30s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
