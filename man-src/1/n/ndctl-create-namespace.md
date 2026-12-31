---

title: "ndctl-create-namespace(1)"
name: "ndctl-create-namespace"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-create-namespace/"
description: "ndctl-create-namespace – provision or reconfigure a namespace"
---

<p>ndctl-create-namespace – provision or reconfigure a namespace</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl create-namespace [&lt;options&gt;]</code></pre><h2>THEORY OF OPERATION</h2>
<p>The capacity of an NVDIMM REGION (contiguous span of persistent memory) is accessed via one or more NAMESPACE devices. REGION is the Linux term for what ACPI and UEFI call a DIMM-interleave-set, or a system-physical-address-range that is striped (by the memory controller) across one or more memory modules.</p>
<p>The UEFI specification defines the <i>NVDIMM Label Protocol</i> as the combination of label area access methods and a data format for provisioning one or more NAMESPACE objects from a REGION. Note that label support is optional and if Linux does not detect the label capability it will automatically instantiate a &quot;label-less&quot; namespace per region. Examples of label-less namespaces are the ones created by the kernel’s <i>memmap=ss!nn</i> command line option (see the nvdimm wiki on kernel.org), or NVDIMMs without a valid <i>namespace index</i> in their label area.</p>

<p><br/>
<b>Note</b></p><p>Label-less namespaces lack many of the features of their label-rich <br/> cousins. For example, their size cannot be modified, or they cannot be fully <i>destroyed</i> (i.e. the space reclaimed). A destroy operation will zero any mode-specific metadata. Finally, for create-namespace operations on label-less namespaces, ndctl bypasses the region capacity availability checks, and always satisfies the request using the full region capacity. The only reconfiguration operation supported on a label-less namespace is changing its <i>mode</i>.</p>
 <p>A namespace can be provisioned to operate in one of 4 modes, <i>fsdax</i>, <i>devdax</i>, <i>sector</i>, and <i>raw</i>. Here are the expected usage models for these modes:</p>

<p>•fsdax: Filesystem-DAX mode is the default mode of a namespace when specifying <i>ndctl create-namespace</i> with no options. It creates a block device (/dev/pmemX[.Y]) that supports the DAX capabilities of Linux filesystems (xfs and ext4 to date). DAX removes the page cache from the I/O path and allows <a href="/docs/linux/man/2-mmap/">mmap</a>(2) to establish direct mappings to persistent memory media. The DAX capability enables workloads / working-sets that would exceed the capacity of the page cache to scale up to the capacity of persistent memory. Workloads that fit in page cache or perform bulk data transfers may not see benefit from DAX. When in doubt, pick this mode.</p>

<p>•devdax: Device-DAX mode enables similar <a href="/docs/linux/man/2-mmap/">mmap</a>(2) DAX mapping capabilities as Filesystem-DAX. However, instead of a block-device that can support a DAX-enabled filesystem, this mode emits a single character device file (/dev/daxX.Y). Use this mode to assign persistent memory to a virtual-machine, register persistent memory for RDMA, or when gigantic mappings are needed.</p>

<p>•sector: Use this mode to host legacy filesystems that do not checksum metadata or applications that are not prepared for torn sectors after a crash. Expected usage for this mode is for small boot volumes. This mode is compatible with other operating systems.</p>

<p>•raw: Raw mode is effectively just a memory disk that does not support DAX. Typically this indicates a namespace that was created by tooling or another operating system that did not know how to create a Linux <i>fsdax</i> or <i>devdax</i> mode namespace. This mode is compatible with other operating systems, but again, does not support DAX operation.</p> <h2>EXAMPLES</h2>
<p>Create a maximally sized pmem namespace in <i>fsdax</i> mode (the default)</p>

<pre>ndctl create-namespace</pre>
<p>Convert namespace0.0 to <i>sector</i> mode</p>

<pre>ndctl create-namespace -f -e namespace0.0 --mode=sector</pre> <h2>OPTIONS</h2>
<p>-m, --mode=</p> 
<p>•&quot;raw&quot;: expose the namespace capacity directly with limitations. A raw pmem namepace namespace does not support sector atomicity (see &quot;sector&quot; mode below). A raw pmem namespace may have limited to no dax support depending the kernel. In other words operations like direct-I/O targeting a dax buffer may fail for a pmem namespace in raw mode or indirect through a page-cache buffer. See &quot;fsdax&quot; and &quot;devdax&quot; mode for dax operation.</p>

<p>•&quot;sector&quot;: persistent memory, given that it is byte addressable, does not support sector atomicity. The problematic aspect of sector tearing is that most applications do not know they have a atomic sector update dependency. At least a disk rarely ever tears sectors and if it does it almost certainly returns a checksum error on access. Persistent memory devices will always tear and always silently. Until an application is audited to be robust in the presence of sector-tearing &quot;safe&quot; mode is recommended. This imposes some performance overhead and disables the dax capability. (also known as &quot;safe&quot; or &quot;btt&quot; mode)</p>

<p>•&quot;fsdax&quot;: A pmem namespace in this mode supports dax operation with a block-device based filesystem (in previous ndctl releases this mode was named &quot;memory&quot; mode). This mode comes at the cost of allocating per-page metadata. The capacity can be allocated from &quot;System RAM&quot;, or from a reserved portion of &quot;Persistent Memory&quot; (see the --map= option). NOTE: A filesystem that supports DAX is required for dax operation. If the raw block device (/dev/pmemX) is used directly without a filesystem, it will use the page cache. See &quot;devdax&quot; mode for raw device access that supports dax.</p>

<p>•&quot;devdax&quot;: The device-dax character device interface is a statically allocated / raw access analogue of filesystem-dax (in previous ndctl releases this mode was named &quot;dax&quot; mode). It allows memory ranges to be mapped without need of an intervening filesystem. The device-dax is interface strict, precise and predictable. Specifically the interface:</p>
<p>•Guarantees fault granularity with respect to a given page size (4K, 2M, or 1G on x86) set at configuration time.</p>

<p>•Enforces deterministic behavior by being strict about what fault scenarios are supported. I.e. if a device is configured with a 2M alignment an attempt to fault a 4K aligned offset will result in SIGBUS. :: Note both <i>fsdax</i> and <i>devdax</i> mode require 16MiB physical alignment to be cross-arch compatible. By default ndctl will block attempts to create namespaces in these modes when the physical starting address of the namespace is not 16MiB aligned. The --force option tries to override this constraint if the platform supports a smaller alignment, but this is not recommended.</p> <p>-s, --size=</p>
<p>For NVDIMM devices that support namespace labels, set the namespace size in bytes. Otherwise it defaults to the maximum size specified by platform firmware. This option supports the suffixes &quot;k&quot; or &quot;K&quot; for KiB, &quot;m&quot; or &quot;M&quot; for MiB, &quot;g&quot; or &quot;G&quot; for GiB and &quot;t&quot; or &quot;T&quot; for TiB.</p> <pre>For pmem namepsaces the size must be a multiple of the
interleave-width and the namespace alignment (see
below).</pre> <p>-a, --align</p>
<p>Applications that want to establish dax memory mappings with page table entries greater than system base page size (4K on x86) need a persistent memory namespace that is sufficiently aligned. For &quot;fsdax&quot; and &quot;devdax&quot; mode this defaults to 2M. Note that &quot;devdax&quot; mode enforces all mappings to be aligned to this value, i.e. it fails unaligned mapping attempts. The &quot;fsdax&quot; alignment setting determines the starting alignment of filesystem extents and may limit the possible granularities, if a large mapping is not possible it will silently fall back to a smaller page size.</p>
<p>-e, --reconfig=</p>
<p>Reconfigure an existing namespace. This option is a shortcut for the following sequence:</p>
<p>•Read all parameters from @victim_namespace</p>

<p>•Destroy @victim_namespace</p>

<p>•Create @new_namespace merging old parameters with new ones :: Note that the major implication of a destroy-create cycle is that data from @victim_namespace is not preserved in @new_namespace. The attributes transferred from @victim_namespace are the geometry, mode, and name (not uuid without --uuid=). No attempt is made to preserve the data and any old data that is visible in @new_namespace is by coincidence not convention. &quot;Backup and restore&quot; is the only reliable method to populate @new_namespace with data from @victim_namespace.</p> <p>-u, --uuid=</p>
<p>This option is not recommended as a new uuid should be generated every time a namespace is (re-)created. For recovery scenarios however the uuid may be specified.</p>
<p>-n, --name=</p>
<p>For NVDIMM devices that support namespace labels, specify a human friendly name for a namespace. This name is available as a device attribute for use in udev rules.</p>
<p>-l, --sector-size</p>
<p>Specify the logical sector size (LBA size) of the Linux block device associated with an namespace.</p>
<p>-M, --map=</p>
<p>A pmem namespace in &quot;fsdax&quot; or &quot;devdax&quot; mode requires allocation of per-page metadata. The allocation can be drawn from either:</p>
<p>•&quot;mem&quot;: typical system memory</p>

<p>•&quot;dev&quot;: persistent memory reserved from the namespace :: Given relative capacities of &quot;Persistent Memory&quot; to &quot;System RAM&quot; the allocation defaults to reserving space out of the namespace directly (&quot;--map=dev&quot;). The overhead is 64-bytes per 4K (16GB per 1TB) on x86.</p> <p>-c, --continue</p>
<p>Do not stop after creating one namespace. Instead, greedily create as many namespaces as possible within the given --bus and --region filter restrictions. This will abort if any creation attempt results in an error unless --force is also supplied.</p>
<p>-f, --force</p>
<p>Unless this option is specified the <i>reconfigure namespace</i> operation will fail if the namespace is presently active. Specifying --force causes the namespace to be disabled before the operation is attempted. However, if the namespace is mounted then the <i>disable namespace</i> and <i>reconfigure</i> <i>namespace</i> operations will be aborted. The namespace must be unmounted before being reconfigured. When used in conjunction with --continue, continue the namespace creation loop even if an error is encountered for intermediate namespaces.</p>
<p>-L, --autolabel, --no-autolabel</p>
<p>Legacy NVDIMM devices do not support namespace labels. In that case the kernel creates region-sized namespaces that can not be deleted. Their mode can be changed, but they can not be resized smaller than their parent region. This is termed a &quot;label-less namespace&quot;. In contrast, NVDIMMs and hypervisors that support the ACPI 6.2 label area definition (ACPI 6.2 Section 6.5.10 NVDIMM Label Methods) support &quot;labelled namespace&quot; operation.</p>
<p>•There are two cases where the kernel will default to label-less operation:</p>
<p>•NVDIMM does not support labels</p>

<p>•The NVDIMM supports labels, but the Label Index Block (see UEFI 2.7) is not present.</p> 
<p>•In the latter case the configuration can be upgraded to labelled operation by writing an index block on all DIMMs in a region and re-enabling that region. The <i>autolabel</i> capability of <i>ndctl create-namespace --reconfig</i> tries to do this by default if it can determine that all DIMM capacity is referenced by the namespace being reconfigured. It will otherwise fail to autolabel and remain in label-less mode if it finds a DIMM contributes capacity to more than one region. This check prevents inadvertent data loss of that other region is in active use. The --autolabel option is implied by default, the --no-autolabel option can be used to disable this behavior. When automatic labeling fails and labelled operation is still desired the safety policy can be bypassed by the following commands, note that all data on all regions is forfeited by running these commands:</p> <pre>ndctl disable-region all
ndctl init-labels all
ndctl enable-region all</pre> <p>-R, --autorecover, --no-autorecover</p>
<p>By default, if a namespace creation attempt fails, ndctl will cleanup the partially initialized namespace. Use --no-autorecover to disable this behavior for debug and development scenarios where it useful to have the label and info-block state preserved after a failure.</p>
<p>-v, --verbose</p>
<p>Emit debug messages for the namespace creation process</p>
<p>-r, --region=</p>
<p>A <i>regionX</i> device name, or a region id number. Restrict the operation to the specified region(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --region option at all.</p>
<p>-b, --bus=</p>
<p>A bus id number, or a provider string (e.g. &quot;ACPI.NFIT&quot;). Restrict the operation to the specified bus(es). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --bus option at all.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ndctl-zero-labels/">ndctl-zero-labels</a>(1), ndctl-init-labels(1), <a href="/docs/linux/man/1-ndctl-disable-namespace/">ndctl-disable-namespace</a>(1), <a href="/docs/linux/man/1-ndctl-enable-namespace/">ndctl-enable-namespace</a>(1), <i>UEFI NVDIMM Label Protocol</i> &lt;http://www.uefi.org/sites/default/files/resources/UEFI_Spec_2_7.pdf&gt; <i>Linux Persistent Memory Wiki</i> &lt;https://nvdimm.wiki.kernel.org&gt;</p>
