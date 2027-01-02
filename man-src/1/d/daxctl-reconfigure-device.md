---
title: "daxctl-reconfigure-device(1)"
name: "daxctl-reconfigure-device"
section: "1"
letter: "d"
url: "/docs/linux/man/1-daxctl-reconfigure-device/"
description: "daxctl-reconfigure-device – Reconfigure a dax device into a different mode"
---

<p>daxctl-reconfigure-device – Reconfigure a dax device into a different mode</p> <h2>SYNOPSIS</h2>
<pre><code>daxctl reconfigure-device &lt;dax0.0&gt; [&lt;dax1.0&gt;...&lt;daxY.Z&gt;] [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Reconfigure the operational mode of a dax device. This can be used to convert a regular <i>devdax</i> mode device to the <i>system-ram</i> mode which arranges for the dax range to be hot-plugged into the system as regular memory.</p>

<p><br/>
<b>Note</b></p><p>This is a destructive operation. Any data on the dax device <b>will</b> be <br/> lost.</p>
 
<p><br/>
<b>Note</b></p><p>Device reconfiguration depends on the dax-bus device model. See <br/> daxctl-migrate-device-model(1) for more information. If dax-class is in use (via the dax_pmem_compat driver), the reconfiguration will fail with an error such as the following:</p>
  <pre># daxctl reconfigure-device --mode=system-ram --region=0 all
libdaxctl: daxctl_dev_disable: dax3.0: error: device model is dax-class
dax3.0: disable failed: Operation not supported
error reconfiguring devices: Operation not supported
reconfigured 0 devices</pre> <p><i>daxctl-reconfigure-device</i> nominally expects that it will online new memory blocks as <i>movable</i>, so that kernel data doesn’t make it into this memory. However, there are other potential agents that may be configured to automatically online new hot-plugged memory as it appears. Most notably, these are the <i>/sys/devices/system/memory/auto_online_blocks</i> configuration, or system udev rules. If such an agent races to online memory sections, daxctl checks if the blocks were onlined as <i>movable</i> memory. If this was not the case, and the memory blocks are found to be in a different zone, then a warning is displayed. If it is desired that a different agent control the onlining of memory blocks, and the associated memory zone, then it is recommended to use the --no-online option described below. This will abridge the device reconfiguration operation to just hotplugging the memory, and refrain from then onlining it.</p>
<p>In case daxctl detects that there is a kernel policy to auto-online blocks (via /sys/devices/system/memory/auto_online_blocks), then reconfiguring to system-ram will result in a failure. This can be overridden with <i>--force</i>.</p> <h2>THEORY OF OPERATION</h2>
<p>The kernel device-dax subsystem surfaces character devices that provide DAX-access (direct mappings sans page-cache buffering) to a given memory region. The devices are named /dev/daxX.Y where X is a region-id and Y is an instance-id within that region. There are 2 mechanisms that trigger device-dax instances to appear:</p>

<p>1.Persistent Memory (PMEM) namespace configured in &quot;devdax&quot; mode. See &quot;ndctl create-namspace --help&quot; and <i>CONFIG_DEV_DAX_PMEM</i> &lt;https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/dax/Kconfig&gt;. In this case the device-dax instance is statically sized to its host memory region which is bounded to the physical address range of the host namespace.</p>

<p>2.Soft Reserved memory enumerated by platform firmware. On EFI systems this is communicated via the so called EFI_MEMORY_SP &quot;Special Purpose&quot; attribute. See <i>CONFIG_DEV_DAX_HMEM</i> &lt;https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/dax/Kconfig&gt;. In this case the device-dax instance(s) associated with the given memory region can be resized and divided into multiple devices.</p>
<p>In the Soft Reservation case the expectation for EFI + ACPI based platforms is that in addition to the EFI_MEMORY_SP attribute the firmware also creates distinct ACPI proximity domains for any address range that has different performance characteristics than default &quot;System RAM&quot;. So, the SRAT will define the proximity domain, the SLIT communicates relative distance to other proximity domains, and the HMAT is populated with nominal read/write latency and read/write bandwidth data. That HMAT data is emitted to the kernel log on bootup, and also exported to sysfs. See <i>NUMAPERF</i> &lt;https://www.kernel.org/doc/html/latest/admin-guide/mm/numaperf.html&gt;, for the runtime representation of CPU to Memory node performance details.</p>
<p>Outside of the NUMA performance details linked above the other method to detect the presence of &quot;Soft Reserved&quot; memory is to dump /proc/iomem and look for &quot;Soft Reserved&quot; ranges. If the kernel was not built with CONFIG_EFI_SOFT_RESERVE, predates the introduction of CONFIG_EFI_SOFT_RESERVE (v5.5), or was booted with the efi=nosoftreserve command line then device-dax will not attach and the expectation is that the memory shows up as a memory-only NUMA node. Otherwise the memory shows up as a device-dax instance and DAXCTL(1) can be used to optionally partition it and assign the memory back to the kernel as &quot;System RAM&quot;, or the device can be mapped directly as the back end of a userspace memory allocator like <i>LIBVMEM</i> &lt;https://pmem.io/vmem/libvmem/&gt;.</p> <h2>EXAMPLES</h2>
<p>•Reconfigure dax0.0 to system-ram mode, don’t online the memory</p>
 <pre># daxctl reconfigure-device --mode=system-ram --no-online dax0.0
[
  {
    &quot;chardev&quot;:&quot;dax0.0&quot;,
    &quot;size&quot;:16777216000,
    &quot;target_node&quot;:2,
    &quot;mode&quot;:&quot;system-ram&quot;
  }
]</pre> 
<p>•Reconfigure dax0.0 to devdax mode, attempt to offline the memory</p>
 <pre># daxctl reconfigure-device --human --mode=devdax --force dax0.0
{
  &quot;chardev&quot;:&quot;dax0.0&quot;,
  &quot;size&quot;:&quot;15.63 GiB (16.78 GB)&quot;,
  &quot;target_node&quot;:2,
  &quot;mode&quot;:&quot;devdax&quot;
}</pre> 
<p>•Reconfigure all dax devices on region0 to system-ram mode</p>
 <pre># daxctl reconfigure-device --mode=system-ram --region=0 all
[
  {
    &quot;chardev&quot;:&quot;dax0.0&quot;,
    &quot;size&quot;:16777216000,
    &quot;target_node&quot;:2,
    &quot;mode&quot;:&quot;system-ram&quot;
  },
  {
    &quot;chardev&quot;:&quot;dax0.1&quot;,
    &quot;size&quot;:16777216000,
    &quot;target_node&quot;:3,
    &quot;mode&quot;:&quot;system-ram&quot;
  }
]</pre> 
<p>•Run a process called <i>some-service</i> using numactl to restrict its cpu nodes to <i>0</i> and <i>1</i>, and memory allocations to node 2 (determined using daxctl_dev_get_target_node() or <i>daxctl list</i>)</p>
 <pre># daxctl reconfigure-device --mode=system-ram dax0.0
[
  {
    &quot;chardev&quot;:&quot;dax0.0&quot;,
    &quot;size&quot;:16777216000,
    &quot;target_node&quot;:2,
    &quot;mode&quot;:&quot;system-ram&quot;
  }
]
# numactl --cpunodebind=0-1 --membind=2 -- some-service --opt1 --opt2</pre> 
<p>•Change the size of a dax device</p>
 <pre># daxctl reconfigure-device dax0.1 -s 16G
reconfigured 1 device
# daxctl reconfigure-device dax0.1 -s 0
reconfigured 1 device</pre> <h2>OPTIONS</h2>
<p>-r, --region=</p>
<p>Restrict the operation to devices belonging to the specified region(s). A device-dax region is a contiguous range of memory that hosts one or more /dev/daxX.Y devices, where X is the region id and Y is the device instance id.</p>
<p>-s, --size=</p>
<p>For regions that support dax device creation, change the device size in bytes. This option supports the suffixes &quot;k&quot; or &quot;K&quot; for KiB, &quot;m&quot; or &quot;M&quot; for MiB, &quot;g&quot; or &quot;G&quot; for GiB and &quot;t&quot; or &quot;T&quot; for TiB.</p> <pre>The size must be a multiple of the region alignment.</pre>  <pre>This option is mutually exclusive with -m or --mode.</pre> <p>-a, --align</p>
<p>Applications that want to establish dax memory mappings with page table entries greater than system base page size (4K on x86) need a device that is sufficiently aligned. This defaults to 2M. Note that &quot;devdax&quot; mode enforces all mappings to be aligned to this value, i.e. it fails unaligned mapping attempts.</p> <pre>This option is mutually exclusive with -m or --mode.</pre> <p>-m, --mode=</p>
<p>Specify the mode to which the dax device(s) should be reconfigured.</p>
<p>•&quot;system-ram&quot;: hotplug the device into system memory.</p>

<p>•&quot;devdax&quot;: switch to the normal &quot;device dax&quot; mode. This requires the kernel to support hot-unplugging <i>kmem</i> based memory. If this is not available, a reboot is the only way to switch back to <i>devdax</i> mode.</p> <p>-N, --no-online</p>
<p>By default, memory sections provided by system-ram devices will be brought online automatically and immediately with the <i>online_movable</i> policy. Use this option to disable the automatic onlining behavior.</p>
<p>-C, --check-config</p>
<p>Get reconfiguration parameters from the global daxctl config file. This is typically used when daxctl-reconfigure-device is called from a systemd-udevd device unit file. The reconfiguration proceeds only if the match parameters in a <i>reconfigure-device</i> section of the config match the dax device specified on the command line. See the <i>PERSISTENT RECONFIGURATION</i> section for more details.</p>
<p>--no-movable</p>
<p><i>--movable</i> is the default. This can be overridden to online new memory such that it is not <i>movable</i>. This allows any allocation to potentially be served from this memory. This may preclude subsequent removal. With the <i>--movable</i> behavior (which is default), kernel allocations will not consider this memory, and it will be reserved for application use.</p>
<p>-f, --force</p> 
<p>•When converting from &quot;system-ram&quot; mode to &quot;devdax&quot;, it is expected that all the memory sections are first made offline. By default, daxctl won’t touch online memory. However with this option, attempt to offline the memory on the NUMA node associated with the dax device before converting it back to &quot;devdax&quot; mode.</p>

<p>•Additionally, if a kernel policy to auto-online blocks is detected, reconfiguration to system-ram fails. With this option, the failure can be overridden to allow reconfiguration regardless of kernel policy. Doing this may result in a successful reconfiguration, but it may not be possible to subsequently offline the memory without a reboot.</p> <p>-u, --human</p>
<p>By default the command will output machine-friendly raw-integer data. Instead, with this flag, numbers representing storage size will be formatted as human readable strings with units, other fields are converted to hexadecimal strings.</p>
<p>-v, --verbose</p>
<p>Emit more debug messages</p> <h2>PERSISTENT RECONFIGURATION</h2>
<p>The <i>mode</i> of a daxctl device is not persistent across reboots by default. This is because the device itself does not hold any metadata that hints at what mode it was set to, or is intended to be used. The default mode for such a device on boot is <i>devdax</i>.</p>
<p>The administrator may set policy such that certain dax devices are always reconfigured into a target configuration every boot. This is accomplished via a daxctl config file.</p>
<p>The config file may have multiple sections influencing different aspects of daxctl operation. The section of interest for persistent reconfiguration is <i>reconfigure-device</i>. The format of this is as follows:</p>
 <pre>[reconfigure-device &lt;unique_subsection_name&gt;]
nvdimm.uuid = &lt;NVDIMM namespace uuid&gt;
mode = &lt;desired reconfiguration mode&gt; (default: system-ram)
online = &lt;true|false&gt; (default: true)
movable = &lt;true|false&gt; (default: true)</pre> <p>Here is an example of a config snippet for managing three devdax namespaces, one is left in devdax mode, the second is changed to system-ram mode with default options (online, movable), and the third is set to system-ram mode, the memory is onlined, but not movable.</p>
<p>Note that the <i>subsection name</i> can be arbitrary, and is only used to identify a specific config section. It does not have to match the <i>device</i> <i>name</i> (e.g. <i>dax0.0</i> etc).</p>
 <pre>[reconfigure-device dax0]
nvdimm.uuid = ed93e918-e165-49d8-921d-383d7b9660c5
mode = devdax
[reconfigure-device dax1]
nvdimm.uuid = f36d02ff-1d9f-4fb9-a5b9-8ceb10a00fe3
mode = system-ram
[reconfigure-device dax2]
nvdimm.uuid = f36d02ff-1d9f-4fb9-a5b9-8ceb10a00fe3
mode = system-ram
online = true
movable = false</pre> <p>The following example can be used to create a devdax mode namespace, and simultaneously add the newly created namespace to the config file for system-ram conversion.</p>
 <pre>ndctl create-namespace --mode=devdax | \
        jq -r &quot;\&quot;[reconfigure-device $(uuidgen)]\&quot;, \&quot;nvdimm.uuid = \(.uuid)\&quot;, \&quot;mode = system-ram\&quot;&quot; &gt;&gt; $config_path</pre> <p>The default location for daxctl config files is under /etc/daxctl.conf.d/, and any file with a <i>.conf</i> suffix at this location is considered. It is acceptable to have multiple files containing ini-style config sections, but the {section, subsection} tuple must be unique across all config files under /etc/daxctl.conf.d/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>daxctl-list(1),daxctl-migrate-device-model[1]</p>
