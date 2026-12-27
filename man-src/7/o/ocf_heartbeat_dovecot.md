---
title: "ocf_heartbeat_dovecot(7)"
name: "ocf_heartbeat_dovecot"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_dovecot/"
description: "ocf_heartbeat_dovecot – Manages a highly available Dovecot IMAP/POP3 server instance"
---

<p>ocf_heartbeat_dovecot – Manages a highly available Dovecot IMAP/POP3 server instance</p> <h2>SYNOPSIS</h2>
<pre><code>dovecot [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This script manages Dovecot as an OCF resource in a high-availability setup.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binary</b></p>
<p>Full path to the Dovecot binary. For example, &quot;/usr/sbin/dovecot&quot;.</p><p>(optional, string, default &quot;/usr/sbin/dovecot&quot;)</p> <p><b>config_file</b></p>
<p>Full path to a Dovecot configuration file. For example, &quot;/etc/dovecot/dovecot.conf&quot;.</p><p>(unique, optional, string, no default)</p> <p><b>pid_file</b></p>
<p>Full path to a Dovecot PID file. For example, &quot;/var/run/dovecot/master.pid&quot;.</p><p>(unique, optional, string, default &quot;/var/run/dovecot/master.pid&quot;)</p> <p><b>parameters</b></p>
<p>The Dovecot daemon may be called with additional parameters. Specify any of them here.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>reload</b></p>
<p>Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 60s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a dovecot resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_dovecot ocf:heartbeat:dovecot \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a dovecot resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_dovecot ocf:heartbeat:dovecot \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
