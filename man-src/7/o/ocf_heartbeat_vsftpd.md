---
title: "ocf_heartbeat_vsftpd(7)"
name: "ocf_heartbeat_vsftpd"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_vsftpd/"
description: "ocf_heartbeat_vsftpd – Manages an vsftpd"
---

<p>ocf_heartbeat_vsftpd – Manages an vsftpd</p> <h2>SYNOPSIS</h2>
<pre><code>vsftpd [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This script manages vsftpd. The parameter background in the vsftpd.conf must be set to yes and setproctitle_enable must be disabled. Otherwise the RA can not work.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binpath</b></p>
<p>The vsftpd binary path. For example, &quot;/usr/sbin/vsftpd&quot;</p><p>(optional, string, default &quot;/usr/sbin/vsftpd&quot;)</p> <p><b>conffile</b></p>
<p>The vsftpd configuration file name with full path. For example, &quot;/etc/vsftpd/vsftpd.conf&quot;</p><p>(optional, string, default &quot;/etc/vsftpd/vsftpd.conf&quot;)</p> <p><b>pidfile</b></p>
<p>The vsftpd pidfile with full path. For example, &quot;/var/run/vsftpd.pid&quot;</p><p>(optional, string, default &quot;/var/run/vsftpd.pid&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 60s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a vsftpd resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_vsftpd ocf:heartbeat:vsftpd \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a vsftpd resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_vsftpd ocf:heartbeat:vsftpd \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
