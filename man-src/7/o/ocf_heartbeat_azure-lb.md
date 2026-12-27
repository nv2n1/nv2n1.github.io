---
title: "ocf_heartbeat_azure-lb(7)"
name: "ocf_heartbeat_azure-lb"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_azure-lb/"
description: "ocf_heartbeat_azure-lb – Answers Azure Load Balancer health probe requests"
---

<p>ocf_heartbeat_azure-lb – Answers Azure Load Balancer health probe requests</p> <h2>SYNOPSIS</h2>
<pre><code>azure-lb [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource agent to answer Azure Load Balancer health probe requests</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>nc</b></p>
<p>The full path of the used binary. This can be nc or socat path. The default is /usr/bin/nc and /usr/bin/socat for SUSE distributions.</p><p>(optional, string, default &quot;/usr/bin/nc&quot;)</p> <p><b>port</b></p>
<p>Port to listen to.</p><p>(optional, string, default &quot;61000&quot;)</p> <p><b>listen</b></p>
<p>This parameter can have following walues: default: Neither -4 nor -6 will be used. The default behavior of socat and nc will be used. socat: Listen only on IPv4 addresses nc: If net.ipv6.bindv6only = 0 =&gt; Listen on both IPv4 and IP6 addresses If net.ipv6.bindv6only = 1 =&gt; Listen only on IPv4 addresses ipv4only: Listen only on IPv4 addresses. ipv6enable: Enable TCP6 support. nc: Listen only on IPv6 addresses independent of net.ipv6.bindv6only socat: If net.ipv6.bindv6only = 0 =&gt; Listen on both IPv4 and IP6 addresses. If net.ipv6.bindv6only = 1 =&gt; Listen only on IPv6 addresses.</p><p>(optional, string, default &quot;default&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a azure-lb resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_azure-lb ocf:heartbeat:azure-lb \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a azure-lb resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_azure-lb ocf:heartbeat:azure-lb \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
