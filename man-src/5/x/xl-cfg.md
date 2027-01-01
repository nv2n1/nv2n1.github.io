---
title: "xl.cfg(5)"
name: "xl-cfg"
section: "5"
letter: "x"
url: "/docs/linux/man/5-xl-cfg/"
description: "xl.cfg – xl domain configuration file syntax"
---

<p>xl.cfg – xl domain configuration file syntax</p> <h2>SYNOPSIS</h2>
<pre><code> /etc/xen/xldomain</code></pre><h2>DESCRIPTION</h2>
<p>Creating a VM (a domain in Xen terminology, sometimes called a guest) with xl requires the provision of a domain configuration file. Typically, these live in <i>/etc/xen/DOMAIN.cfg</i>, where DOMAIN is the name of the domain.</p> <h2>SYNTAX</h2>
<p>A domain configuration file consists of a series of options, specified by using &quot;KEY=VALUE&quot; pairs.</p>
<p>Some &quot;KEY&quot;s are mandatory, some are general options which apply to any guest type, while others relate only to specific guest types (e.g. PV or HVM guests).</p>
<p>A &quot;VALUE&quot; can be one of:</p>
<dl> 
<dt><b>&quot;STRING&quot;</b></dt> 
<dd>A string, surrounded by either single or double quotes. But if the STRING is part of a SPEC_STRING, the quotes should be omitted.</dd> 
<dt><b>NUMBER</b></dt> 
<dd>A number, in either decimal, octal (using a 0 prefix) or hexadecimal (using a &quot;0x&quot; prefix) format.</dd> 
<dt><b>BOOLEAN</b></dt> 
<dd>A &quot;NUMBER&quot; interpreted as &quot;False&quot; (0) or &quot;True&quot; (any other value).</dd> 
<dt><b>[ VALUE, VALUE, ... ]</b></dt> 
<dd>A list of &quot;VALUE&quot;s of the above types. Lists can be heterogeneous and nested.</dd>
</dl>
<p>The semantics of each &quot;KEY&quot; defines which type of &quot;VALUE&quot; is required.</p>
<p>Pairs may be separated either by a newline or a semicolon. Both of the following are valid:</p>

<pre>  name=&quot;h0&quot;
  type=&quot;hvm&quot;
  name=&quot;h0&quot;; type=&quot;hvm&quot;
</pre> <h2>OPTIONS</h2> <h3>Mandatory Configuration Items</h3>
<p>The following key is mandatory for any guest type.</p>
<dl> 
<dt><b>name=&quot;NAME&quot;</b></dt> 
<dd>Specifies the name of the domain. Names of domains existing on a single host must be unique.</dd>
</dl> <h3>Selecting Guest Type</h3>
<dl> 
<dt><b>type=&quot;pv&quot;</b></dt> 
<dd>Specifies that this is to be a PV domain, suitable for hosting Xen-aware guest operating systems. This is the default on x86.</dd> 
<dt><b>type=&quot;pvh&quot;</b></dt> 
<dd>Specifies that this is to be an PVH domain. That is a lightweight HVM-like guest without a device model and without many of the emulated devices available to HVM guests. Note that this mode requires a PVH aware kernel on x86. This is the default on Arm.</dd> 
<dt><b>type=&quot;hvm&quot;</b></dt> 
<dd>Specifies that this is to be an HVM domain. That is, a fully virtualised computer with emulated BIOS, disk and network peripherals, etc.</dd>
</dl>
<p><i>Deprecated guest type selection</i></p>
<p>Note that the builder option is being deprecated in favor of the type option.</p>
<dl> 
<dt><b>builder=&quot;generic&quot;</b></dt> 
<dd>Specifies that this is to be a PV domain, suitable for hosting Xen-aware guest operating systems. This is the default.</dd> 
<dt><b>builder=&quot;hvm&quot;</b></dt> 
<dd>Specifies that this is to be an HVM domain. That is, a fully virtualised computer with emulated BIOS, disk and network peripherals, etc.</dd>
</dl> <h3>General Options</h3>
<p>The following options apply to guests of any type.</p>
<p><i>CPU Allocation</i></p>
<dl> 
<dt><b>pool=&quot;CPUPOOLNAME&quot;</b></dt> 
<dd>Put the guest's vCPUs into the named CPU pool.</dd> 
<dt><b>vcpus=N</b></dt> 
<dd>Start the guest with N vCPUs initially online.</dd> 
<dt><b>maxvcpus=M</b></dt> 
<dd>Allow the guest to bring up a maximum of M vCPUs. When starting the guest, if <b>vcpus=N</b> is less than <b>maxvcpus=M</b> then the first <b>N</b> vCPUs will be created online and the remainder will be created offline.</dd> 
<dt><b>cpus=&quot;CPULIST&quot;</b></dt> 
<dd>List of host CPUs the guest is allowed to use. Default is no pinning at all (more on this below). A &quot;CPULIST&quot; may be specified as follows:</dd>
</dl> <dl> 
<dt>&quot;all&quot;</dt> 
<dd>To allow all the vCPUs of the guest to run on all the CPUs on the host.</dd> 
<dt>&quot;0-3,5,^1&quot;</dt> 
<dd>To allow all the vCPUs of the guest to run on CPUs 0,2,3,5. It is possible to combine this with &quot;all&quot;, meaning &quot;all,^7&quot; results in all the vCPUs of the guest being allowed to run on all the CPUs of the host except CPU 7.</dd> 
<dt>&quot;nodes:0-3,^node:2&quot;</dt> 
<dd>To allow all the vCPUs of the guest to run on the CPUs from NUMA nodes 0,1,3 of the host. So, if CPUs 0-3 belong to node 0, CPUs 4-7 belong to node 1, CPUs 8-11 to node 2 and CPUs 12-15 to node 3, the above would mean all the vCPUs of the guest would be allowed to run on CPUs 0-7,12-15. <p>Combining this notation with the one above is possible. For instance, &quot;1,node:1,^6&quot;, means all the vCPUs of the guest will run on CPU 1 and on all the CPUs of NUMA node 1, but not on CPU 6. Following the same example as above, that would be CPUs 1,4,5,7.</p> <p>Combining this with &quot;all&quot; is also possible, meaning &quot;all,^node:1&quot; results in all the vCPUs of the guest running on all the CPUs on the host, except for the CPUs belonging to the host NUMA node 1.</p> </dd> 
<dt>[&quot;2&quot;, &quot;3-8,^5&quot;]</dt> 
<dd>To ask for specific vCPU mapping. That means (in this example), vCPU 0 of the guest will run on CPU 2 of the host and vCPU 1 of the guest will run on CPUs 3,4,6,7,8 of the host (excluding CPU 5). <p>More complex notation can be also used, exactly as described above. So &quot;all,^5-8&quot;, or just &quot;all&quot;, or &quot;node:0,node:2,^9-11,18-20&quot; are all legal, for each element of the list.</p> </dd>
</dl> <p>If this option is not specified, no vCPU to CPU pinning is established, and the vCPUs of the guest can run on all the CPUs of the host. If this option is specified, the intersection of the vCPU pinning mask, provided here, and the soft affinity mask, if provided via <b>cpus_soft=</b>, is utilized to compute the domain node-affinity for driving memory allocations.</p> <dl> 
<dt><b>cpus_soft=&quot;CPULIST&quot;</b></dt> 
<dd>Exactly as <b>cpus=</b>, but specifies soft affinity, rather than pinning (hard affinity). When using the credit scheduler, this means what CPUs the vCPUs of the domain prefer. <p>A &quot;CPULIST&quot; is specified exactly as for <b>cpus=</b>, detailed earlier in the manual.</p> <p>If this option is not specified, the vCPUs of the guest will not have any preference regarding host CPUs. If this option is specified, the intersection of the soft affinity mask, provided here, and the vCPU pinning, if provided via <b>cpus=</b>, is utilized to compute the domain node-affinity for driving memory allocations.</p> <p>If this option is not specified (and <b>cpus=</b> is not specified either), libxl automatically tries to place the guest on the least possible number of nodes. A heuristic approach is used for choosing the best node (or set of nodes), with the goal of maximizing performance for the guest and, at the same time, achieving efficient utilization of host CPUs and memory. In that case, the soft affinity of all the vCPUs of the domain will be set to host CPUs belonging to NUMA nodes chosen during placement.</p> <p>For more details, see <b>xl-numa-placement</b>(7).</p> </dd>
</dl>
<p><i>CPU Scheduling</i></p>
<dl> 
<dt><b>cpu_weight=WEIGHT</b></dt> 
<dd>A domain with a weight of 512 will get twice as much CPU as a domain with a weight of 256 on a contended host. Legal weights range from 1 to 65535 and the default is 256. Honoured by the credit and credit2 schedulers.</dd> 
<dt><b>cap=N</b></dt> 
<dd>The cap optionally fixes the maximum amount of CPU a domain will be able to consume, even if the host system has idle CPU cycles. The cap is expressed as a percentage of one physical CPU: 100 is 1 physical CPU, 50 is half a CPU, 400 is 4 CPUs, etc. The default, 0, means there is no cap. Honoured by the credit and credit2 schedulers. <p><b>NOTE</b>: Many systems have features that will scale down the computing power of a CPU that is not 100% utilized. This can be done in the operating system, but can also sometimes be done below the operating system, in the BIOS. If you set a cap such that individual cores are running at less than 100%, this may have an impact on the performance of your workload over and above the impact of the cap. For example, if your processor runs at 2GHz, and you cap a VM at 50%, the power management system may also reduce the clock speed to 1GHz; the effect will be that your VM gets 25% of the available power (50% of 1GHz) rather than 50% (50% of 2GHz). If you are not getting the performance you expect, look at performance and CPU frequency options in your operating system and your BIOS.</p> </dd>
</dl>
<p><i>Memory Allocation</i></p>
<dl> 
<dt><b>memory=MBYTES</b></dt> 
<dd>Start the guest with MBYTES megabytes of RAM.</dd> 
<dt><b>maxmem=MBYTES</b></dt> 
<dd>Specifies the maximum amount of memory a guest can ever see. The value of <b>maxmem=</b> must be equal to or greater than that of <b>memory=</b>. <p>In combination with <b>memory=</b> it will start the guest &quot;pre-ballooned&quot;, if the values of <b>memory=</b> and <b>maxmem=</b> differ. A &quot;pre-ballooned&quot; HVM guest needs a balloon driver, without a balloon driver it will crash.</p> <p><b>NOTE</b>: Because of the way ballooning works, the guest has to allocate memory to keep track of maxmem pages, regardless of how much memory it actually has available to it. A guest with maxmem=262144 and memory=8096 will report significantly less memory available for use than a system with maxmem=8096 memory=8096 due to the memory overhead of having to track the unused pages.</p> </dd>
</dl>
<p><i>Guest Virtual NUMA Configuration</i></p>
<dl> 
<dt><b>vnuma=[ VNODE_SPEC, VNODE_SPEC, ... ]</b></dt> 
<dd>Specify virtual NUMA configuration with positional arguments. The nth <b>VNODE_SPEC</b> in the list specifies the configuration of the nth virtual node. <p>Note that virtual NUMA is not supported for PV guests yet, because there is an issue with the CPUID instruction handling that affects PV virtual NUMA. Furthermore, guests with virtual NUMA cannot be saved or migrated because the migration stream does not preserve node information.</p> <p>Each <b>VNODE_SPEC</b> is a list, which has a form of &quot;[VNODE_CONFIG_OPTION, VNODE_CONFIG_OPTION, ... ]&quot; (without the quotes).</p> <p>For example, vnuma = [ [&quot;pnode=0&quot;,&quot;size=512&quot;,&quot;vcpus=0-4&quot;,&quot;vdistances=10,20&quot;] ] means vnode 0 is mapped to pnode 0, has 512MB ram, has vcpus 0 to 4, the distance to itself is 10 and the distance to vnode 1 is 20.</p> <p>Each <b>VNODE_CONFIG_OPTION</b> is a quoted &quot;KEY=VALUE&quot; pair. Supported <b>VNODE_CONFIG_OPTION</b>s are (they are all mandatory at the moment):</p> </dd>
</dl> <dl> 
<dt><b>pnode=NUMBER</b></dt> 
<dd>Specifies which physical node this virtual node maps to.</dd> 
<dt><b>size=MBYTES</b></dt> 
<dd>Specifies the size of this virtual node. The sum of memory sizes of all vnodes will become <b>maxmem=</b>. If <b>maxmem=</b> is specified separately, a check is performed to make sure the sum of all vnode memory matches <b>maxmem=</b>.</dd> 
<dt><b>vcpus=&quot;CPUSTRING&quot;</b></dt> 
<dd>Specifies which vCPUs belong to this node. <b>&quot;CPUSTRING&quot;</b> is a string of numerical values separated by a comma. You can specify a range and/or a single CPU. An example would be &quot;vcpus=0-5,8&quot;, which means you specified vCPU 0 to vCPU 5, and vCPU 8.</dd> 
<dt><b>vdistances=NUMBER, NUMBER, ... </b></dt> 
<dd>Specifies the virtual distance from this node to all nodes (including itself) with positional arguments. For example, &quot;vdistance=10,20&quot; for vnode 0 means the distance from vnode 0 to vnode 0 is 10, from vnode 0 to vnode 1 is 20. The number of arguments supplied must match the total number of vnodes. <p>Normally you can use the values from <b>xl info -n</b> or <b>numactl</b> <b>--hardware</b> to fill the vdistances list.</p> </dd>
</dl> 
<p><i>Event Actions</i></p>
<dl> 
<dt><b>on_poweroff=&quot;ACTION&quot;</b></dt> 
<dd>Specifies what should be done with the domain if it shuts itself down. The <b>ACTION</b>s are:</dd>
</dl> <dl> 
<dt><b>destroy</b></dt> 
<dd>destroy the domain</dd> 
<dt><b>restart</b></dt> 
<dd>destroy the domain and immediately create a new domain with the same configuration</dd> 
<dt><b>rename-restart</b></dt> 
<dd>rename the domain which terminated, and then immediately create a new domain with the same configuration as the original</dd> 
<dt><b>preserve</b></dt> 
<dd>keep the domain. It can be examined, and later destroyed with <b>xl destroy</b>.</dd> 
<dt><b>coredump-destroy</b></dt> 
<dd>write a &quot;coredump&quot; of the domain to <i>/var/lib/xen/dump/NAME</i> and then destroy the domain.</dd> 
<dt><b>coredump-restart</b></dt> 
<dd>write a &quot;coredump&quot; of the domain to <i>/var/lib/xen/dump/NAME</i> and then restart the domain.</dd> 
<dt><b>soft-reset</b></dt> 
<dd>Reset all Xen specific interfaces for the Xen-aware HVM domain allowing it to reestablish these interfaces and continue executing the domain. PV and non-Xen-aware HVM guests are not supported.</dd>
</dl> <p>The default for <b>on_poweroff</b> is <b>destroy</b>.</p> <dl> 
<dt><b>on_reboot=&quot;ACTION&quot;</b></dt> 
<dd>Action to take if the domain shuts down with a reason code requesting a reboot. Default is <b>restart</b>.</dd> 
<dt><b>on_watchdog=&quot;ACTION&quot;</b></dt> 
<dd>Action to take if the domain shuts down due to a Xen watchdog timeout. Default is <b>destroy</b>.</dd> 
<dt><b>on_crash=&quot;ACTION&quot;</b></dt> 
<dd>Action to take if the domain crashes. Default is <b>destroy</b>.</dd> 
<dt><b>on_soft_reset=&quot;ACTION&quot;</b></dt> 
<dd>Action to take if the domain performs a 'soft reset' (e.g. does <b>kexec</b>). Default is <b>soft-reset</b>.</dd>
</dl>
<p><i>Direct Kernel Boot</i></p>
<p>Direct kernel boot allows booting guests with a kernel and an initrd stored on a filesystem available to the host physical machine, allowing command line arguments to be passed directly. PV guest direct kernel boot is supported. HVM guest direct kernel boot is supported with some limitations (it's supported when using <b>qemu-xen</b> and the default BIOS 'seabios', but not supported in case of using <b>stubdom-dm</b> and the old 'rombios'.)</p>
<dl> 
<dt><b>kernel=&quot;PATHNAME&quot;</b></dt> 
<dd>Load the specified file as the kernel image.</dd> 
<dt><b>ramdisk=&quot;PATHNAME&quot;</b></dt> 
<dd>Load the specified file as the ramdisk.</dd> 
<dt><b>cmdline=&quot;STRING&quot;</b></dt> 
<dd>Append <b>STRING</b> to the kernel command line. (Note: the meaning of this is guest specific). It can replace <b>root=&quot;STRING&quot;</b> along with <b>extra=&quot;STRING&quot;</b> and is preferred. When <b>cmdline=&quot;STRING&quot;</b> is set, <b>root=&quot;STRING&quot;</b> and <b>extra=&quot;STRING&quot;</b> will be ignored.</dd> 
<dt><b>root=&quot;STRING&quot;</b></dt> 
<dd>Append <b>root=STRING</b> to the kernel command line (Note: the meaning of this is guest specific).</dd> 
<dt><b>extra=&quot;STRING&quot;</b></dt> 
<dd>Append <b>STRING</b> to the kernel command line. (Note: the meaning of this is guest specific).</dd>
</dl>
<p><i>Non direct Kernel Boot</i></p>
<p>Non direct kernel boot allows booting guests with a firmware. This can be used by all types of guests, although the selection of options is different depending on the guest type.</p>
<p>This option provides the flexibly of letting the guest decide which kernel they want to boot, while preventing having to poke at the guest file system form the toolstack domain.</p>
<p>PV guest options</p>
<dl> 
<dt><b>firmware=&quot;pvgrub32|pvgrub64&quot;</b></dt> 
<dd>Boots a guest using a para-virtualized version of grub that runs inside of the guest. The bitness of the guest needs to be know, so that the right version of pvgrub can be selected. <p>Note that xl expects to find the pvgrub32.bin and pvgrub64.bin binaries in <i>/usr/lib/xen-4.20/boot</i>.</p> </dd>
</dl>
<p>HVM guest options</p>
<dl> 
<dt><b>firmware=&quot;bios&quot;</b></dt> 
<dd>Boot the guest using the default BIOS firmware, which depends on the chosen device model.</dd> 
<dt><b>firmware=&quot;uefi&quot;</b></dt> 
<dd>Boot the guest using the default UEFI firmware, currently OVMF.</dd> 
<dt><b>firmware=&quot;seabios&quot;</b></dt> 
<dd>Boot the guest using the SeaBIOS BIOS firmware.</dd> 
<dt><b>firmware=&quot;rombios&quot;</b></dt> 
<dd>Boot the guest using the ROMBIOS BIOS firmware.</dd> 
<dt><b>firmware=&quot;ovmf&quot;</b></dt> 
<dd>Boot the guest using the OVMF UEFI firmware.</dd> 
<dt><b>firmware=&quot;PATH&quot;</b></dt> 
<dd>Load the specified file as firmware for the guest.</dd>
</dl>
<p>PVH guest options</p>
<p>Currently there's no firmware available for PVH guests, they should be booted using the <b>Direct Kernel Boot</b> method or the <b>bootloader</b> option.</p>
<dl> 
<dt><b>pvshim=BOOLEAN</b></dt> 
<dd>Whether to boot this guest as a PV guest within a PVH container. Ie, the guest will experience a PV environment, but processor hardware extensions are used to separate its address space to mitigate the Meltdown attack (CVE-2017-5754). <p>Default is false.</p> </dd> 
<dt><b>pvshim_path=&quot;PATH&quot;</b></dt> 
<dd>The PV shim is a specially-built firmware-like executable constructed from the hypervisor source tree. This option specifies to use a non-default shim. Ignored if pvhsim is false.</dd> 
<dt><b>pvshim_cmdline=&quot;STRING&quot;</b></dt> 
<dd>Command line for the shim. Default is &quot;pv-shim console=xen,pv&quot;. Ignored if pvhsim is false.</dd> 
<dt><b>pvshim_extra=&quot;STRING&quot;</b></dt> 
<dd>Extra command line arguments for the shim. If supplied, appended to the value for pvshim_cmdline. Default is empty. Ignored if pvhsim is false.</dd>
</dl>
<p><i>Other Options</i></p>
<dl> 
<dt><b>uuid=&quot;UUID&quot;</b></dt> 
<dd>Specifies the UUID of the domain. If not specified, a fresh unique UUID will be generated.</dd> 
<dt><b>seclabel=&quot;LABEL&quot;</b></dt> 
<dd>Assign an XSM security label to this domain.</dd> 
<dt><b>init_seclabel=&quot;LABEL&quot;</b></dt> 
<dd>Specify an XSM security label used for this domain temporarily during its build. The domain's XSM label will be changed to the execution seclabel (specified by <b>seclabel</b>) once the build is complete, prior to unpausing the domain. With a properly constructed security policy (such as nomigrate_t in the example policy), this can be used to build a domain whose memory is not accessible to the toolstack domain.</dd> 
<dt><b>max_grant_frames=NUMBER</b></dt> 
<dd>Specify the maximum number of grant frames the domain is allowed to have. This value controls how many pages the domain is able to grant access to for other domains, needed e.g. for the operation of paravirtualized devices. The default is settable via <b>xl.conf</b>(5).</dd> 
<dt><b>max_maptrack_frames=NUMBER</b></dt> 
<dd>Specify the maximum number of grant maptrack frames the domain is allowed to have. This value controls how many pages of foreign domains can be accessed via the grant mechanism by this domain. The default value is settable via <b>xl.conf</b>(5).</dd> 
<dt><b>max_grant_version=NUMBER</b></dt> 
<dd>Specify the maximum grant table version the domain is allowed to use. The default value is settable via <b>xl.conf</b>(5).</dd> 
<dt><b>nomigrate=BOOLEAN</b></dt> 
<dd>Disable migration of this domain. This enables certain other features which are incompatible with migration. Currently this is limited to enabling the invariant TSC feature flag in CPUID results when TSC is not emulated.</dd> 
<dt><b>driver_domain=BOOLEAN</b></dt> 
<dd>Specify that this domain is a driver domain. This enables certain features needed in order to run a driver domain.</dd> 
<dt><b>device_tree=PATH</b></dt> 
<dd>Specify a partial device tree (compiled via the Device Tree Compiler). Everything under the node &quot;/passthrough&quot; will be copied into the guest device tree. For convenience, the node &quot;/aliases&quot; is also copied to allow the user to define aliases which can be used by the guest kernel. <p>Given the complexity of verifying the validity of a device tree, this option should only be used with a trusted device tree.</p> <p>Note that the partial device tree should avoid using the phandle 65000 which is reserved by the toolstack.</p> </dd> 
<dt><b>passthrough=&quot;STRING&quot;</b></dt> 
<dd>Specify whether IOMMU mappings are enabled for the domain and hence whether it will be enabled for passthrough hardware. Valid values for this option are:</dd>
</dl> <dl> 
<dt><b>disabled</b></dt> 
<dd>IOMMU mappings are disabled for the domain and so hardware may not be passed through. <p>This option is the default if no passthrough hardware is specified in the domain's configuration.</p> </dd> 
<dt><b>enabled</b></dt> 
<dd>This option enables IOMMU mappings and selects an appropriate default operating mode (see below for details of the operating modes). For HVM/PVH domains running on platforms where the option is available, this is equivalent to <b>share_pt</b>. Otherwise, and also for PV domains, this option is equivalent to <b>sync_pt</b>. <p>This option is the default if passthrough hardware is specified in the domain's configuration.</p> </dd> 
<dt><b>sync_pt</b></dt> 
<dd>This option means that IOMMU mappings will be synchronized with the domain's P2M table as follows: <p>For a PV domain, all writable pages assigned to the domain are identity mapped by MFN in the IOMMU page table. Thus a device driver running in the domain may program passthrough hardware for DMA using MFN values (i.e. host/machine frame numbers) looked up in its P2M.</p> <p>For an HVM/PVH domain, all non-foreign RAM pages present in its P2M will be mapped by GFN in the IOMMU page table. Thus a device driver running in the domain may program passthrough hardware using GFN values (i.e. guest physical frame numbers) without any further translation.</p> <p>This option is not currently available on Arm.</p> </dd> 
<dt><b>share_pt</b></dt> 
<dd>This option is unavailable for a PV domain. For an HVM/PVH domain, this option means that the IOMMU will be programmed to directly reference the domain's P2M table as its page table. From the point of view of a device driver running in the domain this is functionally equivalent to <b>sync_pt</b> but places less load on the hypervisor and so should generally be selected in preference. However, the availability of this option is hardware specific. If <b>xl info</b> reports <b>virt_caps</b> containing <b>iommu_hap_pt_share</b> then this option may be used.</dd> 
<dt><b>default</b></dt> 
<dd>The default, which chooses between <b>disabled</b> and <b>enabled</b> according to whether passthrough devices are enabled in the config file.</dd>
</dl> 
<dl> 
<dt><b>xend_suspend_evtchn_compat=BOOLEAN</b></dt> 
<dd>If this option is <b>true</b> the xenstore path for the domain's suspend event channel will not be created. Instead the old xend behaviour of making the whole xenstore <b>device</b> sub-tree writable by the domain will be re-instated. <p>The existence of the suspend event channel path can cause problems with certain PV drivers running in the guest (e.g. old Red Hat PV drivers for Windows).</p> <p>If this option is not specified then it will default to <b>false</b>.</p> </dd> 
<dt><b>vmtrace_buf_kb=KBYTES</b></dt> 
<dd>Specifies the size of vmtrace buffer that would be allocated for each vCPU belonging to this domain. Disabled (i.e. <b>vmtrace_buf_kb=0</b>) by default. <p><b>NOTE</b>: Acceptable values are platform specific. For Intel Processor Trace, this value must be a power of 2 between 4k and 16M.</p> </dd> 
<dt><b>vpmu=BOOLEAN</b></dt> 
<dd>Currently ARM only. <p>Specifies whether to enable the access to PMU registers by disabling the PMU traps.</p> <p>The PMU registers are not virtualized and the physical registers are directly accessible when this parameter is enabled. There is no interrupt support and Xen will not save/restore the register values on context switches.</p> <p>vPMU, by design and purpose, exposes system level performance information to the guest. Only to be used by sufficiently privileged domains. This feature is currently in experimental state.</p> <p>If this option is not specified then it will default to <b>false</b>.</p> </dd>
</dl> <h3>Devices</h3>
<p>The following options define the paravirtual, emulated and physical devices which the guest will contain.</p>
<dl> 
<dt><b>disk=[ &quot;DISK_SPEC_STRING&quot;, &quot;DISK_SPEC_STRING&quot;, ...]</b></dt> 
<dd>Specifies the disks (both emulated disks and Xen virtual block devices) which are to be provided to the guest, and what objects on the host they should map to. See <b>xl-disk-configuration</b>(5) for more details.</dd> 
<dt><b>vif=[ &quot;NET_SPEC_STRING&quot;, &quot;NET_SPEC_STRING&quot;, ...]</b></dt> 
<dd>Specifies the network interfaces (both emulated network adapters, and Xen virtual interfaces) which are to be provided to the guest. See <b>xl-network-configuration</b>(5) for more details.</dd> 
<dt><b>vtpm=[ &quot;VTPM_SPEC_STRING&quot;, &quot;VTPM_SPEC_STRING&quot;, ...]</b></dt> 
<dd>Specifies the Virtual Trusted Platform module to be provided to the guest. See <b>xen-vtpm</b>(7) for more details. <p>Each <b>VTPM_SPEC_STRING</b> is a comma-separated list of &quot;KEY=VALUE&quot; settings from the following list:</p> </dd>
</dl> <dl> 
<dt><b>backend=domain-id</b></dt> 
<dd>Specifies the backend domain name or id. <b>This value is required!</b> If this domain is a guest, the backend should be set to the vTPM domain name. If this domain is a vTPM, the backend should be set to the vTPM manager domain name.</dd> 
<dt><b>uuid=UUID</b></dt> 
<dd>Specifies the UUID of this vTPM device. The UUID is used to uniquely identify the vTPM device. You can create one using the <b><a href="/docs/linux/man/1-uuidgen/">uuidgen</a>(1)</b> program on unix systems. If left unspecified, a new UUID will be randomly generated every time the domain boots. If this is a vTPM domain, you should specify a value. The value is optional if this is a guest domain.</dd>
</dl> 
<dl> 
<dt><b>p9=[ &quot;9PFS_SPEC_STRING&quot;, &quot;9PFS_SPEC_STRING&quot;, ...]</b></dt> 
<dd>Creates a Xen 9pfs connection to share a filesystem from the backend to the frontend. <p>Each <b>9PFS_SPEC_STRING</b> is a comma-separated list of &quot;KEY=VALUE&quot; settings, from the following list:</p> </dd>
</dl> <dl> 
<dt><b>type=TYPE</b></dt> 
<dd>The backendtype for the PV device. Supported values are <b>qemu</b> and <b>xen_9pfsd</b>. The default is <b>qemu</b>.</dd> 
<dt><b>tag=STRING</b></dt> 
<dd>9pfs tag to identify the filesystem share. The tag is needed on the guest side to mount it. For the backendtype of <b>xen_9pfsd</b> the tag defaults to &quot;Xen&quot;.</dd> 
<dt><b>security_model=&quot;none&quot;</b></dt> 
<dd>Only &quot;none&quot; is supported today, which means that the files are stored using the same credentials as those they have in the guest (no user ownership squash or remap).</dd> 
<dt><b>path=STRING</b></dt> 
<dd>Filesystem path on the backend to export. For the backendtype of <b>xen_9pfsd</b> the path defaults to &quot;/var/log/xen/guests/&lt;guest-name&gt;&quot;.</dd> 
<dt><b>backend=domain-id</b></dt> 
<dd>Specify the backend domain name or id, defaults to dom0.</dd> 
<dt><b>max-files=NUMBER</b></dt> 
<dd>Specify the maximum number of files below <b>path</b>. A value of 0 (which is the default) doesn't limit the number of files. Only valid for <b>type=xen_9pfsd</b>.</dd> 
<dt><b>max-open-files=NUMBER</b></dt> 
<dd>Specify the maximum number of concurrently opened files below <b>path</b>. Multiple opens of the same file are counted individually. Only valid for <b>type=xen_9pfsd</b>, which has a default of <b>max-open-files=5</b>.</dd> 
<dt><b>max-space=NUMBER</b></dt> 
<dd>Specify the maximum used disk space in MiB below <b>path</b>. A value of 0 (which is the default) doesn't limit the usable disk space. Only valid for <b>type=xen_9pfsd</b>.</dd> 
<dt><b>auto-delete=BOOLEAN</b></dt> 
<dd>When set the backend will delete the oldest file which is currently not opened by the guest in case the disk space limit set via <b>max-space</b> or the file limit set via <b>max-files</b> is being reached. Only valid for <b>type=xen_9pfsd</b>.</dd>
</dl> 
<dl> 
<dt><b>pvcalls=[ &quot;backend=domain-id&quot;, ... ]</b></dt> 
<dd>Creates a Xen pvcalls connection to handle pvcalls requests from frontend to backend. It can be used as an alternative networking model. For more information about the protocol, see https://xenbits.xenproject.org/docs/unstable/misc/pvcalls.html.</dd> 
<dt><b>vfb=[ &quot;VFB_SPEC_STRING&quot;, &quot;VFB_SPEC_STRING&quot;, ...]</b></dt> 
<dd>Specifies the paravirtual framebuffer devices which should be supplied to the domain. <p>This option does not control the emulated graphics card presented to an HVM guest. See <b>Emulated VGA Graphics Device</b> below for how to configure the emulated device. If <b>Emulated VGA Graphics Device</b> options are used in a PV guest configuration, <b>xl</b> will pick up <b>vnc</b>, <b>vnclisten</b>, <b>vncpasswd</b>, <b>vncdisplay</b>, <b>vncunused</b>, <b>sdl</b>, <b>opengl</b> and <b>keymap</b> to construct the paravirtual framebuffer device for the guest.</p> <p>Each <b>VFB_SPEC_STRING</b> is a comma-separated list of &quot;KEY=VALUE&quot; settings, from the following list:</p> </dd>
</dl> <dl> 
<dt><b>vnc=BOOLEAN</b></dt> 
<dd>Allow access to the display via the VNC protocol. This enables the other VNC-related settings. Default is 1 (enabled).</dd> 
<dt><b>vnclisten=ADDRESS[:DISPLAYNUM]</b></dt> 
<dd>Specifies the IP address, and optionally the VNC display number, to use. <p>Note: if you specify the display number here, you should not use the <b>vncdisplay</b> option.</p> </dd> 
<dt><b>vncdisplay=DISPLAYNUM</b></dt> 
<dd>Specifies the VNC display number to use. The actual TCP port number will be DISPLAYNUM+5900. <p>Note: you should not use this option if you set the DISPLAYNUM in the <b>vnclisten</b> option.</p> </dd> 
<dt><b>vncunused=BOOLEAN</b></dt> 
<dd>Requests that the VNC display setup searches for a free TCP port to use. The actual display used can be accessed with <b>xl vncviewer</b>.</dd> 
<dt><b>vncpasswd=PASSWORD</b></dt> 
<dd>Specifies the password for the VNC server. If the password is set to an empty string, authentication on the VNC server will be disabled, allowing any user to connect.</dd> 
<dt><b>sdl=BOOLEAN</b></dt> 
<dd>Specifies that the display should be presented via an X window (using Simple DirectMedia Layer). The default is 0 (not enabled).</dd> 
<dt><b>display=DISPLAY</b></dt> 
<dd>Specifies the X Window display that should be used when the <b>sdl</b> option is used.</dd> 
<dt><b>xauthority=XAUTHORITY</b></dt> 
<dd>Specifies the path to the X authority file that should be used to connect to the X server when the <b>sdl</b> option is used.</dd> 
<dt><b>opengl=BOOLEAN</b></dt> 
<dd>Enable OpenGL acceleration of the SDL display. Only effects machines using <b>device_model_version=&quot;qemu-xen-traditional&quot;</b> and only if the device-model was compiled with OpenGL support. The default is 0 (disabled).</dd> 
<dt><b>keymap=LANG</b></dt> 
<dd>Configure the keymap to use for the keyboard associated with this display. If the input method does not easily support raw keycodes (e.g. this is often the case when using VNC) then this allows us to correctly map the input keys into keycodes seen by the guest. The specific values which are accepted are defined by the version of the device-model which you are using. See <b>Keymaps</b> below or consult the <b><a href="/docs/linux/man/1-qemu/">qemu</a>(1)</b> manpage. The default is <b>en-us</b>.</dd>
</dl> 
<dl> 
<dt><b>channel=[ &quot;CHANNEL_SPEC_STRING&quot;, &quot;CHANNEL_SPEC_STRING&quot;, ...]</b></dt> 
<dd>Specifies the virtual channels to be provided to the guest. A channel is a low-bandwidth, bidirectional byte stream, which resembles a serial link. Typical uses for channels include transmitting VM configuration after boot and signalling to in-guest agents. Please see <b>xen-pv-channel</b>(7) for more details. <p>Each <b>CHANNEL_SPEC_STRING</b> is a comma-separated list of &quot;KEY=VALUE&quot; settings. Leading and trailing whitespace is ignored in both KEY and VALUE. Neither KEY nor VALUE may contain ',', '=' or '&quot;'. Defined values are:</p> </dd>
</dl> <dl> 
<dt><b>backend=domain-id</b></dt> 
<dd>Specifies the backend domain name or id. This parameter is optional. If this parameter is omitted then the toolstack domain will be assumed.</dd> 
<dt><b>name=NAME</b></dt> 
<dd>Specifies the name for this device. <b>This parameter is mandatory!</b> This should be a well-known name for a specific application (e.g. guest agent) and should be used by the frontend to connect the application to the right channel device. There is no formal registry of channel names, so application authors are encouraged to make their names unique by including the domain name and a version number in the string (e.g. org.mydomain.guestagent.1).</dd> 
<dt><b>connection=CONNECTION</b></dt> 
<dd>Specifies how the backend will be implemented. The following options are available:</dd>
</dl> <dl> 
<dt><b>SOCKET</b></dt> 
<dd>The backend will bind a Unix domain socket (at the path given by <b>path=PATH</b>), listen for and accept connections. The backend will proxy data between the channel and the connected socket.</dd> 
<dt><b>PTY</b></dt> 
<dd>The backend will create a pty and proxy data between the channel and the master device. The command <b>xl channel-list</b> can be used to discover the assigned slave device.</dd>
</dl>  
<dl> 
<dt><b>rdm=&quot;RDM_RESERVATION_STRING&quot;</b></dt> 
<dd><b>HVM/x86 only!</b> Specifies information about Reserved Device Memory (RDM), which is necessary to enable robust device passthrough. One example of RDM is reporting through the ACPI Reserved Memory Region Reporting (RMRR) structure on the x86 platform. <p><b>RDM_RESERVATION_STRING</b> is a comma separated list of &quot;KEY=VALUE&quot; settings, from the following list:</p> </dd>
</dl> <dl> 
<dt><b>strategy=STRING</b></dt> 
<dd>Currently there is only one valid type, and that is &quot;host&quot;.</dd>
</dl> <dl> 
<dt><b>host</b></dt> 
<dd>If set to &quot;host&quot; it means all reserved device memory on this platform should be checked to reserve regions in this VM's address space. This global RDM parameter allows the user to specify reserved regions explicitly, and using &quot;host&quot; includes all reserved regions reported on this platform, which is useful when doing hotplug. <p>By default this isn't set so we don't check all RDMs. Instead, we just check the RDM specific to a given device if we're assigning this kind of a device.</p> <p>Note: this option is not recommended unless you can make sure that no conflicts exist.</p> <p>For example, you're trying to set &quot;memory = 2800&quot; to allocate memory to one given VM but the platform owns two RDM regions like:</p> <p>Device A [sbdf_A]: RMRR region_A: base_addr ac6d3000 end_address ac6e6fff</p> <p>Device B [sbdf_B]: RMRR region_B: base_addr ad800000 end_address afffffff</p> <p>In this conflict case,</p> <p>#1. If <b>strategy</b> is set to &quot;host&quot;, for example:</p> <p>rdm = &quot;strategy=host,policy=strict&quot; or rdm = &quot;strategy=host,policy=relaxed&quot;</p> <p>it means all conflicts will be handled according to the policy introduced by <b>policy</b> as described below.</p> <p>#2. If <b>strategy</b> is not set at all, but</p> <p>pci = [ 'sbdf_A, rdm_policy=xxxxx' ]</p> <p>it means only one conflict of region_A will be handled according to the policy introduced by <b>rdm_policy=STRING</b> as described inside <b>pci</b> options.</p> </dd>
</dl> 
<dl> 
<dt><b>policy=STRING</b></dt> 
<dd>Specifies how to deal with conflicts when reserving already reserved device memory in the guest address space.</dd>
</dl> <dl> 
<dt><b>strict</b></dt> 
<dd>Specifies that in case of an unresolved conflict the VM can't be created, or the associated device can't be attached in the case of hotplug.</dd> 
<dt><b>relaxed</b></dt> 
<dd>Specifies that in case of an unresolved conflict the VM is allowed to be created but may cause the VM to crash if a pass-through device accesses RDM. For example, the Windows IGD GFX driver always accesses RDM regions so it leads to a VM crash. <p>Note: this may be overridden by the <b>rdm_policy</b> option in the <b>pci</b> device configuration.</p> </dd>
</dl>  
<dl> 
<dt><b>usbctrl=[ &quot;USBCTRL_SPEC_STRING&quot;, &quot;USBCTRL_SPEC_STRING&quot;, ...]</b></dt> 
<dd>Specifies the USB controllers created for this guest. <p>Each <b>USBCTRL_SPEC_STRING</b> is a comma-separated list of &quot;KEY=VALUE&quot; settings, from the following list:</p> </dd>
</dl> <dl> 
<dt><b>type=TYPE</b></dt> 
<dd>Specifies the usb controller type.</dd>
</dl> <dl> 
<dt><b>pv</b></dt> 
<dd>Specifies a kernel based PVUSB backend.</dd> 
<dt><b>qusb</b></dt> 
<dd>Specifies a QEMU based PVUSB backend.</dd> 
<dt><b>devicemodel</b></dt> 
<dd>Specifies a USB controller emulated by QEMU. It will show up as a PCI-device in the guest.</dd> 
<dt><b>auto</b></dt> 
<dd>Determines whether a kernel based backend is installed. If this is the case, <b>pv</b> is used, otherwise <b>qusb</b> will be used. For HVM domains <b>devicemodel</b> will be selected. <p>This option is the default.</p> </dd>
</dl> 
<dl> 
<dt><b>version=VERSION</b></dt> 
<dd>Specifies the usb controller version. Possible values include 1 (USB1.1), 2 (USB2.0) and 3 (USB3.0). Default is 2 (USB2.0). Value 3 (USB3.0) is available for the <b>devicemodel</b> type only.</dd> 
<dt><b>ports=PORTS</b></dt> 
<dd>Specifies the total number of ports of the usb controller. The maximum number is 31. The default is 8. With the type <b>devicemodel</b> the number of ports is more limited: a USB1.1 controller always has 2 ports, a USB2.0 controller always has 6 ports and a USB3.0 controller can have up to 15 ports. <p>USB controller ids start from 0. In line with the USB specification, however, ports on a controller start from 1.</p> <p><b>EXAMPLE</b></p> </dd>
</dl> 
<p>usbctrl=[&quot;version=1,ports=4&quot;, &quot;version=2,ports=8&quot;]</p><p>The first controller is USB1.1 and has:</p>
<p>controller id = 0, and ports 1,2,3,4.</p>
<p>The second controller is USB2.0 and has:</p>
<p>controller id = 1, and ports 1,2,3,4,5,6,7,8.</p>  
<dl> 
<dt><b>usbdev=[ &quot;USBDEV_SPEC_STRING&quot;, &quot;USBDEV_SPEC_STRING&quot;, ...]</b></dt> 
<dd>Specifies the USB devices to be attached to the guest at boot. <p>Each <b>USBDEV_SPEC_STRING</b> is a comma-separated list of &quot;KEY=VALUE&quot; settings, from the following list:</p> </dd>
</dl> <dl> 
<dt><b>type=hostdev</b></dt> 
<dd>Specifies USB device type. Currently only &quot;hostdev&quot; is supported.</dd> 
<dt><b>hostbus=busnum</b></dt> 
<dd>Specifies busnum of the USB device from the host perspective.</dd> 
<dt><b>hostaddr=devnum</b></dt> 
<dd>Specifies devnum of the USB device from the host perspective.</dd> 
<dt><b>controller=CONTROLLER</b></dt> 
<dd>Specifies the USB controller id, to which controller the USB device is attached. <p>If no controller is specified, an available controller:port combination will be used. If there are no available controller:port combinations, a new controller will be created.</p> </dd> 
<dt><b>port=PORT</b></dt> 
<dd>Specifies the USB port to which the USB device is attached. The <b>port</b> option is valid only when the <b>controller</b> option is specified.</dd>
</dl> 
<dl> 
<dt><b>pci=[ &quot;PCI_SPEC_STRING&quot;, &quot;PCI_SPEC_STRING&quot;, ...]</b></dt> 
<dd>Specifies the host PCI devices to passthrough to this guest. See <b>xl-pci-configuration</b>(5) for more details.</dd> 
<dt><b>pci_permissive=BOOLEAN</b></dt> 
<dd>Changes the default value of <b>permissive</b> for all PCI devices passed through to this VM. See <b>permissive</b> above.</dd> 
<dt><b>pci_msitranslate=BOOLEAN</b></dt> 
<dd>Changes the default value of <b>msitranslate</b> for all PCI devices passed through to this VM. See <b>msitranslate</b> above.</dd> 
<dt><b>pci_seize=BOOLEAN</b></dt> 
<dd>Changes the default value of <b>seize</b> for all PCI devices passed through to this VM. See <b>seize</b> above.</dd> 
<dt><b>pci_power_mgmt=BOOLEAN</b></dt> 
<dd><b>(HVM only)</b> Changes the default value of <b>power_mgmt</b> for all PCI devices passed through to this VM. See <b>power_mgmt</b> above.</dd> 
<dt><b>gfx_passthru=BOOLEAN|&quot;STRING&quot;</b></dt> 
<dd>Enable graphics device PCI passthrough. This option makes an assigned PCI graphics card become the primary graphics card in the VM. The QEMU emulated graphics adapter is disabled and the VNC console for the VM will not have any graphics output. All graphics output, including boot time QEMU BIOS messages from the VM, will go to the physical outputs of the passed through physical graphics card. <p>The graphics card PCI device to pass through is chosen with the <b>pci</b> option, in exactly the same way a normal Xen PCI device passthrough/assignment is done. Note that <b>gfx_passthru</b> does not do any kind of sharing of the GPU, so you can assign the GPU to only one single VM at a time.</p> <p><b>gfx_passthru</b> also enables various legacy VGA memory ranges, BARs, MMIOs, and ioports to be passed through to the VM, since those are required for correct operation of things like VGA BIOS, text mode, VBE, etc.</p> <p>Enabling the <b>gfx_passthru</b> option also copies the physical graphics card video BIOS to the guest memory, and executes the VBIOS in the guest to initialize the graphics card.</p> <p>Most graphics adapters require vendor specific tweaks for properly working graphics passthrough. See the XenVGAPassthroughTestedAdapters &lt;https://wiki.xenproject.org/wiki/XenVGAPassthroughTestedAdapters&gt; wiki page for graphics cards currently supported by <b>gfx_passthru</b>.</p> <p><b>gfx_passthru</b> is currently supported both with the qemu-xen-traditional device-model and upstream qemu-xen device-model.</p> <p>When given as a boolean the <b>gfx_passthru</b> option either disables graphics card passthrough or enables autodetection.</p> <p>When given as a string the <b>gfx_passthru</b> option describes the type of device to enable. Note that this behavior is only supported with the upstream qemu-xen device-model. With qemu-xen-traditional IGD (Intel Graphics Device) is always assumed and options other than autodetect or explicit IGD will result in an error.</p> <p>Currently, valid values for the option are:</p> </dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>Disables graphics device PCI passthrough.</dd> 
<dt><b>1</b>, <b>&quot;default&quot;</b></dt> 
<dd>Enables graphics device PCI passthrough and autodetects the type of device which is being used.</dd> 
<dt><b>&quot;igd&quot;</b></dt> 
<dd>Enables graphics device PCI passthrough but forcing the type of device to Intel Graphics Device.</dd>
</dl> <p>Note that some graphics cards (AMD/ATI cards, for example) do not necessarily require the <b>gfx_passthru</b> option, so you can use the normal Xen PCI passthrough to assign the graphics card as a secondary graphics card to the VM. The QEMU-emulated graphics card remains the primary graphics card, and VNC output is available from the QEMU-emulated primary adapter.</p>
<p>More information about the Xen <b>gfx_passthru</b> feature is available on the XenVGAPassthrough &lt;https://wiki.xenproject.org/wiki/XenVGAPassthrough&gt; wiki page.</p> <dl> 
<dt><b>rdm_mem_boundary=MBYTES</b></dt> 
<dd>Number of megabytes to set for a boundary when checking for RDM conflicts. <p>When RDM conflicts with RAM, RDM is probably scattered over the whole RAM space. Having multiple RDM entries would worsen this and lead to a complicated memory layout. Here we're trying to figure out a simple solution to avoid breaking the existing layout. When a conflict occurs,</p>  <pre>    #1. Above a predefined boundary
        - move lowmem_end below the reserved region to solve the conflict;
    #2. Below a predefined boundary
        - Check if the policy is strict or relaxed.
        A &quot;strict&quot; policy leads to a fail in libxl.
        Note that when both policies are specified on a given region,
        &quot;strict&quot; is always preferred.
        The &quot;relaxed&quot; policy issues a warning message and also masks this
        entry INVALID to indicate we shouldn't expose this entry to
        hvmloader.
    </pre> <p>The default value is 2048.</p> </dd> 
<dt><b>dtdev=[ &quot;DTDEV_PATH&quot;, &quot;DTDEV_PATH&quot;, ...]</b></dt> 
<dd>Specifies the host device tree nodes to passt hrough to this guest. Each DTDEV_PATH is an absolute path in the device tree.</dd> 
<dt><b>ioports=[ &quot;IOPORT_RANGE&quot;, &quot;IOPORT_RANGE&quot;, ...]</b></dt> 
<dd>Allow the guest to access specific legacy I/O ports. Each <b>IOPORT_RANGE</b> is given in hexadecimal format and may either be a range, e.g. &quot;2f8-2ff&quot; (inclusive), or a single I/O port, e.g. &quot;2f8&quot;. <p>It is recommended to only use this option for trusted VMs under administrator's control.</p> </dd> 
<dt><b>iomem=[ &quot;IOMEM_START,NUM_PAGES[@GFN]&quot;, &quot;IOMEM_START,NUM_PAGES[@GFN]&quot;, ...]</b></dt> 
<dd>Allow auto-translated domains to access specific hardware I/O memory pages. <p><b>IOMEM_START</b> is a physical page number. <b>NUM_PAGES</b> is the number of pages, beginning with <b>START_PAGE</b>, to allow access to. <b>GFN</b> specifies the guest frame number where the mapping will start in the guest's address space. If <b>GFN</b> is not specified, the mapping will be performed using <b>IOMEM_START</b> as a start in the guest's address space, therefore performing a 1:1 mapping by default. All of these values must be given in hexadecimal format.</p> <p>Note that the IOMMU won't be updated with the mappings specified with this option. This option therefore should not be used to pass through any IOMMU-protected devices.</p> <p>It is recommended to only use this option for trusted VMs under administrator's control.</p> </dd> 
<dt><b>irqs=[ NUMBER, NUMBER, ...]</b></dt> 
<dd>Allow a guest to access specific physical IRQs. <p>It is recommended to only use this option for trusted VMs under administrator's control.</p> <p>If vuart console is enabled then irq 32 is reserved for it. See &quot;vuart=&quot;uart&quot;&quot; to know how to enable vuart console.</p> </dd> 
<dt><b>max_event_channels=N</b></dt> 
<dd>Limit the guest to using at most N event channels (PV interrupts). Guests use hypervisor resources for each event channel they use. <p>The default of 1023 should be sufficient for typical guests. The maximum value depends on what the guest supports. Guests supporting the FIFO-based event channel ABI support up to 131,071 event channels. Other guests are limited to 4095 (64-bit x86 and ARM) or 1023 (32-bit x86).</p> </dd> 
<dt><b>vdispl=[ &quot;VDISPL_SPEC_STRING&quot;, &quot;VDISPL_SPEC_STRING&quot;, ...]</b></dt> 
<dd>Specifies the virtual display devices to be provided to the guest. <p>Each <b>VDISPL_SPEC_STRING</b> is a comma-separated list of &quot;KEY=VALUE&quot; settings, from the following list:</p> </dd>
</dl> <dl> 
<dt>&quot;backend=DOMAIN&quot;</dt> 
<dd>Specifies the backend domain name or id. If not specified Domain-0 is used.</dd> 
<dt>&quot;be-alloc=BOOLEAN&quot;</dt> 
<dd>Indicates if backend can be a buffer provider/allocator for this domain. See display protocol for details.</dd> 
<dt>&quot;connectors=CONNECTORS&quot;</dt> 
<dd>Specifies virtual connectors for the device in following format &lt;id&gt;:&lt;W&gt;x&lt;H&gt;;&lt;id&gt;:&lt;W&gt;x&lt;H&gt;... where:</dd>
</dl> <dl> 
<dt>&quot;id&quot;</dt> 
<dd>String connector unique id. Space, comma symbols are not allowed.</dd> 
<dt>&quot;W&quot;</dt> 
<dd>Connector width in pixels.</dd> 
<dt>&quot;H&quot;</dt> 
<dd>Connector height in pixels.</dd>
</dl> <p><b>EXAMPLE</b></p>

<p>connectors=id0:1920x1080;id1:800x600;id2:640x480</p>  
<dl> 
<dt><b>dm_restrict=BOOLEAN</b></dt> 
<dd>Restrict the device model after startup, to limit the consequencese of security vulnerabilities in qemu. <p>See docs/features/qemu-depriv.pandoc for more information on Linux and QEMU version requirements, device model user setup, and current limitations.</p> <p>This feature is a <b>technology preview</b>. See SUPPORT.md for a security support statement.</p> </dd> 
<dt><b>device_model_user=USERNAME</b></dt> 
<dd>When running dm_restrict, run the device model as this user. <p>NOTE: Each domain MUST have a SEPARATE username.</p> <p>See docs/features/qemu-depriv.pandoc for more information.</p> </dd> 
<dt><b>vsnd=[ VCARD_SPEC, VCARD_SPEC, ... ]</b></dt> 
<dd>Specifies the virtual sound cards to be provided to the guest. Each <b>VCARD_SPEC</b> is a list, which has a form of &quot;[VSND_ITEM_SPEC, VSND_ITEM_SPEC, ... ]&quot; (without the quotes). The virtual sound card has hierarchical structure. Every card has a set of PCM devices and streams, each could be individually configured. <p><b>VSND_ITEM_SPEC</b> describes individual item parameters. <b>VSND_ITEM_SPEC</b> is a string of comma separated item parameters headed by item identifier. Each item parameter is &quot;KEY=VALUE&quot; pair:</p> </dd>
</dl> 
<p>&quot;identifier, param = value, ...&quot;.</p> <p>Identifier shall be one of following values: &quot;CARD&quot;, &quot;PCM&quot;, &quot;STREAM&quot;. The child item treated as belonging to the previously defined parent item.</p>
<p>All parameters are optional.</p>
<p>There are group of parameters which are common for all items. This group can be defined at higher level of the hierarchy and be fully or partially re-used by the underlying layers. These parameters are:</p>

<p>* number of channels (min/max)</p><p>* supported sample rates</p>
<p>* supported sample formats</p> <p>E.g. one can define these values for the whole card, device or stream. Every underlying layer in turn can re-define some or all of them to better fit its needs. For example, card may define number of channels to be in [1; 8] range, and some particular stream may be limited to [1; 2] only. The rule is that the underlying layer must be a subset of the upper layer range.</p>
<p><i>COMMON parameters:</i></p> <dl> 
<dt><b>sample-rates=RATES</b></dt> 
<dd>List of integer values separated by semicolon: sample-rates=8000;22050;44100</dd> 
<dt><b>sample-formats=FORMATS</b></dt> 
<dd>List of string values separated by semicolon: sample-formats=s16_le;s8;u32_be <p>Supported formats: s8, u8, s16_le, s16_be, u16_le, u16_be, s24_le, s24_be, u24_le, u24_be, s32_le, s32_be, u32_le, u32_be, float_le, float_be, float64_le, float64_be, iec958_subframe_le, iec958_subframe_be, mu_law, a_law, ima_adpcm, mpeg, gsm</p> </dd> 
<dt><b>channels-min=NUMBER</b></dt> 
<dd>The minimum amount of channels.</dd> 
<dt><b>channels-max=NUMBER</b></dt> 
<dd>The maximum amount of channels.</dd> 
<dt><b>buffer-size=NUMBER</b></dt> 
<dd>The maximum size in octets of the buffer to allocate per stream.</dd>
</dl>  <p><i>CARD specification:</i></p> <dl> 
<dt><b>backend=domain-id</b></dt> 
<dd>Specify the backend domain name or id, defaults to dom0.</dd> 
<dt><b>short-name=STRING</b></dt> 
<dd>Short name of the virtual sound card.</dd> 
<dt><b>long-name=STRING</b></dt> 
<dd>Long name of the virtual sound card.</dd>
</dl>  <p><i>PCM specification:</i></p> <dl> 
<dt><b>name=STRING</b></dt> 
<dd>Name of the PCM sound device within the virtual sound card.</dd>
</dl>  <p><i>STREAM specification:</i></p> <dl> 
<dt><b>unique-id=STRING</b></dt> 
<dd>Unique stream identifier.</dd> 
<dt><b>type=TYPE</b></dt> 
<dd>Stream type: &quot;p&quot; - playback stream, &quot;c&quot; - capture stream.</dd>
</dl>  <p><i>EXAMPLE:</i></p>

<pre>    vsnd = [
        ['CARD, short-name=Main, sample-formats=s16_le;s8;u32_be',
            'PCM, name=Main',
                'STREAM, id=0, type=p',
                'STREAM, id=1, type=c, channels-max=2'
        ],
        ['CARD, short-name=Second',
            'PCM, name=Second, buffer-size=1024',
                'STREAM, id=2, type=p',
                'STREAM, id=3, type=c'
        ]
    ]
</pre> <dl> 
<dt><b>vkb=[ &quot;VKB_SPEC_STRING&quot;, &quot;VKB_SPEC_STRING&quot;, ...]</b></dt> 
<dd>Specifies the virtual keyboard device to be provided to the guest. <p>Each <b>VKB_SPEC_STRING</b> is a comma-separated list of &quot;KEY=VALUE&quot; settings from the following list:</p> </dd>
</dl> <dl> 
<dt><b>unique-id=STRING</b></dt> 
<dd>Specifies the unique input device id.</dd> 
<dt><b>backend=domain-id</b></dt> 
<dd>Specifies the backend domain name or id.</dd> 
<dt><b>backend-type=type</b></dt> 
<dd>Specifies the backend type: qemu - for QEMU backend or linux - for Linux PV domain.</dd> 
<dt><b>feature-disable-keyboard=BOOLEAN</b></dt> 
<dd>Indicates if keyboard device is disabled.</dd> 
<dt><b>feature-disable-pointer=BOOLEAN</b></dt> 
<dd>Indicates if pointer device is disabled.</dd> 
<dt><b>feature-abs-pointer=BOOLEAN</b></dt> 
<dd>Indicates if pointer device can return absolute coordinates.</dd> 
<dt><b>feature-raw-pointer=BOOLEAN</b></dt> 
<dd>Indicates if pointer device can return raw (unscaled) absolute coordinates.</dd> 
<dt><b>feature-multi-touch=BOOLEAN</b></dt> 
<dd>Indicates if input device supports multi touch.</dd> 
<dt><b>multi-touch-width=MULTI_TOUCH_WIDTH</b></dt> 
<dd>Set maximum width for multi touch device.</dd> 
<dt><b>multi-touch-height=MULTI_TOUCH_HEIGHT</b></dt> 
<dd>Set maximum height for multi touch device.</dd> 
<dt><b>multi-touch-num-contacts=MULTI_TOUCH_NUM_CONTACTS</b></dt> 
<dd>Set maximum contacts number for multi touch device.</dd> 
<dt><b>width=WIDTH</b></dt> 
<dd>Set maximum width for pointer device.</dd> 
<dt><b>height=HEIGHT</b></dt> 
<dd>Set maximum height for pointer device.</dd>
</dl> 
<dl> 
<dt><b>virtio=[ &quot;VIRTIO_DEVICE_STRING&quot;, &quot;VIRTIO_DEVICE_STRING&quot;, ...]</b></dt> 
<dd>Specifies the Virtio devices to be provided to the guest. <p>Each <b>VIRTIO_DEVICE_STRING</b> is a comma-separated list of &quot;KEY=VALUE&quot; settings from the following list. As a special case, a single comma is allowed in the VALUE of the &quot;type&quot; KEY, where the VALUE is set with &quot;virtio,device&lt;N&gt;&quot;.</p> </dd>
</dl> <dl> 
<dt><b>backend=domain-id</b></dt> 
<dd>Specifies the backend domain name or id, defaults to dom0.</dd> 
<dt><b>type=STRING</b></dt> 
<dd>Specifies the compatible string for the specific Virtio device. The same will be written in the Device Tree compatible property of the Virtio device. For example, &quot;type=virtio,device22&quot; for the I2C device, whose device-tree binding is present here: <p>&lt;https://www.kernel.org/doc/Documentation/devicetree/bindings/i2c/i2c-virtio.yaml&gt;</p> <p>For other generic virtio devices, where we don't need to set special or compatible properties in the Device Tree, the type field must be set to &quot;virtio,device&quot; or &quot;virtio,device&lt;N&gt;&quot;, where &quot;N&quot; is the virtio device id in hexadecimal format, without the &quot;0x&quot; prefix and all in lower case, like &quot;virtio,device1a&quot; for the file system device.</p> </dd> 
<dt><b>transport=STRING</b></dt> 
<dd>Specifies the transport mechanism for the Virtio device, only &quot;mmio&quot; is supported for now.</dd> 
<dt><b>grant_usage=BOOLEAN</b></dt> 
<dd>If this option is <b>true</b>, the Xen grants are always enabled. If this option is <b>false</b>, the Xen grants are always disabled. <p>If this option is missing, then the default grant setting will be used, i.e. enable grants if backend-domid != 0.</p> </dd>
</dl> 
<dl> 
<dt><b>tee=&quot;STRING&quot;</b></dt> 
<dd><b>Arm only.</b> Set TEE type for the guest. TEE is a Trusted Execution Environment -- separate secure OS found on some platforms. <b>STRING</b> can be one of the:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>&quot;Don't allow the guest to use TEE if present on the platform. This is the default value.</dd> 
<dt><b>optee</b></dt> 
<dd>Allow a guest to access the host OP-TEE OS. Xen will mediate the access to OP-TEE and the resource isolation will be provided directly by OP-TEE. OP-TEE itself may limit the number of guests that can concurrently use it. This requires a virtualization-aware OP-TEE for this to work. <p>You can refer to OP-TEE documentation &lt;https://optee.readthedocs.io/en/latest/architecture/virtualization.html&gt; for more information about how to enable and configure virtualization support in OP-TEE.</p> <p>This feature is a <b>technology preview</b>.</p> </dd> 
<dt><b>ffa</b></dt> 
<dd><b>Arm only.</b> Allow a guest to communicate via FF-A with Secure Partitions (SP), default false. <p>Currently only a small subset of the FF-A specification is supported. Just enough to communicate with OP-TEE. In general only direct messaging and sharing memory with one SP. More advanced use cases where memory might be shared or donated to multiple SPs are not supported.</p> <p>See &lt;https://developer.arm.com/documentation/den0077/latest&gt; for more information about FF-A.</p> <p>This feature is a <b>technology preview</b>.</p> </dd>
</dl>  <h3>Paravirtualised (PV) Guest Specific Options</h3>
<p>The following options apply only to Paravirtual (PV) guests.</p>
<dl> 
<dt><b>bootloader=&quot;PROGRAM&quot;</b></dt> 
<dd>Run &quot;PROGRAM&quot; to find the kernel image and ramdisk to use. Normally &quot;PROGRAM&quot; would be &quot;pygrub&quot;, which is an emulation of grub/grub2/syslinux. Either <b>kernel</b> or <b>bootloader</b> must be specified for PV guests.</dd> 
<dt><b>bootloader_args=[ &quot;ARG&quot;, &quot;ARG&quot;, ...]</b></dt> 
<dd>Append <b>ARG</b>s to the arguments to the <b>bootloader</b> program. Alternatively if the argument is a simple string then it will be split into words at whitespace <b>(this second option is deprecated)</b>.</dd> 
<dt><b>bootloader_restrict=BOOLEAN</b></dt> 
<dd>Attempt to restrict the bootloader after startup, to limit the consequences of security vulnerabilities due to parsing guest owned image files. <p>See docs/features/qemu-deprivilege.pandoc for more information on how to setup the unprivileged users.</p> <p>Note that running the bootloader in restricted mode also implies using non-interactive mode, and the disk image must be readable by the restricted user.</p> </dd> 
<dt><b>bootloader_user=USERNAME</b></dt> 
<dd>When using bootloader_restrict, run the bootloader as this user. If not set the default QEMU restrict users will be used. <p>NOTE: Each domain MUST have a SEPARATE username.</p> <p>See docs/features/qemu-deprivilege.pandoc for more information.</p> </dd> 
<dt><b>e820_host=BOOLEAN</b></dt> 
<dd>Selects whether to expose the host e820 (memory map) to the guest via the virtual e820. When this option is false (0) the guest pseudo-physical address space consists of a single contiguous RAM region. When this option is specified the virtual e820 instead reflects the host e820 and contains the same PCI holes. The total amount of RAM represented by the memory map is always the same, this option configures only how it is laid out. <p>Exposing the host e820 to the guest gives the guest kernel the opportunity to set aside the required part of its pseudo-physical address space in order to provide address space to map passedthrough PCI devices. It is guest Operating System dependent whether this option is required, specifically it is required when using a mainline Linux (&quot;pvops&quot;) kernel. This option defaults to true (1) if any PCI passthrough devices are configured and false (0) otherwise. If you do not configure any passthrough devices at domain creation time but expect to hotplug devices later then you should set this option. Conversely if your particular guest kernel does not require this behaviour then it is safe to allow this to be enabled but you may wish to disable it anyway.</p> </dd>
</dl> <h3>Fully-virtualised (HVM) Guest Specific Options</h3>
<p>The following options apply only to Fully-virtualised (HVM) guests.</p>
<p><i>Boot Device</i></p>
<dl> 
<dt><b>boot=&quot;STRING&quot;</b></dt> 
<dd>Specifies the emulated virtual device to boot from. <p>Possible values are:</p> </dd>
</dl> <dl> 
<dt><b>c</b></dt> 
<dd>Hard disk.</dd> 
<dt><b>d</b></dt> 
<dd>CD-ROM.</dd> 
<dt><b>n</b></dt> 
<dd>Network / PXE.</dd>
</dl> <p><b>Note:</b> multiple options can be given and will be attempted in the order they are given, e.g. to boot from CD-ROM but fall back to the hard disk you can specify it as <b>dc</b>.</p>
<p>The default is <b>cd</b>, meaning try booting from the hard disk first, but fall back to the CD-ROM.</p> <p><i>Emulated disk controller type</i></p>
<dl> 
<dt><b>hdtype=STRING</b></dt> 
<dd>Specifies the hard disk type. <p>Possible values are:</p> </dd>
</dl> <dl> 
<dt><b>ide</b></dt> 
<dd>If thise mode is specified <b>xl</b> adds an emulated IDE controller, which is suitable even for older operation systems.</dd> 
<dt><b>ahci</b></dt> 
<dd>If this mode is specified, <b>xl</b> adds an ich9 disk controller in AHCI mode and uses it with upstream QEMU to emulate disks instead of IDE. It decreases boot time but may not be supported by default in older operating systems, e.g. Windows XP.</dd>
</dl> <p>The default is <b>ide</b>.</p> <p><i>Paging</i></p>
<p>The following options control the mechanisms used to virtualise guest memory. The defaults are selected to give the best results for the common cases so you should normally leave these options unspecified.</p>
<dl> 
<dt><b>hap=BOOLEAN</b></dt> 
<dd>Turns &quot;hardware assisted paging&quot; (the use of the hardware nested page table feature) on or off. This feature is called EPT (Extended Page Tables) by Intel and NPT (Nested Page Tables) or RVI (Rapid Virtualisation Indexing) by AMD. If turned off, Xen will run the guest in &quot;shadow page table&quot; mode where the guest's page table updates and/or TLB flushes etc. will be emulated. Use of HAP is the default when available.</dd> 
<dt><b>oos=BOOLEAN</b></dt> 
<dd>Turns &quot;out of sync pagetables&quot; on or off. When running in shadow page table mode, the guest's page table updates may be deferred as specified in the Intel/AMD architecture manuals. However, this may expose unexpected bugs in the guest, or find bugs in Xen, so it is possible to disable this feature. Use of out of sync page tables, when Xen thinks it appropriate, is the default.</dd> 
<dt><b>shadow_memory=MBYTES</b></dt> 
<dd>Number of megabytes to set aside for shadowing guest pagetable pages (effectively acting as a cache of translated pages) or to use for HAP state. By default this is 1MB per guest vCPU plus 8KB per MB of guest RAM. You should not normally need to adjust this value. However, if you are not using hardware assisted paging (i.e. you are using shadow mode) and your guest workload consists of a very large number of similar processes then increasing this value may improve performance.</dd>
</dl>
<p><i>Processor and Platform Features</i></p>
<p>The following options allow various processor and platform level features to be hidden or exposed from the guest's point of view. This can be useful when running older guest Operating Systems which may misbehave when faced with more modern features. In general, you should accept the defaults for these options wherever possible.</p>
<dl> 
<dt><b>bios=&quot;STRING&quot;</b></dt> 
<dd>Select the virtual firmware that is exposed to the guest. By default, a guess is made based on the device model, but sometimes it may be useful to request a different one, like UEFI.</dd>
</dl> <dl> 
<dt><b>rombios</b></dt> 
<dd>Loads ROMBIOS, a 16-bit x86 compatible BIOS. This is used by default when <b>device_model_version=qemu-xen-traditional</b>. This is the only BIOS option supported when <b>device_model_version=qemu-xen-traditional</b>. This is the BIOS used by all previous Xen versions.</dd> 
<dt><b>seabios</b></dt> 
<dd>Loads SeaBIOS, a 16-bit x86 compatible BIOS. This is used by default with device_model_version=qemu-xen.</dd> 
<dt><b>ovmf</b></dt> 
<dd>Loads OVMF, a standard UEFI firmware by Tianocore project. Requires device_model_version=qemu-xen.</dd>
</dl> 
<dl> 
<dt><b>bios_path_override=&quot;PATH&quot;</b></dt> 
<dd>Override the path to the blob to be used as BIOS. The blob provided here MUST be consistent with the <b>bios=</b> which you have specified. You should not normally need to specify this option. <p>This option does not have any effect if using <b>bios=&quot;rombios&quot;</b> or <b>device_model_version=&quot;qemu-xen-traditional&quot;</b>.</p> </dd> 
<dt><b>pae=BOOLEAN</b></dt> 
<dd>Hide or expose the IA32 Physical Address Extensions. These extensions make it possible for a 32 bit guest Operating System to access more than 4GB of RAM. Enabling PAE also enabled other features such as NX. PAE is required if you wish to run a 64-bit guest Operating System. In general, you should leave this enabled and allow the guest Operating System to choose whether or not to use PAE. (X86 only)</dd> 
<dt><b>acpi=BOOLEAN</b></dt> 
<dd>Expose ACPI (Advanced Configuration and Power Interface) tables from the virtual firmware to the guest Operating System. ACPI is required by most modern guest Operating Systems. This option is enabled by default and usually you should omit it. However, it may be necessary to disable ACPI for compatibility with some guest Operating Systems. This option is true for x86 while it's false for ARM by default.</dd> 
<dt><b>acpi_s3=BOOLEAN</b></dt> 
<dd>Include the S3 (suspend-to-ram) power state in the virtual firmware ACPI table. True (1) by default.</dd> 
<dt><b>acpi_s4=BOOLEAN</b></dt> 
<dd>Include S4 (suspend-to-disk) power state in the virtual firmware ACPI table. True (1) by default.</dd> 
<dt><b>acpi_laptop_slate=BOOLEAN</b></dt> 
<dd>Include the Windows laptop/slate mode switch device in the virtual firmware ACPI table. False (0) by default.</dd> 
<dt><b>apic=BOOLEAN</b></dt> 
<dd><b>(x86 only)</b> Include information regarding APIC (Advanced Programmable Interrupt Controller) in the firmware/BIOS tables on a single processor guest. This causes the MP (multiprocessor) and PIR (PCI Interrupt Routing) tables to be exported by the virtual firmware. This option has no effect on a guest with multiple virtual CPUs as they must always include these tables. This option is enabled by default and you should usually omit it but it may be necessary to disable these firmware tables when using certain older guest Operating Systems. These tables have been superseded by newer constructs within the ACPI tables.</dd> 
<dt><b>nx=BOOLEAN</b></dt> 
<dd><b>(x86 only)</b> Hides or exposes the No-eXecute capability. This allows a guest Operating System to map pages in such a way that they cannot be executed which can enhance security. This options requires that PAE also be enabled.</dd> 
<dt><b>hpet=BOOLEAN</b></dt> 
<dd><b>(x86 only)</b> Enables or disables HPET (High Precision Event Timer). This option is enabled by default and you should usually omit it. It may be necessary to disable the HPET in order to improve compatibility with guest Operating Systems.</dd> 
<dt><b>altp2m=&quot;MODE&quot;</b></dt> 
<dd><b>(x86 only)</b> Specifies the access mode to the alternate-p2m capability. Alternate-p2m allows a guest to manage multiple p2m guest physical &quot;memory views&quot; (as opposed to a single p2m). You may want this option if you want to access-control/isolate access to specific guest physical memory pages accessed by the guest, e.g. for domain memory introspection or for isolation/access-control of memory between components within a single guest domain. This option is disabled by default. <p>The valid values are as follows:</p> </dd>
</dl> <dl> 
<dt><b>disabled</b></dt> 
<dd>Altp2m is disabled for the domain (default).</dd> 
<dt><b>mixed</b></dt> 
<dd>The mixed mode allows access to the altp2m interface for both in-guest and external tools as well.</dd> 
<dt><b>external</b></dt> 
<dd>Enables access to the alternate-p2m capability by external privileged tools.</dd> 
<dt><b>limited</b></dt> 
<dd>Enables limited access to the alternate-p2m capability, ie. giving the guest access only to enable/disable the VMFUNC and #VE features.</dd>
</dl> 
<dl> 
<dt><b>altp2mhvm=BOOLEAN</b></dt> 
<dd>Enables or disables HVM guest access to alternate-p2m capability. Alternate-p2m allows a guest to manage multiple p2m guest physical &quot;memory views&quot; (as opposed to a single p2m). This option is disabled by default and is available only to HVM domains. You may want this option if you want to access-control/isolate access to specific guest physical memory pages accessed by the guest, e.g. for HVM domain memory introspection or for isolation/access-control of memory between components within a single guest HVM domain. <b>This option is deprecated, use the option</b> <b>&quot;altp2m&quot; instead.</b> <p><b>Note</b>: While the option &quot;altp2mhvm&quot; is deprecated, legacy applications for x86 systems will continue to work using it.</p> </dd> 
<dt><b>nestedhvm=BOOLEAN</b></dt> 
<dd>Enable or disables guest access to hardware virtualisation features, e.g. it allows a guest Operating System to also function as a hypervisor. You may want this option if you want to run another hypervisor (including another copy of Xen) within a Xen guest or to support a guest Operating System which uses hardware virtualisation extensions (e.g. Windows XP compatibility mode on more modern Windows OS). This option is disabled by default.</dd> 
<dt><b>cpuid=&quot;LIBXL_STRING&quot;</b> or <b>cpuid=[ &quot;XEND_STRING&quot;, &quot;XEND_STRING&quot; ]</b></dt> 
<dd>Configure the value returned when a guest executes the CPUID instruction. Two versions of config syntax are recognized: libxl and xend. <p>Both formats use a common notation for specifying a single feature bit. Possible values are: <br/> '1' -&gt; force the corresponding bit to 1 <br/> '0' -&gt; force to 0 <br/> 'x' -&gt; Get a safe value (pass through and mask with the default policy) <br/> 'k' -&gt; pass through the host bit value (at boot only - value preserved on migrate) <br/> 's' -&gt; legacy alias for 'k'</p> <p><b>Libxl format</b>:</p> </dd>
</dl> 
<p>The libxl format is a single string, starting with the word &quot;host&quot;, and followed by a comma separated list of key=value pairs. A few keys take a numerical value, all others take a single character which describes what to do with the feature bit. e.g.:</p>
<p>cpuid=&quot;host,tm=0,sse3=0&quot;</p> <p>List of keys taking a value:</p>

<p>apicidsize brandid clflush family localapicid maxleaf maxhvleaf model nc proccount procpkg stepping</p> <p>List of keys taking a character can be found in the public header file arch-x86/cpufeatureset.h &lt;https://xenbits.xen.org/docs/unstable/hypercall/x86_64/include,public,arch-x86,cpufeatureset.h.html&gt;</p>
<p>The feature names described in &quot;cpufeatureset.h&quot; should be specified in all lowercase letters, and with underscores converted to hyphens. For example in order to reference feature &quot;LAHF_LM&quot; the string &quot;lahf-lm&quot; should be used.</p>
<p>Note that &quot;clflush&quot; is described as an option that takes a value, and that takes precedence over the &quot;clflush&quot; flag in &quot;cpufeatureset.h&quot;. The feature flag must be referenced as &quot;clfsh&quot;.</p> <p><b>Xend format</b>:</p>

<p>Xend format consists of an array of one or more strings of the form &quot;leaf:reg=bitstring,...&quot;. e.g. (matching the libxl example above):</p>
<p>cpuid=[&quot;1:ecx=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx0,edx=xx0xxxxxxxxxxxxxxxxxxxxxxxxxxxxx&quot;, ...]</p> <p>&quot;leaf&quot; is an integer, either decimal or hex with a &quot;0x&quot; prefix. e.g. to specify something in the AMD feature leaves, use &quot;0x80000001:ecx=...&quot;.</p>
<p>Some leaves have subleaves which can be specified as &quot;leaf,subleaf&quot;. e.g. for the Intel structured feature leaf, use &quot;7,0:ebx=...&quot;</p>
<p>The bitstring represents all bits in the register, its length must be 32 chars. Each successive character represent a lesser-significant bit.</p> <p>Note: when specifying <b>cpuid</b> for hypervisor leaves (0x4000xxxx major group) only the lowest 8 bits of leaf's 0x4000xx00 EAX register are processed, the rest are ignored (these 8 bits signify maximum number of hypervisor leaves).</p>
<p>More info about the CPUID instruction can be found in the processor manuals, and on Wikipedia: &lt;https://en.wikipedia.org/wiki/CPUID&gt;</p> <dl> 
<dt><b>acpi_firmware=&quot;STRING&quot;</b></dt> 
<dd>Specifies a path to a file that contains extra ACPI firmware tables to pass into a guest. The file can contain several tables in their binary AML form concatenated together. Each table self describes its length so no additional information is needed. These tables will be added to the ACPI table set in the guest. Note that existing tables cannot be overridden by this feature. For example, this cannot be used to override tables like DSDT, FADT, etc.</dd> 
<dt><b>smbios_firmware=&quot;STRING&quot;</b></dt> 
<dd>Specifies a path to a file that contains extra SMBIOS firmware structures to pass into a guest. The file can contain a set of DMTF predefined structures which will override the internal defaults. Not all predefined structures can be overridden, only the following types: 0, 1, 2, 3, 11, 22, 39. The file can also contain any number of vendor defined SMBIOS structures (type 128 - 255). Since SMBIOS structures do not present their overall size, each entry in the file must be preceded by a 32b integer indicating the size of the following structure.</dd> 
<dt><b>smbios=[ &quot;SMBIOS_SPEC_STRING&quot;, &quot;SMBIOS_SPEC_STRING&quot;, ...]</b></dt> 
<dd>Specifies the SMBIOS values to be provided to the guest. These set or override specific entries in the tables provided to the guest. <p>Each <b>SMBIOS_SPEC_STRING</b> is a &quot;KEY=VALUE&quot; string from the following list:</p> </dd>
</dl> <dl> 
<dt><b>bios_vendor=STRING</b></dt> 
 
<dt><b>bios_version=STRING</b></dt> 
 
<dt><b>system_manufacturer=STRING</b></dt> 
 
<dt><b>system_product_name=STRING</b></dt> 
 
<dt><b>system_version=STRING</b></dt> 
 
<dt><b>system_serial_number=STRING</b></dt> 
 
<dt><b>baseboard_manufacturer=STRING</b></dt> 
 
<dt><b>baseboard_product_name=STRING</b></dt> 
 
<dt><b>baseboard_version=STRING</b></dt> 
 
<dt><b>baseboard_serial_number=STRING</b></dt> 
 
<dt><b>baseboard_asset_tag=STRING</b></dt> 
 
<dt><b>baseboard_location_in_chassis=STRING</b></dt> 
 
<dt><b>enclosure_manufacturer=STRING</b></dt> 
 
<dt><b>enclosure_serial_number=STRING</b></dt> 
 
<dt><b>enclosure_asset_tag=STRING</b></dt> 
 
<dt><b>battery_manufacturer=STRING</b></dt> 
 
<dt><b>battery_device_name=STRING</b></dt> 
 
<dt><b>oem=STRING</b></dt> 
<dd>oem= can be specified up to 99 times.</dd>
</dl> 
<dl> 
<dt><b>ms_vm_genid=&quot;OPTION&quot;</b></dt> 
<dd>Provide a VM generation ID to the guest. <p>The VM generation ID is a 128-bit random number that a guest may use to determine if the guest has been restored from an earlier snapshot or cloned.</p> <p>This is required for Microsoft Windows Server 2012 (and later) domain controllers.</p> <p>Valid options are:</p> </dd>
</dl> <dl> 
<dt><b>generate</b></dt> 
<dd>Generate a random VM generation ID every time the domain is created or restored.</dd> 
<dt><b>none</b></dt> 
<dd>Do not provide a VM generation ID.</dd>
</dl> <p>See also &quot;Virtual Machine Generation ID&quot; by Microsoft: &lt;https://docs.microsoft.com/en-us/windows/win32/hyperv_v2/virtual-machine-generation-identifier&gt;</p> <p><i>Guest Virtual Time Controls</i></p>
<dl> 
<dt><b>tsc_mode=&quot;MODE&quot;</b></dt> 
<dd><b>(x86 only)</b> Specifies how the TSC (Time Stamp Counter) should be provided to the guest. <b>Specifying this option as a number is deprecated.</b> <p>Options are:</p> </dd>
</dl> <dl> 
<dt><b>default</b></dt> 
<dd>Guest rdtsc/p is executed natively when monotonicity can be guaranteed and emulated otherwise (with frequency scaled if necessary). <p>If a HVM container in <b>default</b> TSC mode is created on a host that provides constant host TSC, its guest TSC frequency will be the same as the host. If it is later migrated to another host that provide constant host TSC and supports Intel VMX TSC scaling/AMD SVM TSC ratio, its guest TSC frequency will be the same before and after migration, and guest rdtsc/p will be executed natively after migration as well</p> </dd> 
<dt><b>always_emulate</b></dt> 
<dd>Guest rdtsc/p is always emulated and the virtual TSC will appear to increment (kernel and user) at a fixed 1GHz rate, regardless of the pCPU HZ rate or power state. Although there is an overhead associated with emulation, this will NOT affect underlying CPU performance.</dd> 
<dt><b>native</b></dt> 
<dd>Guest rdtsc/p is always executed natively (no monotonicity/frequency guarantees). Guest rdtsc/p is emulated at native frequency if unsupported by h/w, else executed natively.</dd> 
<dt><b>native_paravirt</b></dt> 
<dd>This mode has been removed.</dd>
</dl> <p>Please see <b>xen-tscmode(7)</b> for more information on this option.</p> <dl> 
<dt><b>localtime=BOOLEAN</b></dt> 
<dd>Set the real time clock to local time or to UTC. False (0) by default, i.e. set to UTC.</dd> 
<dt><b>rtc_timeoffset=SECONDS</b></dt> 
<dd>Set the real time clock offset in seconds. No offset (0) by default.</dd> 
<dt><b>vpt_align=BOOLEAN</b></dt> 
<dd>Specifies that periodic Virtual Platform Timers should be aligned to reduce guest interrupts. Enabling this option can reduce power consumption, especially when a guest uses a high timer interrupt frequency (HZ) values. The default is true (1).</dd> 
<dt><b>timer_mode=&quot;MODE&quot;</b></dt> 
<dd>Specifies the mode for Virtual Timers. The valid values are as follows:</dd>
</dl> <dl> 
<dt><b>delay_for_missed_ticks</b></dt> 
<dd>Delay for missed ticks. Do not advance a vCPU's time beyond the correct delivery time for interrupts that have been missed due to preemption. Deliver missed interrupts when the vCPU is rescheduled and advance the vCPU's virtual time stepwise for each one.</dd> 
<dt><b>no_delay_for_missed_ticks</b></dt> 
<dd>No delay for missed ticks. As above, missed interrupts are delivered, but guest time always tracks wallclock (i.e., real) time while doing so. This is the default.</dd> 
<dt><b>no_missed_ticks_pending</b></dt> 
<dd>No missed interrupts are held pending. Instead, to ensure ticks are delivered at some non-zero rate, if we detect missed ticks then the internal tick alarm is not disabled if the vCPU is preempted during the next tick period.</dd> 
<dt><b>one_missed_tick_pending</b></dt> 
<dd>One missed tick pending. Missed interrupts are collapsed together and delivered as one 'late tick'. Guest time always tracks wallclock (i.e., real) time.</dd>
</dl> 
<p><i>Memory layout</i></p>
<dl> 
<dt><b>mmio_hole=MBYTES</b></dt> 
<dd>Specifies the size the MMIO hole below 4GiB will be. Only valid for <b>device_model_version=&quot;qemu-xen&quot;</b>. <p>Cannot be smaller than 256. Cannot be larger than 3840.</p> <p>Known good large value is 3072.</p> </dd>
</dl>
<p><i>Support for Paravirtualisation of HVM Guests</i></p>
<p>The following options allow Paravirtualised features (such as devices) to be exposed to the guest Operating System in an HVM guest. Utilising these features requires specific guest support but when available they will result in improved performance.</p>
<dl> 
<dt><b>xen_platform_pci=BOOLEAN</b></dt> 
<dd>Enable or disable the Xen platform PCI device. The presence of this virtual device enables a guest Operating System (subject to the availability of suitable drivers) to make use of paravirtualisation features such as disk and network devices etc. Enabling these drivers improves performance and is strongly recommended when available. PV drivers are available for various Operating Systems including HVM Linux (out-of-the-box) and Microsoft Windows &lt;https://xenproject.org/windows-pv-drivers/&gt;. <p>Setting <b>xen_platform_pci=0</b> with the default device_model &quot;qemu-xen&quot; requires at least QEMU 1.6.</p> </dd> 
<dt><b>viridian=[ &quot;GROUP&quot;, &quot;GROUP&quot;, ...]</b> or <b>viridian=BOOLEAN</b></dt> 
<dd>The groups of Microsoft Hyper-V (AKA viridian) compatible enlightenments exposed to the guest. The following groups of enlightenments may be specified:</dd>
</dl> <dl> 
<dt><b>base</b></dt> 
<dd>This group incorporates the Hypercall MSRs, Virtual processor index MSR, and APIC access MSRs. These enlightenments can improve performance of Windows Vista and Windows Server 2008 onwards and setting this option for such guests is strongly recommended. This group is also a pre-requisite for all others. If it is disabled then it is an error to attempt to enable any other group.</dd> 
<dt><b>freq</b></dt> 
<dd>This group incorporates the TSC and APIC frequency MSRs. These enlightenments can improve performance of Windows 7 and Windows Server 2008 R2 onwards.</dd> 
<dt><b>time_ref_count</b></dt> 
<dd>This group incorporates Partition Time Reference Counter MSR. This enlightenment can improve performance of Windows 8 and Windows Server 2012 onwards.</dd> 
<dt><b>reference_tsc</b></dt> 
<dd>This set incorporates the Partition Reference TSC MSR. This enlightenment can improve performance of Windows 7 and Windows Server 2008 R2 onwards.</dd> 
<dt><b>hcall_remote_tlb_flush</b></dt> 
<dd>This set incorporates use of hypercalls for remote TLB flushing. This enlightenment may improve performance of Windows guests running on hosts with higher levels of (physical) CPU contention.</dd> 
<dt><b>apic_assist</b></dt> 
<dd>This set incorporates use of the APIC assist page to avoid EOI of the local APIC. This enlightenment may improve performance of guests that make use of per-vCPU event channel upcall vectors. Note that this enlightenment will have no effect if the guest is using APICv posted interrupts.</dd> 
<dt><b>crash_ctl</b></dt> 
<dd>This group incorporates the crash control MSRs. These enlightenments allow Windows to write crash information such that it can be logged by Xen.</dd> 
<dt><b>stimer</b></dt> 
<dd>This set incorporates the SynIC and synthetic timer MSRs. Windows will use synthetic timers in preference to emulated HPET for a source of ticks and hence enabling this group will ensure that ticks will be consistent with use of an enlightened time source (<b>time_ref_count</b> or <b>reference_tsc</b>).</dd> 
<dt><b>hcall_ipi</b></dt> 
<dd>This set incorporates use of a hypercall for interprocessor interrupts. This enlightenment may improve performance of Windows guests with multiple virtual CPUs.</dd> 
<dt><b>ex_processor_masks</b></dt> 
<dd>This set enables new hypercall variants taking a variably-sized sparse <b>Virtual Processor Set</b> as an argument, rather than a simple 64-bit mask. Hence this enlightenment must be specified for guests with more than 64 vCPUs if <b>hcall_remote_tlb_flush</b> and/or <b>hcall_ipi</b> are also specified.</dd> 
<dt><b>no_vp_limit</b></dt> 
<dd>This group when set indicates to a guest that the hypervisor does not explicitly have any limits on the number of Virtual processors a guest is allowed to bring up. It is strongly recommended to keep this enabled for guests with more than 64 vCPUs.</dd> 
<dt><b>cpu_hotplug</b></dt> 
<dd>This set enables dynamic changes to Virtual processor states in Windows guests effectively allowing vCPU hotplug.</dd> 
<dt><b>defaults</b></dt> 
<dd>This is a special value that enables the default set of groups, which is currently the <b>base</b>, <b>freq</b>, <b>time_ref_count</b>, <b>apic_assist</b>, <b>crash_ctl</b>, <b>no_vp_limit</b> and <b>cpu_hotplug</b> groups.</dd> 
<dt><b>all</b></dt> 
<dd>This is a special value that enables all available groups.</dd>
</dl> <p>Groups can be disabled by prefixing the name with '!'. So, for example, to enable all groups except <b>freq</b>, specify:</p>

<p><b>viridian=[ &quot;all&quot;, &quot;!freq&quot; ]</b></p> <p>For details of the enlightenments see the latest version of Microsoft's Hypervisor Top-Level Functional Specification.</p>
<p>The enlightenments should be harmless for other versions of Windows (although they will not give any benefit) and the majority of other non-Windows OSes. However it is known that they are incompatible with some other Operating Systems and in some circumstance can prevent Xen's own paravirtualisation interfaces for HVM guests from being used.</p>
<p>The viridian option can be specified as a boolean. A value of true (1) is equivalent to the list [ &quot;defaults&quot; ], and a value of false (0) is equivalent to an empty list.</p> <dl> 
<dt><b>hvm_pirq=BOOLEAN</b></dt> 
<dd>Select whether the guest is allowed to route interrupts from devices (either emulated or passed through) over event channels. <p>This option is disabled by default.</p> </dd>
</dl>
<p><i>Emulated VGA Graphics Device</i></p>
<p>The following options control the features of the emulated graphics device. Many of these options behave similarly to the equivalent key in the <b>VFB_SPEC_STRING</b> for configuring virtual frame buffer devices (see above).</p>
<dl> 
<dt><b>videoram=MBYTES</b></dt> 
<dd>Sets the amount of RAM which the emulated video card will contain, which in turn limits the resolutions and bit depths which will be available. <p>When using the qemu-xen-traditional device-model, the default as well as minimum amount of video RAM for stdvga is 8 MB, which is sufficient for e.g. 1600x1200 at 32bpp. For the upstream qemu-xen device-model, the default and minimum is 16 MB.</p> <p>When using the emulated Cirrus graphics card (<b>vga=&quot;cirrus&quot;</b>) and the qemu-xen-traditional device-model, the amount of video RAM is fixed at 4 MB, which is sufficient for 1024x768 at 32 bpp. For the upstream qemu-xen device-model, the default and minimum is 8 MB.</p> <p>For QXL vga, both the default and minimal are 128MB. If <b>videoram</b> is set less than 128MB, an error will be triggered.</p> </dd> 
<dt><b>stdvga=BOOLEAN</b></dt> 
<dd>Specifies a standard VGA card with VBE (VESA BIOS Extensions) as the emulated graphics device. If your guest supports VBE 2.0 or later (e.g. Windows XP onwards) then you should enable this. stdvga supports more video ram and bigger resolutions than Cirrus. The default is false (0) which means to emulate a Cirrus Logic GD5446 VGA card. <b>This option is deprecated, use vga=&quot;stdvga&quot; instead</b>.</dd> 
<dt><b>vga=&quot;STRING&quot;</b></dt> 
<dd>Selects the emulated video card. Options are: <b>none</b>, <b>stdvga</b>, <b>cirrus</b> and <b>qxl</b>. The default is <b>cirrus</b>. <p>In general, QXL should work with the Spice remote display protocol for acceleration, and a QXL driver is necessary in the guest in that case. QXL can also work with the VNC protocol, but it will be like a standard VGA card without acceleration.</p> </dd> 
<dt><b>vnc=BOOLEAN</b></dt> 
<dd>Allow access to the display via the VNC protocol. This enables the other VNC-related settings. The default is (1) enabled.</dd> 
<dt><b>vnclisten=&quot;ADDRESS[:DISPLAYNUM]&quot;</b></dt> 
<dd>Specifies the IP address and, optionally, the VNC display number to use.</dd> 
<dt><b>vncdisplay=DISPLAYNUM</b></dt> 
<dd>Specifies the VNC display number to use. The actual TCP port number will be DISPLAYNUM+5900.</dd> 
<dt><b>vncunused=BOOLEAN</b></dt> 
<dd>Requests that the VNC display setup searches for a free TCP port to use. The actual display used can be accessed with <b>xl vncviewer</b>.</dd> 
<dt><b>vncpasswd=&quot;PASSWORD&quot;</b></dt> 
<dd>Specifies the password for the VNC server. If the password is set to an empty string, authentication on the VNC server will be disabled allowing any user to connect.</dd> 
<dt><b>keymap=&quot;LANG&quot;</b></dt> 
<dd>Configure the keymap to use for the keyboard associated with this display. If the input method does not easily support raw keycodes (e.g. this is often the case when using VNC) then this allows us to correctly map the input keys into keycodes seen by the guest. The specific values which are accepted are defined by the version of the device-model which you are using. See <b>Keymaps</b> below or consult the <b><a href="/docs/linux/man/1-qemu/">qemu</a>(1)</b> manpage. The default is <b>en-us</b>.</dd> 
<dt><b>sdl=BOOLEAN</b></dt> 
<dd>Specifies that the display should be presented via an X window (using Simple DirectMedia Layer). The default is (0) not enabled.</dd> 
<dt><b>opengl=BOOLEAN</b></dt> 
<dd>Enable OpenGL acceleration of the SDL display. Only effects machines using <b>device_model_version=&quot;qemu-xen-traditional&quot;</b> and only if the device-model was compiled with OpenGL support. Default is (0) false.</dd> 
<dt><b>nographic=BOOLEAN</b></dt> 
<dd>Enable or disable the virtual graphics device. The default is to provide a VGA graphics device but this option can be used to disable it.</dd>
</dl>
<p><i>Spice Graphics Support</i></p>
<p>The following options control the features of SPICE.</p>
<dl> 
<dt><b>spice=BOOLEAN</b></dt> 
<dd>Allow access to the display via the SPICE protocol. This enables the other SPICE-related settings.</dd> 
<dt><b>spicehost=&quot;ADDRESS&quot;</b></dt> 
<dd>Specifies the interface address to listen on if given, otherwise any interface.</dd> 
<dt><b>spiceport=NUMBER</b></dt> 
<dd>Specifies the port to listen on by the SPICE server if SPICE is enabled.</dd> 
<dt><b>spicetls_port=NUMBER</b></dt> 
<dd>Specifies the secure port to listen on by the SPICE server if SPICE is enabled. At least one of <b>spiceport</b> or <b>spicetls_port</b> must be given if SPICE is enabled. <p><b>Note:</b> the options depending on <b>spicetls_port</b> have not been supported.</p> </dd> 
<dt><b>spicedisable_ticketing=BOOLEAN</b></dt> 
<dd>Enable clients to connect without specifying a password. When disabled, <b>spicepasswd</b> must be set. The default is (0) false.</dd> 
<dt><b>spicepasswd=&quot;PASSWORD&quot;</b></dt> 
<dd>Specify the password which is used by clients for establishing a connection.</dd> 
<dt><b>spiceagent_mouse=BOOLEAN</b></dt> 
<dd>Whether SPICE agent is used for client mouse mode. The default is (1) true.</dd> 
<dt><b>spicevdagent=BOOLEAN</b></dt> 
<dd>Enables the SPICE vdagent. The SPICE vdagent is an optional component for enhancing user experience and performing guest-oriented management tasks. Its features include: client mouse mode (no need to grab the mouse by the client, no mouse lag), automatic adjustment of screen resolution, copy and paste (text and image) between the client and the guest. It also requires the vdagent service installed on the guest OS to work. The default is (0) disabled.</dd> 
<dt><b>spice_clipboard_sharing=BOOLEAN</b></dt> 
<dd>Enables SPICE clipboard sharing (copy/paste). It requires that <b>spicevdagent</b> is enabled. The default is (0) false.</dd> 
<dt><b>spiceusbredirection=NUMBER</b></dt> 
<dd>Enables SPICE USB redirection. Creates a NUMBER of USB redirection channels for redirecting up to 4 USB devices from the SPICE client to the guest's QEMU. It requires an USB controller and, if not defined, it will automatically add an USB2.0 controller. The default is (0) disabled.</dd> 
<dt><b>spice_image_compression=&quot;COMPRESSION&quot;</b></dt> 
<dd>Specifies what image compression is to be used by SPICE (if given), otherwise the QEMU default will be used. Please see the documentation of your QEMU version for more details. <p>Available options are: <b>auto_glz, auto_lz, quic, glz, lz, off</b>.</p> </dd> 
<dt><b>spice_streaming_video=&quot;VIDEO&quot;</b></dt> 
<dd>Specifies what streaming video setting is to be used by SPICE (if given), otherwise the QEMU default will be used. <p>Available options are: <b>filter, all, off</b>.</p> </dd>
</dl>
<p><i>Miscellaneous Emulated Hardware</i></p>
<dl> 
<dt><b>serial=[ &quot;DEVICE&quot;, &quot;DEVICE&quot;, ...]</b></dt> 
<dd>Redirect virtual serial ports to <b>DEVICE</b>s. Please see the <b>-serial</b> option in the <b><a href="/docs/linux/man/1-qemu/">qemu</a>(1)</b> manpage for details of the valid <b>DEVICE</b> options. Default is <b>vc</b> when in graphical mode and <b>stdio</b> if <b>nographic=1</b> is used. <p>The form serial=DEVICE is also accepted for backwards compatibility.</p> </dd> 
<dt><b>soundhw=&quot;DEVICE&quot;</b></dt> 
<dd>Select the virtual sound card to expose to the guest. The valid devices are <b>hda</b>, <b>ac97</b>, <b>es1370</b>, <b>adlib</b>, <b>cs4231a</b>, <b>gus</b>, <b>sb16</b> if there are available with the device model QEMU. The default is not to export any sound device.</dd> 
<dt><b>vkb_device=BOOLEAN</b></dt> 
<dd>Specifies that the HVM guest gets a vkdb. The default is true (1). <p>This option is only used when <b>vkb=[]</b> is unset.</p> </dd> 
<dt><b>usb=BOOLEAN</b></dt> 
<dd>Enables or disables an emulated USB bus in the guest.</dd> 
<dt><b>usbversion=NUMBER</b></dt> 
<dd>Specifies the type of an emulated USB bus in the guest, values 1 for USB1.1, 2 for USB2.0 and 3 for USB3.0. It is available only with an upstream QEMU. Due to implementation limitations this is not compatible with the <b>usb</b> and <b>usbdevice</b> parameters. Default is (0) no USB controller defined.</dd> 
<dt><b>usbdevice=[ &quot;DEVICE&quot;, &quot;DEVICE&quot;, ...]</b></dt> 
<dd>Adds <b>DEVICE</b>s to the emulated USB bus. The USB bus must also be enabled using <b>usb=1</b>. The most common use for this option is <b>usbdevice=['tablet']</b> which adds a pointer device using absolute coordinates. Such devices function better than relative coordinate devices (such as a standard mouse) since many methods of exporting guest graphics (such as VNC) work better in this mode. Note that this is independent of the actual pointer device you are using on the host/client side. <p>Host devices can also be passed through in this way, by specifying host:USBID, where USBID is of the form xxxx:yyyy. The USBID can typically be found by using <b>lsusb(1)</b> or <b><a href="/docs/linux/man/1-usb-devices/">usb-devices</a>(1)</b>.</p> <p>If you wish to use the &quot;host:bus.addr&quot; format, remove any leading '0' from the bus and addr. For example, for the USB device on bus 008 dev 002, you should write &quot;host:8.2&quot;.</p> <p>The form usbdevice=DEVICE is also accepted for backwards compatibility.</p> <p>More valid options can be found in the &quot;usbdevice&quot; section of the QEMU documentation.</p> </dd> 
<dt><b>vendor_device=&quot;VENDOR_DEVICE&quot;</b></dt> 
<dd>Selects which variant of the QEMU xen-pvdevice should be used for this guest. Valid values are:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>The xen-pvdevice should be omitted. This is the default.</dd> 
<dt><b>xenserver</b></dt> 
<dd>The xenserver variant of the xen-pvdevice (device-id=C000) will be specified, enabling the use of XenServer PV drivers in the guest.</dd>
</dl> <p>This parameter only takes effect when device_model_version=qemu-xen. See <b>xen-pci-device-reservations(7)</b> for more information.</p> <h3>PVH Guest Specific Options</h3>
<dl> 
<dt><b>nestedhvm=BOOLEAN</b></dt> 
<dd>Enable or disables guest access to hardware virtualisation features, e.g. it allows a guest Operating System to also function as a hypervisor. You may want this option if you want to run another hypervisor (including another copy of Xen) within a Xen guest or to support a guest Operating System which uses hardware virtualisation extensions (e.g. Windows XP compatibility mode on more modern Windows OS). <p>This option is disabled by default.</p> </dd> 
<dt><b>bootloader=&quot;PROGRAM&quot;</b></dt> 
<dd>Run &quot;PROGRAM&quot; to find the kernel image and ramdisk to use. Normally &quot;PROGRAM&quot; would be &quot;pygrub&quot;, which is an emulation of grub/grub2/syslinux. Either <b>kernel</b> or <b>bootloader</b> must be specified for PV guests.</dd> 
<dt><b>bootloader_args=[ &quot;ARG&quot;, &quot;ARG&quot;, ...]</b></dt> 
<dd>Append <b>ARG</b>s to the arguments to the <b>bootloader</b> program. Alternatively if the argument is a simple string then it will be split into words at whitespace <b>(this second option is deprecated)</b>.</dd> 
<dt><b>bootloader_restrict=BOOLEAN</b></dt> 
<dd>Attempt to restrict the bootloader after startup, to limit the consequences of security vulnerabilities due to parsing guest owned image files. <p>See docs/features/qemu-deprivilege.pandoc for more information on how to setup the unprivileged users.</p> <p>Note that running the bootloader in restricted mode also implies using non-interactive mode, and the disk image must be readable by the restricted user.</p> </dd> 
<dt><b>bootloader_user=USERNAME</b></dt> 
<dd>When using bootloader_restrict, run the bootloader as this user. <p>NOTE: Each domain MUST have a SEPARATE username.</p> <p>See docs/features/qemu-deprivilege.pandoc for more information.</p> </dd> 
<dt><b>timer_mode=&quot;MODE&quot;</b></dt> 
<dd>Specifies the mode for Virtual Timers. The valid values are as follows:</dd>
</dl> <dl> 
<dt><b>delay_for_missed_ticks</b></dt> 
<dd>Delay for missed ticks. Do not advance a vCPU's time beyond the correct delivery time for interrupts that have been missed due to preemption. Deliver missed interrupts when the vCPU is rescheduled and advance the vCPU's virtual time stepwise for each one.</dd> 
<dt><b>no_delay_for_missed_ticks</b></dt> 
<dd>No delay for missed ticks. As above, missed interrupts are delivered, but guest time always tracks wallclock (i.e., real) time while doing so. This is the default.</dd> 
<dt><b>no_missed_ticks_pending</b></dt> 
<dd>No missed interrupts are held pending. Instead, to ensure ticks are delivered at some non-zero rate, if we detect missed ticks then the internal tick alarm is not disabled if the vCPU is preempted during the next tick period.</dd> 
<dt><b>one_missed_tick_pending</b></dt> 
<dd>One missed tick pending. Missed interrupts are collapsed together and delivered as one 'late tick'. Guest time always tracks wallclock (i.e., real) time.</dd>
</dl> 
<p><i>Paging</i></p>
<p>The following options control the mechanisms used to virtualise guest memory. The defaults are selected to give the best results for the common cases so you should normally leave these options unspecified.</p>
<dl> 
<dt><b>hap=BOOLEAN</b></dt> 
<dd>Turns &quot;hardware assisted paging&quot; (the use of the hardware nested page table feature) on or off. This feature is called EPT (Extended Page Tables) by Intel and NPT (Nested Page Tables) or RVI (Rapid Virtualisation Indexing) by AMD. If turned off, Xen will run the guest in &quot;shadow page table&quot; mode where the guest's page table updates and/or TLB flushes etc. will be emulated. Use of HAP is the default when available.</dd> 
<dt><b>oos=BOOLEAN</b></dt> 
<dd>Turns &quot;out of sync pagetables&quot; on or off. When running in shadow page table mode, the guest's page table updates may be deferred as specified in the Intel/AMD architecture manuals. However, this may expose unexpected bugs in the guest, or find bugs in Xen, so it is possible to disable this feature. Use of out of sync page tables, when Xen thinks it appropriate, is the default.</dd> 
<dt><b>shadow_memory=MBYTES</b></dt> 
<dd>Number of megabytes to set aside for shadowing guest pagetable pages (effectively acting as a cache of translated pages) or to use for HAP state. By default this is 1MB per guest vCPU plus 8KB per MB of guest RAM. You should not normally need to adjust this value. However, if you are not using hardware assisted paging (i.e. you are using shadow mode) and your guest workload consists of a very large number of similar processes then increasing this value may improve performance. <p>On Arm, this field is used to determine the size of the guest P2M pages pool, and the default value is the same as x86 HAP mode, plus 512KB to cover the extended regions. Users should adjust this value if bigger P2M pool size is needed.</p> </dd>
</dl> <h3>Device-Model Options</h3>
<p>The following options control the selection of the device-model. This is the component which provides emulation of the virtual devices to an HVM guest. For a PV guest a device-model is sometimes used to provide backends for certain PV devices (most usually a virtual framebuffer device).</p>
<dl> 
<dt><b>device_model_version=&quot;DEVICE-MODEL&quot;</b></dt> 
<dd>Selects which variant of the device-model should be used for this guest. <p>Valid values are:</p> </dd>
</dl> <dl> 
<dt><b>qemu-xen</b></dt> 
<dd>Use the device-model merged into the upstream QEMU project. This device-model is the default for Linux dom0.</dd> 
<dt><b>qemu-xen-traditional</b></dt> 
<dd>Use the device-model based upon the historical Xen fork of QEMU. This device-model is still the default for NetBSD dom0.</dd>
</dl> <p>It is recommended to accept the default value for new guests. If you have existing guests then, depending on the nature of the guest Operating System, you may wish to force them to use the device model which they were installed with.</p> <dl> 
<dt><b>device_model_override=&quot;PATH&quot;</b></dt> 
<dd>Override the path to the binary to be used as the device-model running in toolstack domain. The binary provided here MUST be consistent with the <b>device_model_version</b> which you have specified. You should not normally need to specify this option.</dd> 
<dt><b>stubdomain_kernel=&quot;PATH&quot;</b></dt> 
<dd>Override the path to the kernel image used as device-model stubdomain. The binary provided here MUST be consistent with the <b>device_model_version</b> which you have specified. In case of <b>qemu-xen-traditional</b> it is expected to be MiniOS-based stubdomain image, in case of <b>qemu-xen</b> it is expected to be Linux-based stubdomain kernel.</dd> 
<dt><b>stubdomain_cmdline=&quot;STRING&quot;</b></dt> 
<dd>Set the device-model stubdomain kernel command line to <b>STRING</b>.</dd> 
<dt><b>stubdomain_ramdisk=&quot;PATH&quot;</b></dt> 
<dd>Override the path to the ramdisk image used as device-model stubdomain. The binary provided here is to be used by a kernel pointed by <b>stubdomain_kernel</b>. It is known to be used only by Linux-based stubdomain kernel.</dd> 
<dt><b>stubdomain_memory=MBYTES</b></dt> 
<dd>Start the stubdomain with MBYTES megabytes of RAM. Default is 128.</dd> 
<dt><b>device_model_stubdomain_override=BOOLEAN</b></dt> 
<dd>Override the use of stubdomain based device-model. Normally this will be automatically selected based upon the other features and options you have selected.</dd> 
<dt><b>device_model_stubdomain_seclabel=&quot;LABEL&quot;</b></dt> 
<dd>Assign an XSM security label to the device-model stubdomain.</dd> 
<dt><b>device_model_args=[ &quot;ARG&quot;, &quot;ARG&quot;, ...]</b></dt> 
<dd>Pass additional arbitrary options on the device-model command line. Each element in the list is passed as an option to the device-model.</dd> 
<dt><b>device_model_args_pv=[ &quot;ARG&quot;, &quot;ARG&quot;, ...]</b></dt> 
<dd>Pass additional arbitrary options on the device-model command line for a PV device model only. Each element in the list is passed as an option to the device-model.</dd> 
<dt><b>device_model_args_hvm=[ &quot;ARG&quot;, &quot;ARG&quot;, ...]</b></dt> 
<dd>Pass additional arbitrary options on the device-model command line for an HVM device model only. Each element in the list is passed as an option to the device-model.</dd>
</dl> <h3>Keymaps</h3>
<p>The keymaps available are defined by the device-model which you are using. Commonly this includes:</p>

<pre>        ar  de-ch  es  fo     fr-ca  hu  ja  mk     no  pt-br  sv
        da  en-gb  et  fr     fr-ch  is  lt  nl     pl  ru     th
        de  en-us  fi  fr-be  hr     it  lv  nl-be  pt  sl     tr
</pre>
<p>The default is <b>en-us</b>.</p>
<p>See <b><a href="/docs/linux/man/1-qemu/">qemu</a>(1)</b> for more information.</p> <h3>Architecture Specific options</h3>
<p><i>ARM</i></p>
<dl> 
<dt><b>gic_version=&quot;vN&quot;</b></dt> 
<dd>Version of the GIC emulated for the guest. <p>Currently, the following versions are supported:</p> </dd>
</dl> <dl> 
<dt><b>v2</b></dt> 
<dd>Emulate a GICv2</dd> 
<dt><b>v3</b></dt> 
<dd>Emulate a GICv3. Note that the emulated GIC does not support the GICv2 compatibility mode.</dd> 
<dt><b>default</b></dt> 
<dd>Emulate the same version as the native GIC hardware used by the host where the domain was created.</dd>
</dl> <p>This requires hardware compatibility with the requested version, either natively or via hardware backwards compatibility support.</p> <dl> 
<dt><b>vuart=&quot;uart&quot;</b></dt> 
<dd>To enable vuart console, user must specify the following option in the VM config file: <p>vuart = &quot;sbsa_uart&quot;</p> <p>Currently, only the &quot;sbsa_uart&quot; model is supported for ARM.</p> </dd> 
<dt><b>sve=&quot;vl&quot;</b></dt> 
<dd>The `sve` parameter enables Arm Scalable Vector Extension (SVE) usage for the guest and sets the maximum SVE vector length, the option is applicable only to AArch64 guests. A value equal to &quot;disabled&quot; disables the feature, this is the default value. Allowed values are &quot;disabled&quot;, &quot;128&quot;, &quot;256&quot;, &quot;384&quot;, &quot;512&quot;, &quot;640&quot;, &quot;768&quot;, &quot;896&quot;, &quot;1024&quot;, &quot;1152&quot;, &quot;1280&quot;, &quot;1408&quot;, &quot;1536&quot;, &quot;1664&quot;, &quot;1792&quot;, &quot;1920&quot;, &quot;2048&quot;, &quot;hw&quot;. Specifying &quot;hw&quot; means that the maximum vector length supported by the platform will be used. Please be aware that if a specific vector length is passed and its value is above the maximum vector length supported by the platform, an error will be raised.</dd> 
<dt><b>llc_colors=[ &quot;RANGE&quot;, &quot;RANGE&quot;, ...]</b></dt> 
<dd>Specify the Last Level Cache (LLC) color configuration for the guest. <b>RANGE</b> can be either a single color value or a hypen-separated closed interval of colors (such as &quot;0-4&quot;).</dd> 
<dt><b>nr_spis=&quot;NR_SPIS&quot;</b></dt> 
<dd>An optional integer parameter specifying the number of SPIs (Shared Peripheral Interrupts) to allocate for the domain. Max is 991 SPIs. If the value specified by the `nr_spis` parameter is smaller than the number of SPIs calculated by the toolstack based on the devices allocated for the domain, or the `nr_spis` parameter is not specified, the value calculated by the toolstack will be used for the domain. Otherwise, the value specified by the `nr_spis` parameter will be used. The number of SPIs should match the highest interrupt ID that will be assigned to the domain.</dd>
</dl>
<p><i>x86</i></p>
<dl> 
<dt><b>mca_caps=[ &quot;CAP&quot;, &quot;CAP&quot;, ... ]</b></dt> 
<dd>(HVM only) Enable MCA capabilities besides default ones enabled by Xen hypervisor for the HVM domain. &quot;CAP&quot; can be one in the following list:</dd>
</dl> <dl> 
<dt><b>&quot;lmce&quot;</b></dt> 
<dd>Intel local MCE</dd> 
<dt><b>default</b></dt> 
<dd>No MCA capabilities in above list are enabled.</dd>
</dl> 
<dl> 
<dt><b>msr_relaxed=BOOLEAN</b></dt> 
<dd>The &quot;msr_relaxed&quot; boolean is an interim option, and defaults to false. <p>In Xen 4.15, the default behaviour for unhandled MSRs has been changed, to avoid leaking host data into guests, and to avoid breaking guest logic which uses #GP probing to identify the availability of MSRs.</p> <p>However, this new stricter behaviour has the possibility to break guests, and a more 4.14-like behaviour can be selected by setting this option.</p> <p>If using this option is necessary to fix an issue, please report a bug.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-xl/">xl</a></b>(1)</dt> 
 
<dt><b>xl.conf</b>(5)</dt> 
 
<dt><b>xlcpupool.cfg</b>(5)</dt> 
 
<dt><b>xl-disk-configuration</b>(5)</dt> 
 
<dt><b>xl-network-configuration</b>(5)</dt> 
 
<dt><b>xen-tscmode</b>(7)</dt> 

</dl> <h2>FILES</h2>
<p><i>/etc/xen/NAME.cfg</i> <i>/var/lib/xen/dump/NAME</i></p> <h2>BUGS</h2>
<p>This document may contain items which require further documentation. Patches to improve incomplete items (or any other item) are gratefully received on the xen-devel@lists.xenproject.org mailing list. Please see &lt;https://wiki.xenproject.org/wiki/Submitting_Xen_Project_Patches&gt; for information on how to submit a patch to Xen.</p>
