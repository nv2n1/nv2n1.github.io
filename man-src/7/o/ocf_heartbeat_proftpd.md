---
title: "ocf_heartbeat_proftpd(7)"
name: "ocf_heartbeat_proftpd"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_proftpd/"
description: "ocf_heartbeat_proftpd – OCF Resource Agent compliant FTP script."
---

<p>ocf_heartbeat_proftpd – OCF Resource Agent compliant FTP script.</p> <h2>SYNOPSIS</h2>
<pre><code>proftpd [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This script manages Proftpd in an Active-Passive setup</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binary</b></p>
<p>The Proftpd binary</p><p>(optional, string, default &quot;/usr/sbin/proftpd&quot;)</p> <p><b>conffile</b></p>
<p>The Proftpd configuration file name with full path. For example, &quot;/etc/proftpd.conf&quot;</p><p>(optional, string, default &quot;/etc/proftpd.conf&quot;)</p> <p><b>pidfile</b></p>
<p>The Proftpd PID file. The location of the PID file is configured in the Proftpd configuration file.</p><p>(optional, string, default &quot;/var/run/proftpd.pid&quot;)</p> <p><b>curl_binary</b></p>
<p>The absolute path to the curl binary for monitoring with OCF_CHECK_LEVEL greater zero.</p><p>(optional, string, default &quot;/usr/bin/curl&quot;)</p> <p><b>curl_url</b></p>
<p>The URL which is checked by curl with OCF_CHECK_LEVEL greater zero.</p><p>(optional, string, default &quot;ftp://localhost/&quot;)</p> <p><b>test_user</b></p>
<p>The name of the ftp user for monitoring with OCF_CHECK_LEVEL greater zero.</p><p>(optional, string, default &quot;test&quot;)</p> <p><b>test_pass</b></p>
<p>The password of the ftp user for monitoring with OCF_CHECK_LEVEL greater zero.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 60s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 120s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a proftpd resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_proftpd ocf:heartbeat:proftpd \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; \
  op monitor depth=&quot;10&quot; timeout=&quot;20s&quot; interval=&quot;120s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a proftpd resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_proftpd ocf:heartbeat:proftpd \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; \
  op monitor OCF_CHECK_LEVEL=&quot;10&quot; timeout=&quot;20s&quot; interval=&quot;120s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
