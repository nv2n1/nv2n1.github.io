---

title: "ndctl-destroy-namespace(1)"
name: "ndctl-destroy-namespace"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-destroy-namespace/"
description: "ndctl-destroy-namespace – destroy the given namespace(s)"
---

<p>ndctl-destroy-namespace – destroy the given namespace(s)</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl destroy-namespace &lt;namespace&gt; [&lt;options&gt;]</code></pre><h2>THEORY OF OPERATION</h2>
<p>The capacity of an NVDIMM REGION (contiguous span of persistent memory) is accessed via one or more NAMESPACE devices. REGION is the Linux term for what ACPI and UEFI call a DIMM-interleave-set, or a system-physical-address-range that is striped (by the memory controller) across one or more memory modules.</p>
<p>The UEFI specification defines the <i>NVDIMM Label Protocol</i> as the combination of label area access methods and a data format for provisioning one or more NAMESPACE objects from a REGION. Note that label support is optional and if Linux does not detect the label capability it will automatically instantiate a &quot;label-less&quot; namespace per region. Examples of label-less namespaces are the ones created by the kernel’s <i>memmap=ss!nn</i> command line option (see the nvdimm wiki on kernel.org), or NVDIMMs without a valid <i>namespace index</i> in their label area.</p>

<p><br/>
<b>Note</b></p><p>Label-less namespaces lack many of the features of their label-rich <br/> cousins. For example, their size cannot be modified, or they cannot be fully <i>destroyed</i> (i.e. the space reclaimed). A destroy operation will zero any mode-specific metadata. Finally, for create-namespace operations on label-less namespaces, ndctl bypasses the region capacity availability checks, and always satisfies the request using the full region capacity. The only reconfiguration operation supported on a label-less namespace is changing its <i>mode</i>.</p>
 <p>A namespace can be provisioned to operate in one of 4 modes, <i>fsdax</i>, <i>devdax</i>, <i>sector</i>, and <i>raw</i>. Here are the expected usage models for these modes:</p>

<p>•fsdax: Filesystem-DAX mode is the default mode of a namespace when specifying <i>ndctl create-namespace</i> with no options. It creates a block device (/dev/pmemX[.Y]) that supports the DAX capabilities of Linux filesystems (xfs and ext4 to date). DAX removes the page cache from the I/O path and allows <a href="/docs/linux/man/2-mmap/">mmap</a>(2) to establish direct mappings to persistent memory media. The DAX capability enables workloads / working-sets that would exceed the capacity of the page cache to scale up to the capacity of persistent memory. Workloads that fit in page cache or perform bulk data transfers may not see benefit from DAX. When in doubt, pick this mode.</p>

<p>•devdax: Device-DAX mode enables similar <a href="/docs/linux/man/2-mmap/">mmap</a>(2) DAX mapping capabilities as Filesystem-DAX. However, instead of a block-device that can support a DAX-enabled filesystem, this mode emits a single character device file (/dev/daxX.Y). Use this mode to assign persistent memory to a virtual-machine, register persistent memory for RDMA, or when gigantic mappings are needed.</p>

<p>•sector: Use this mode to host legacy filesystems that do not checksum metadata or applications that are not prepared for torn sectors after a crash. Expected usage for this mode is for small boot volumes. This mode is compatible with other operating systems.</p>

<p>•raw: Raw mode is effectively just a memory disk that does not support DAX. Typically this indicates a namespace that was created by tooling or another operating system that did not know how to create a Linux <i>fsdax</i> or <i>devdax</i> mode namespace. This mode is compatible with other operating systems, but again, does not support DAX operation.</p> <h2>OPTIONS</h2>
<p>&lt;namespace&gt;</p>
<p>A <i>namespaceX.Y</i> device name. The keyword <i>all</i> can be specified to carry out the operation on every namespace in the system, optionally filtered by region (see --region=option)</p>
<p>-r, --region=</p>
<p>A <i>regionX</i> device name, or a region id number. Restrict the operation to the specified region(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --region option at all.</p>
<p>-b, --bus=</p>
<p>A bus id number, or a provider string (e.g. &quot;ACPI.NFIT&quot;). Restrict the operation to the specified bus(es). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --bus option at all.</p>
<p>-v, --verbose</p>
<p>Emit debug messages for the namespace operation</p>
<p>-f, --force</p>
<p>Unless this option is specified the <i>destroy namespace</i> operation will fail if the namespace is presently active. Specifying --force causes the namespace to be disabled before the operation is attempted. However, if the namespace is mounted then the <i>disable namespace</i> and <i>destroy</i> <i>namespace</i> operations will be aborted. The namespace must be unmounted before being destroyed.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ndctl-create-namespace/">ndctl-create-namespace</a>(1)</p>
