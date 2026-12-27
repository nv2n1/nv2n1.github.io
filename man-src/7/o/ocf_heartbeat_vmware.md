---
title: "ocf_heartbeat_vmware(7)"
name: "ocf_heartbeat_vmware"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_vmware/"
description: "ocf_heartbeat_vmware – Manages VMWare Server 2.0 virtual machines"
---

<p>ocf_heartbeat_vmware – Manages VMWare Server 2.0 virtual machines</p> <h2>SYNOPSIS</h2>
<pre><code>vmware [start | stop | monitor | meta-data]</code></pre><h2>DESCRIPTION</h2>
<p>OCF compliant script to control vmware server 2.0 virtual machines.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>vmxpath</b></p>
<p>VMX configuration file path</p><p>(required, string, no default)</p> <p><b>vimshbin</b></p>
<p>vmware-vim-cmd executable path</p><p>(optional, string, default &quot;/usr/bin/vmware-vim-cmd&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 600s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 600s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 300s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a vmware resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_vmware ocf:heartbeat:vmware \
  params \
    vmxpath=<i>string</i> \
  op monitor timeout=&quot;30s&quot; interval=&quot;300s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a vmware resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_vmware ocf:heartbeat:vmware \
  vmxpath=<i>string</i> \
  op monitor timeout=&quot;30s&quot; interval=&quot;300s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
