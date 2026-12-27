---
title: "ocf_heartbeat_ZFS(7)"
name: "ocf_heartbeat_zfs"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_zfs/"
description: "ocf_heartbeat_ZFS – Manages ZFS pools"
---

<p>ocf_heartbeat_ZFS – Manages ZFS pools</p> <h2>SYNOPSIS</h2>
<pre><code>ZFS [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This script manages ZFS pools It can import a ZFS pool or export it</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>pool</b></p>
<p>The name of the ZFS pool to manage, e.g. &quot;tank&quot;.</p><p>(unique, required, string, no default)</p> <p><b>importargs</b></p>
<p>Arguments to zpool import, e.g. &quot;-d /dev/disk/by-id&quot;.</p><p>(optional, string, no default)</p> <p><b>importforce</b></p>
<p>zpool import is given the -f option.</p><p>(optional, boolean, default true)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 60s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 60s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 30s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a ZFS resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_ZFS ocf:heartbeat:ZFS \
  params \
    pool=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;5s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a ZFS resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_ZFS ocf:heartbeat:ZFS \
  pool=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;5s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
