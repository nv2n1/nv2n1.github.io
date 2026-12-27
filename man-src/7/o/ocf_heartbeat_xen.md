---
title: "ocf_heartbeat_xen(7)"
name: "ocf_heartbeat_xen"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_xen/"
description: "ocf_heartbeat_Xen – Manages Xen unprivileged domains (DomUs)"
---

<p>ocf_heartbeat_Xen – Manages Xen unprivileged domains (DomUs)</p> <h2>SYNOPSIS</h2>
<pre><code>Xen [start | stop | monitor | migrate_to | migrate_from | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource Agent for the Xen Hypervisor. Manages Xen virtual machine instances by mapping cluster resource start and stop, to Xen create and shutdown, respectively.</p>
<p>A note on names</p>
<p>We will try to extract the name from the config file (the xmfile attribute). If you use a simple assignment statement, then you should be fine. Otherwise, if there's some python acrobacy involved such as dynamically assigning names depending on other variables, and we will try to detect this, then please set the name attribute. You should also do that if there is any chance of a pathological situation where a config file might be missing, for example if it resides on a shared storage. If all fails, we finally fall back to the instance id to preserve backward compatibility.</p>
<p>Para-virtualized guests can also be migrated by enabling the meta_attribute allow-migrate.</p>
<p>This resource agent may be configured for <i>native migration</i> if available in the cluster manager. For Pacemaker, the <i>allow-migrate=&quot;true&quot;</i> meta attribute enables native migration.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>xmfile</b></p>
<p>Absolute path to the Xen control file, for this virtual machine.</p><p>(required, string, default &quot;/etc/xen/vm/MyDomU&quot;)</p> <p><b>name</b></p>
<p>Name of the virtual machine.</p><p>(optional, string, no default)</p> <p><b>shutdown_timeout</b></p>
<p>The Xen agent will first try an orderly shutdown using xl shutdown. Should this not succeed within this timeout, the agent will escalate to xl destroy, forcibly killing the node.</p><p>If this is not set, it will default to two-third of the stop action timeout.</p>
<p>Setting this value to 0 forces an immediate destroy.</p>
<p>(optional, string, no default)</p> <p><b>shutdown_acpi</b></p>
<p>Handle shutdown by simulating an ACPI power button event. Enable this to allow graceful shutdown for HVM domains without installed PV drivers.</p><p>(optional, boolean, default 0)</p> <p><b>allow_mem_management</b></p>
<p>This parameter enables dynamic adjustment of memory for start and stop actions used for Dom0 and the DomUs. The default is to not adjust memory dynamically.</p><p>(optional, boolean, default 0)</p> <p><b>node_ip_attribute</b></p>
<p>In case of a live migration, the system will default to using the IP address associated with the hostname via DNS or /etc/hosts.</p><p>This parameter allows you to specify a node attribute that will be queried instead for the target node, overriding the IP address. This allows you to use a dedicated network for live migration traffic to a specific node.</p>
<p>Warning: make very sure the IP address does point to the right node. Or else the live migration will end up somewhere else, greatly confusing the cluster and causing havoc.</p>
<p>(optional, string, no default)</p> <p><b>reserved_Dom0_memory</b></p>
<p>In case memory management is used, this parameter defines the minimum amount of memory to be reserved for the dom0. The default minimum memory is 512MB.</p><p>(optional, string, default &quot;512&quot;)</p> <p><b>autoset_utilization_cpu</b></p>
<p>If set true, the agent will detect the number of domain's vCPUs from Xen, and put it into the CPU utilization of the resource when the monitor is executed. Before enabling make sure node utilization is also set (using NodeUtilization agent or manually) or the resource might not be able to start anywhere.</p><p>(optional, boolean, default false)</p> <p><b>autoset_utilization_hv_memory</b></p>
<p>If set true, the agent will detect the number of memory from Xen, and put it into the hv_memory utilization of the resource when the monitor is executed. Before enabling make sure node utilization is also set (using NodeUtilization agent or manually) or the resource might not be able to start anywhere.</p><p>(optional, boolean, default false)</p> <p><b>monitor_scripts</b></p>
<p>To additionally monitor services within the unprivileged domain, add this parameter with a list of scripts to monitor.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 60s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 40s.</p>
<p><b>migrate_from</b></p>
<p>Executes steps necessary for migrating the resource <i>away from</i> the node. Suggested minimum timeout: 120s.</p>
<p><b>migrate_to</b></p>
<p>Executes steps necessary for migrating the resource <i>to</i> the node. Suggested minimum timeout: 120s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a Xen resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_Xen ocf:heartbeat:Xen \
  params \
    xmfile=&quot;/etc/xen/vm/MyDomU&quot; \
  meta allow-migrate=&quot;true&quot; \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a Xen resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_Xen ocf:heartbeat:Xen \
  xmfile=&quot;/etc/xen/vm/MyDomU&quot; \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
