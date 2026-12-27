---
title: "ocf_heartbeat_minio(7)"
name: "ocf_heartbeat_minio"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_minio/"
description: "ocf_heartbeat_minio – OCF Resource Agent compliant Minio server script."
---

<p>ocf_heartbeat_minio – OCF Resource Agent compliant Minio server script.</p> <h2>SYNOPSIS</h2>
<pre><code>minio [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This script manages Minio in an Active-Passive setup</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binary</b></p>
<p>The Minio server binary</p><p>(optional, string, default &quot;/opt/minio/minio-server&quot;)</p> <p><b>confdir</b></p>
<p>The Minio configuration directory path. For example, &quot;/etc/minio&quot;</p><p>(optional, string, default &quot;/etc/minio&quot;)</p> <p><b>pidfile</b></p>
<p>The Minio PID file. The location of the PID file.</p><p>(optional, string, default &quot;/var/run/minio.pid&quot;)</p> <p><b>address</b></p>
<p>Address to bind minio to.</p><p>(optional, string, default &quot;:9000&quot;)</p> <p><b>volumepaths</b></p>
<p>The storage volumes for minio to use.</p><p>(optional, string, default &quot;/home/shared&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 60s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 2s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a minio resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_minio ocf:heartbeat:minio \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a minio resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_minio ocf:heartbeat:minio \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
