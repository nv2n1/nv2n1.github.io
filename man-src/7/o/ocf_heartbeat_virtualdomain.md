---
title: "ocf_heartbeat_virtualdomain(7)"
name: "ocf_heartbeat_virtualdomain"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_virtualdomain/"
description: "ocf_heartbeat_VirtualDomain – Manages virtual domains through the libvirt virtualization framework"
---

<p>ocf_heartbeat_VirtualDomain – Manages virtual domains through the libvirt virtualization framework</p> <h2>SYNOPSIS</h2>
<pre><code>VirtualDomain [start | stop | status | monitor | migrate_to | migrate_from | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource agent for a virtual domain (a.k.a. domU, virtual machine, virtual environment etc., depending on context) managed by libvirtd.</p>
<p>This resource agent may be configured for <i>native migration</i> if available in the cluster manager. For Pacemaker, the <i>allow-migrate=&quot;true&quot;</i> meta attribute enables native migration.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>config</b></p>
<p>Absolute path to the libvirt configuration file, for this virtual domain.</p><p>(unique, required, string, no default)</p> <p><b>hypervisor</b></p>
<p>Hypervisor URI to connect to. See the libvirt documentation for details on supported URI formats. The default is system dependent. Determine the system's default uri by running 'virsh --quiet uri'.</p><p>(optional, string, no default)</p> <p><b>force_stop</b></p>
<p>Always forcefully shut down (&quot;destroy&quot;) the domain on stop. The default behavior is to resort to a forceful shutdown only after a graceful shutdown attempt has failed. You should only set this to true if your virtual domain (or your virtualization backend) does not support graceful shutdown.</p><p>(optional, boolean, default 0)</p> <p><b>migration_transport</b></p>
<p>Transport used to connect to the remote hypervisor while migrating. Please refer to the libvirt documentation for details on transports available. If this parameter is omitted, the resource will use libvirt's default transport to connect to the remote hypervisor.</p><p>(optional, string, no default)</p> <p><b>migration_user</b></p>
<p>The username will be used in the remote libvirt remoteuri/migrateuri. No user will be given (which means root) in the username if omitted</p><p>If remoteuri is set, migration_user will be ignored.</p>
<p>(optional, string, no default)</p> <p><b>migration_downtime</b></p>
<p>Define max downtime during live migration in milliseconds</p><p>(optional, integer, default 0)</p> <p><b>migration_speed</b></p>
<p>Define live migration speed per resource in MiB/s</p><p>(optional, integer, default 0)</p> <p><b>migration_network_suffix</b></p>
<p>Use a dedicated migration network. The migration URI is composed by adding this parameters value to the end of the node name. If the node name happens to be an FQDN (as opposed to an unqualified host name), insert the suffix immediately prior to the first period (.) in the FQDN. At the moment Qemu/KVM and Xen migration via a dedicated network is supported.</p><p>Note: Be sure this composed host name is locally resolvable and the associated IP is reachable through the favored network. This suffix will be added to the remoteuri and migrateuri parameters.</p>
<p>See also the migrate_options parameter below.</p>
<p>(optional, string, no default)</p> <p><b>migrateuri</b></p>
<p>You can also specify here if the calculated migrate URI is unsuitable for your environment.</p><p>If migrateuri is set then migration_network_suffix, migrateport and</p>
<p>--migrateuri in migrate_options are effectively ignored. Use &quot;%n&quot; as the placeholder for the target node name.</p>
<p>Please refer to the libvirt documentation for details on guest migration.</p>
<p>(optional, string, no default)</p> <p><b>migrate_options</b></p>
<p>Extra virsh options for the guest live migration. You can also specify here --migrateuri if the calculated migrate URI is unsuitable for your environment. If --migrateuri is set then migration_network_suffix and migrateport are effectively ignored. Use &quot;%n&quot; as the placeholder for the target node name.</p><p>Please refer to the libvirt documentation for details on guest migration.</p>
<p>(optional, string, no default)</p> <p><b>monitor_scripts</b></p>
<p>To additionally monitor services within the virtual domain, add this parameter with a list of scripts to monitor.</p><p>Note: when monitor scripts are used, the start and migrate_from operations will complete only when all monitor scripts have completed successfully. Be sure to set the timeout of these operations to accommodate this delay.</p>
<p>(optional, string, no default)</p> <p><b>autoset_utilization_cpu</b></p>
<p>If set true, the agent will detect the number of domainU's vCPUs from virsh, and put it into the CPU utilization of the resource when the monitor is executed.</p><p>(optional, boolean, default true)</p> <p><b>autoset_utilization_host_memory</b></p>
<p>If set true, the agent will detect the number of *Max memory* from virsh, and put it into the host_memory utilization of the resource when the monitor is executed.</p><p>(optional, boolean, default true)</p> <p><b>autoset_utilization_hv_memory</b></p>
<p>If set true, the agent will detect the number of *Max memory* from virsh, and put it into the hv_memory utilization of the resource when the monitor is executed.</p><p>(optional, boolean, default true)</p> <p><b>unset_utilization_cpu</b></p>
<p>If set true then the agent will remove the cpu utilization resource when the monitor is executed.</p><p>(optional, boolean, default false)</p> <p><b>unset_utilization_host_memory</b></p>
<p>If set true then the agent will remove the host_memory utilization resource when the monitor is executed.</p><p>(optional, boolean, default false)</p> <p><b>unset_utilization_hv_memory</b></p>
<p>If set true then the agent will remove the hv_memory utilization resource when the monitor is executed.</p><p>(optional, boolean, default false)</p> <p><b>migrateport</b></p>
<p>This port will be used in the qemu migrateuri. If unset, the port will be a random highport.</p><p>(optional, integer, no default)</p> <p><b>remoteuri</b></p>
<p>Use this URI as virsh connection URI to commuicate with a remote hypervisor.</p><p>If remoteuri is set then migration_user and migration_network_suffix are effectively ignored. Use &quot;%n&quot; as the placeholder for the target node name.</p>
<p>Please refer to the libvirt documentation for details on guest migration.</p>
<p>(optional, string, no default)</p> <p><b>save_config_on_stop</b></p>
<p>Changes to a running VM's config are normally lost on stop. This parameter instructs the RA to save the configuration back to the xml file provided in the &quot;config&quot; parameter.</p><p>(optional, boolean, no default)</p> <p><b>sync_config_on_stop</b></p>
<p>Setting this automatically enables save_config_on_stop. When enabled this parameter instructs the RA to call csync2 -x to synchronize the file to all nodes. csync2 must be properly set up for this to work.</p><p>(optional, boolean, no default)</p> <p><b>snapshot</b></p>
<p>Path to the snapshot directory where the virtual machine image will be stored. When this parameter is set, the virtual machine's RAM state will be saved to a file in the snapshot directory when stopped. If on start a state file is present for the domain, the domain will be restored to the same state it was in right before it stopped last. This option is incompatible with the 'force_stop' option.</p><p>(optional, string, no default)</p> <p><b>backingfile</b></p>
<p>When the VM is used in Copy-On-Write mode, this is the backing file to use (with its full path). The VMs image will be created based on this backing file. This backing file will never be changed during the life of the VM.</p><p>(optional, string, no default)</p> <p><b>stateless</b></p>
<p>If set to true and backingfile is defined, the start of the VM will systematically create a new qcow2 based on the backing file, therefore the VM will always be stateless. If set to false, the start of the VM will use the COW (&lt;vmname&gt;.qcow2) file if it exists, otherwise the first start will create a new qcow2 based on the backing file given as backingfile.</p><p>(optional, boolean, default false)</p> <p><b>copyindirs</b></p>
<p>List of directories for the virt-copy-in before booting the VM. Used only in stateless mode.</p><p>(optional, string, no default)</p> <p><b>shutdown_mode</b></p>
<p>virsh shutdown method to use. Please verify that it is supported by your virsh toolsed with 'virsh help shutdown' When this parameter is set --mode shutdown_mode is passed as an additional argument to the 'virsh shutdown' command. One can use this option in case default acpi method does not work. Verify that this mode is supported by your VM. By default --mode is not passed.</p><p>(optional, string, no default)</p> <p><b>start_resources</b></p>
<p>Start the virtual storage pools and networks used by the virtual machine before starting it or before live migrating it.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 90s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 90s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>migrate_from</b></p>
<p>Executes steps necessary for migrating the resource <i>away from</i> the node. Suggested minimum timeout: 60s.</p>
<p><b>migrate_to</b></p>
<p>Executes steps necessary for migrating the resource <i>to</i> the node. Suggested minimum timeout: 120s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a VirtualDomain resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_VirtualDomain ocf:heartbeat:VirtualDomain \
  params \
    config=<i>string</i> \
  meta allow-migrate=&quot;true&quot; \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a VirtualDomain resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_VirtualDomain ocf:heartbeat:VirtualDomain \
  config=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
