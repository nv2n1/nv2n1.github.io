---
title: "ocf_heartbeat_rsyncd(7)"
name: "ocf_heartbeat_rsyncd"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_rsyncd/"
description: "ocf_heartbeat_rsyncd – Manages an rsync daemon"
---

<p>ocf_heartbeat_rsyncd – Manages an rsync daemon</p> <h2>SYNOPSIS</h2>
<pre><code>rsyncd [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This script manages rsync daemon</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binpath</b></p>
<p>The rsync binary path. For example, &quot;/usr/bin/rsync&quot;</p><p>(optional, string, default &quot;rsync&quot;)</p> <p><b>conffile</b></p>
<p>The rsync daemon configuration file name with full path. For example, &quot;/etc/rsyncd.conf&quot;</p><p>(optional, string, default &quot;/etc/rsyncd.conf&quot;)</p> <p><b>bwlimit</b></p>
<p>This option allows you to specify a maximum transfer rate in kilobytes per second. This option is most effective when using rsync with large files (several megabytes and up). Due to the nature of rsync transfers, blocks of data are sent, then if rsync determines the transfer was too fast, it will wait before sending the next data block. The result is an average transfer rate equaling the specified limit. A value of zero specifies no limit.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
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
<p>The following is an example configuration for a rsyncd resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_rsyncd ocf:heartbeat:rsyncd \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a rsyncd resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_rsyncd ocf:heartbeat:rsyncd \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
