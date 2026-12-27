---
title: "ocf_heartbeat_sysinfo(7)"
name: "ocf_heartbeat_sysinfo"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_sysinfo/"
description: "ocf_heartbeat_SysInfo – Records various node attributes in the CIB"
---

<p>ocf_heartbeat_SysInfo – Records various node attributes in the CIB</p> <h2>SYNOPSIS</h2>
<pre><code>SysInfo [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This is a SysInfo Resource Agent. It records (in the CIB) various attributes of a node Sample Linux output: arch: i686 os: Linux-2.4.26-gentoo-r14 free_swap: 1999 cpu_info: Intel(R) Celeron(R) CPU 2.40GHz cpu_speed: 4771.02 cpu_cores: 1 cpu_load: 0.00 ram_total: 513 ram_free: 117 root_free: 2.4</p>
<p>Sample Darwin output: arch: i386 os: Darwin-8.6.2 cpu_info: Intel Core Duo cpu_speed: 2.16 cpu_cores: 2 cpu_load: 0.18 ram_total: 2016 ram_free: 787 root_free: 13</p>
<p>Units: free_swap: Mb ram_*: Mb root_free: Gb cpu_speed (Linux): bogomips cpu_speed (Darwin): Ghz</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>pidfile</b></p>
<p>PID file</p><p>(optional, string, default &quot;/run/resource-agents/SysInfo-RESOURCE_ID&quot;)</p> <p><b>delay</b></p>
<p>Interval to allow values to stabilize</p><p>(optional, string, default &quot;0s&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 60s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a SysInfo resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_SysInfo ocf:heartbeat:SysInfo \
  op monitor timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a SysInfo resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_SysInfo ocf:heartbeat:SysInfo \
  op monitor timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
