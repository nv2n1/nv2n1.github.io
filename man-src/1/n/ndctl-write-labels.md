---
title: "ndctl-write-labels(1)"
name: "ndctl-write-labels"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-write-labels/"
description: "ndctl-write-labels – write data to the label area on a dimm"
---

<p>ndctl-write-labels – write data to the label area on a dimm</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl write-labels &lt;nmem&gt; [-i &lt;filename&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The namespace label area is a small persistent partition of capacity available on some NVDIMM devices. The label area is used to provision one, or more, namespaces from regions. Read data from the input filename, or stdin, and write it to the given &lt;nmem&gt; device. Note that the device must not be active in any region, otherwise the kernel will not allow write access to the device’s label data area.</p> <h2>OPTIONS</h2>
<p>&lt;memory device(s)&gt;</p>
<p>A <i>nmemX</i> device name, or a dimm id number. Restrict the operation to the specified dimm(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --dimm option at all.</p>
<p>-s, --size=</p>
<p>Limit the operation to the given number of bytes. A size of 0 indicates to operate over the entire label capacity.</p>
<p>-O, --offset=</p>
<p>Begin the operation at the given offset into the label area.</p>
<p>-b, --bus=</p>
<p>A bus id number, or a provider string (e.g. &quot;ACPI.NFIT&quot;). Restrict the operation to the specified bus(es). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --bus option at all.</p>
<p>-v</p>
<p>Turn on verbose debug messages in the library (if ndctl was built with logging and debug enabled).</p>
<p>-i, --input</p>
<p>input file</p> <h2>SEE ALSO</h2>
<p><i>UEFI NVDIMM Label Protocol</i> &lt;http://www.uefi.org/sites/default/files/resources/UEFI_Spec_2_7.pdf&gt;</p>
